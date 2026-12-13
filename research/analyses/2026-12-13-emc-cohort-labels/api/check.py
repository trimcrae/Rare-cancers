"""Recompute the live portal comparison from aggregate counts or checked API responses."""

import argparse
import csv
import hashlib
import json
import re
import time
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = ["ONCOTREE_CODE", "CANCER_TYPE_DETAILED", "CANCER_TYPE"]
SUFFIX = ["xtypes", "detail", "broad"]
EMPTY = {
    "",
    "NA",
    "N/A",
    "NONE",
    "NOT AVAILABLE",
    "NULL",
    "[NOT AVAILABLE]",
    "UNKNOWN",
    "NOT REPORTED",
    "[NOT REPORTED]",
    "NAN",
    "-",
    "NOT APPLICABLE",
    "[NOT APPLICABLE]",
    "[UNKNOWN]",
    "NOT SPECIFIED",
}
TERM = re.compile(
    r"(?:extra[\W_]*skeletal[\W_]*)?myxoid[\W_]*(?:extra[\W_]*skeletal[\W_]*)?chondrosarcoma|myxochondrosarcoma|\bemchs\b",
    re.IGNORECASE,
)


def norm(x):
    return " ".join(x.strip().upper().split())


def counts(table, missing=EMPTY):
    triples = defaultdict(Counter)
    details = defaultdict(set)
    codes = set()
    paired = 0
    for (code, detail, category), n in table.items():
        if code in missing or detail in missing:
            continue
        details[detail].add(code)
        codes.add(code)
        paired += n
        if category not in missing:
            triples[category][code, detail] += n
    out = []
    for category, rows in sorted(triples.items()):
        c = {code for code, _ in rows}
        d = {detail for _, detail in rows}
        if len(c) >= 2:
            out.append(
                (
                    category,
                    sum(rows.values()),
                    len(c),
                    len(d),
                    next(iter(d)) if len(d) == 1 else "",
                )
            )
    return [
        paired,
        len(codes),
        len(details),
        max(map(len, details.values()), default=0),
    ], out


def rows(receipt, cache, key):
    m = receipt[key]
    if cache:
        b = (cache / key).read_bytes()
    else:
        time.sleep(0.65)
        with urllib.request.urlopen(m["url"], timeout=90) as h:
            b = h.read()
    if hashlib.sha256(b).hexdigest() != m["sha256"]:
        raise ValueError("Changed snapshot: " + key)
    v = json.loads(b)
    assert len(v) == m["rows"]
    return v


def retrieve(study, number, receipt, cache):
    samples = {}
    patients = {}
    page = 0
    while True:
        key = study + "_samples" + ("" if not page else "_page" + str(page))
        data = rows(receipt, cache, key)
        assert len(data) <= 50000
        for r in data:
            assert r["studyId"] == study and r["sampleId"] not in samples
            samples[r["sampleId"]] = ["", "", ""]
            patients[r["sampleId"]] = r["patientId"]
        if len(data) < 50000:
            break
        page += 1
    assert len(samples) == number
    for i, (field, suf) in enumerate(zip(FIELDS, SUFFIX)):
        k = study + "_" + suf
        page = 0
        seen = set()
        while True:
            key = k if page == 0 else k + "_page" + str(page)
            data = rows(receipt, cache, key)
            assert len(data) <= 50000 and all(
                r["clinicalAttributeId"] == field and r["studyId"] == study
                for r in data
            )
            for r in data:
                sample = r["sampleId"]
                assert sample not in seen
                seen.add(sample)
                assert patients[sample] == r["patientId"]
                samples[sample][i] = norm(r["value"])
            if len(data) < 50000:
                break
            page += 1
    table = Counter(tuple(v) for v in samples.values())
    people = len({patients[k] for k, (c, d, g) in samples.items() if c == "EMCHS"})
    return table, people


def unpack():
    out = defaultdict(Counter)
    with (HERE / "counts.csv").open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            k = tuple(r[v] for v in FIELDS)
            t = out[r["study"]]
            assert k not in t and int(r["records"]) > 0
            t[k] = int(r["records"])
    return out


def summary(tables):
    for empty in [EMPTY, {""}]:
        st = []
        n = multi = single = paired = 0
        max_codes = 0
        for s, table in sorted(tables.items()):
            (m, ncodes, ndetails, width), strata = counts(table, empty)
            st.extend((s, *x) for x in strata)
            paired += m
            n += m > 0
            multi += ncodes > 1
            single += ncodes > 1 and ndetails == 1
            max_codes = max(max_codes, width)
        assert [n, paired, multi, single, max_codes] == [39, 81183, 26, 1, 4]
        if empty == EMPTY:
            with (HERE / "groups.csv").open(encoding="utf-8", newline="") as h:
                saved = list(csv.reader(h))[1:]
                assert saved == [[str(c) for c in row] for row in st]
        print(
            "Exclude",
            len(empty),
            "placeholder strings. Studies with paired code and detail, paired records, studies with multiple codes, whole-study constant labels, maximum codes per name:",
            n,
            paired,
            multi,
            single,
            max_codes,
        )
        for cutoff in [2, 10]:
            selected = [row for row in st if row[3] >= cutoff]
            assert (
                len({x[0] for x in selected}),
                len(selected),
                sum(x[4] == 1 for x in selected),
            ) == {2: (26, 126, 2), 10: (6, 29, 0)}[cutoff]
            print(
                "Minimum codes, studies, groups, one label:",
                cutoff,
                len({x[0] for x in selected}),
                len(selected),
                sum(x[4] == 1 for x in selected),
            )
        print("One label groups:", [x for x in st if x[4] == 1])
    aliases = []
    for s, table in tables.items():
        for (c, d, g), n in table.items():
            if (
                TERM.search(d)
                or TERM.search(c)
                or TERM.search(g)
                or c in {"EMC", "ESMC", "MYCHS", "EMCS"}
                or re.search(
                    r"NR4A3|MYXOCHONDRO|EXTRASKELETAL.*CHONDRO", f"{c} {d} {g}"
                )
            ):
                aliases.append((s, c, d, g, n))
                print("Check alias", s, c, d, g, n)

    assert sorted(aliases) == [
        (
            "msk_impact_50k_2026",
            "EMCHS",
            "EXTRASKELETAL MYXOID CHONDROSARCOMA",
            "BONE CANCER",
            15,
        ),
        ("msk_impact_50k_2026", "MYCHS", "MYXOID CHONDROSARCOMA", "BONE CANCER", 5),
    ]
    assert sum(sum(t.values()) for t in tables.values()) == 81451
    assert sorted(s for s, t in tables.items() if not counts(t)[0][0]) == [
        "breast_msk_cfdna_2026",
        "prad_msk_2025",
    ]


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--fetch", action="store_true")
    mode.add_argument("--raw", type=Path)
    p.add_argument("--manifest", type=Path)
    args = p.parse_args()
    source = json.loads((HERE / "sources.json").read_bytes())
    tables = unpack()
    assert set(tables) == set(source["studies"]) and len(tables) == 41
    if args.manifest:
        m = json.loads(args.manifest.read_bytes())
        assert (
            set(tables) == set(m["unavailable"])
            and source["tree_commit"] == m["tree_commit"]
        )
    print(
        len(tables), "studies", sum(sum(t.values()) for t in tables.values()), "records"
    )
    summary(tables)
    verify = args.fetch or args.raw
    receipt = source["pages"]
    assert source["studies"]["msk_impact_50k_2026"]["emchs_people"] == 13
    assert {
        s
        for s, k in source["studies"].items()
        if k["samples"] != k["study_summary_count"]
    } == {"nfib_ctf_biobank_2025"}
    if verify:
        terms = {
            v["cancerTypeId"].upper(): (v["name"], v["parent"].upper())
            for v in rows(receipt, args.raw, "oncocb")
        }
        assert terms["COAD"][1] == terms["READ"][1] == "COADREAD"
        assert terms["COADREAD"][0] == "Colorectal Adenocarcinoma"
        assert terms["PLMESO"][0] == "Pleural Mesothelioma" and "PLEMSO" not in terms
        neuro = rows(receipt, args.raw, "samplesFull")
        assert len(neuro) == 68 and len({r["sampleId"] for r in neuro}) == 68
        assert {r["sampleId"] for r in neuro} == {
            r["sampleId"]
            for r in rows(receipt, args.raw, "nfib_ctf_biobank_2025_samples")
        }
        sequenced = {r["sampleId"] for r in neuro if r["sequenced"]}
        assert len(sequenced) == 38
        assert (
            sequenced
            == set(rows(receipt, args.raw, "all"))
            == set(rows(receipt, args.raw, "sequenced"))
        )
        print(
            "Neurofibroma comparison: 68 sample records, 38 in both named lists and marked sequenced."
        )
        cohort = {r["studyId"]: r for r in rows(receipt, args.raw, "studies")}
    for s, table in tables.items():
        info = source["studies"][s]
        n = info["samples"]
        assert sum(table.values()) == n
        for i, suf in enumerate(SUFFIX):
            keys = [
                k
                for k in receipt
                if k == s + "_" + suf or k.startswith(s + "_" + suf + "_page")
            ]
            assert keys and sum(v for k, v in table.items() if k[i]) == sum(
                receipt[k]["rows"] for k in keys
            )
        if verify:
            assert cohort[s]["allSampleCount"] == info["study_summary_count"]
            t, people = retrieve(s, n, receipt, args.raw)
            assert t == table and people == info["emchs_people"]
    if verify:
        print("All studies verified from source pages.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
