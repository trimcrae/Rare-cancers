"""Recount public clinical sample attributes. No sample or patient identifiers exported."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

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


def check(path, empty=EMPTY):
    raw = path.read_bytes()
    try:
        z = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        z = raw.decode("latin-1")
    lines = (x for x in z.splitlines() if x.strip() and not x.startswith("#"))
    h = [norm(x) for x in next(lines).split("\t")]
    names = ["ONCOTREE_CODE", "CANCER_TYPE_DETAILED", "CANCER_TYPE"]
    keys = [h.index(k) if k in h else -1 for k in names]
    ia, ib, ic = keys
    search = [
        i
        for i, k in enumerate(h)
        if k not in names and not re.search(r"ID$|DATE|STATUS|DAY|MONTH|AGE|TIME", k)
    ]
    labels = Counter()
    n = code = detail = em = em_detail = match = other = bad = 0
    groups = defaultdict(Counter)
    pairs = Counter()
    codes = defaultdict(set)
    broad = Counter()
    ems = Counter()
    for line in lines:
        f = line.split("\t")
        n += 1
        if len(f) != len(h):
            bad += 1
        a, b, c = [norm(f[i]) if 0 <= i < len(f) else "" for i in keys]
        code += a not in empty
        detail += b not in empty
        if a == "EMCHS":
            em += 1
            if b not in empty:
                ems[b] += 1
        if TERM.search(b) or a == "EMCHS":
            labels[(a if a not in empty else "", b if b not in empty else "")] += 1
        if TERM.search(b):
            em_detail += 1
            if a == "EMCHS":
                match += 1
        if TERM.search(line) and any(TERM.search(f[i]) for i in search if i < len(f)):
            other += 1
        if a in empty or b in empty:
            continue
        pairs[a, b] += 1
        codes[b].add(a)
        if c not in empty:
            broad[c] += 1
            groups[c][a, b] += 1
    unique = len({a for a, b in pairs})
    q = sum(pairs.values())
    width = max(map(len, codes.values()), default=0)
    tag = (
        "no pairs"
        if not q
        else "single code"
        if unique == 1
        else "constant"
        if len(codes) == 1
        else "varies"
    )
    strata = []
    for c, counts in groups.items():
        distinct_codes = {x for x, y in counts}
        distinct_labels = {y for x, y in counts}
        z = len(distinct_codes)
        if z < 2:
            continue
        label = next(iter(distinct_labels)) if len(distinct_labels) == 1 else ""
        strata.append(
            {
                "category": c,
                "samples": sum(counts.values()),
                "codes": z,
                "details": len(distinct_labels),
                "constant_detail": label,
                "equal_broad": int(label == c) if label else "",
            }
        )
    collapsed = [s for s in strata if s["constant_detail"]]
    return (
        strata,
        [
            {"code": k[0], "detail": k[1], "samples": count}
            for k, count in sorted(labels.items())
        ],
        {
            "multi_code_groups": len(strata),
            "one_label_groups": len(collapsed),
            "max_constant_group": max([s["codes"] for s in collapsed], default=0),
            "rows": n,
            "irregular": bad,
            "code_col": int(ia >= 0),
            "detail_col": int(ib >= 0),
            "broad_col": int(ic >= 0),
            "has_code": code,
            "has_detail": detail,
            "paired": q,
            "codes": unique,
            "details": len(codes),
            "broad_known": sum(broad.values()),
            "broad_labels": len(broad),
            "max_codes_per_detail": width,
            "pattern": tag,
            "constant_detail": next(iter(codes)) if tag == "constant" else "",
            "same_as_broad": int(set(codes) == set(broad))
            if tag == "constant" and broad
            else "",
            "emchs_code": em,
            "emchs_detail": em_detail,
            "emchs_both": match,
            "emchs_other": other,
            "emchs_detail_known": sum(ems.values()),
            "emchs_assigned": " | ".join(sorted(ems)),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "size": len(raw),
        },
    )


HERE = Path(__file__).resolve().parent
CASE = "msk_ch_2023"


def records(name):
    with (HERE / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def pointer(row):
    b = f"version https://git-lfs.github.com/spec/v1\noid sha256:{row['sha256']}\nsize {row['size']}\n".encode()
    return hashlib.sha1(("blob " + str(len(b)) + "\0").encode() + b).hexdigest()


def table(data, n=2):
    a = [x for x in data if int(x["codes"]) >= n]
    return [
        (len({x["study"] for x in g}), len(g), sum(x["details"] == "1" for x in g))
        for g in [
            [x for x in a if x["study"] == CASE],
            [x for x in a if x["study"] != CASE],
        ]
    ]


def text(row):
    return {k: str(v) for k, v in row.items()}


def main(dirs):
    m = json.loads((HERE / "manifest.json").read_bytes())
    t = records("studies.csv")
    st = records("strata.csv")
    incl = records("sensitivity.csv")
    labels = records("labels.csv")
    assert len(t) == len({x["study"] for x in t}) == 466
    assert (
        not m["truncated"]
        and len(m["pointer_blobs"]) == 507
        and len(m["unavailable"]) == 41
    )
    assert {x["study"]: pointer(x) for x in t} | {
        k: pointer(row) for k, row in m["unavailable"].items()
    } == m["pointer_blobs"]
    assert not any(int(x["irregular"]) for x in t)
    assert sum(int(x["paired"]) > 0 for x in t) == 429
    assert sum(int(x["codes"]) >= 2 for x in t) == 178
    assert len([x for x in t if x["pattern"] == "constant"]) == 0
    assert table(st) == [(1, 48, 32), (164, 581, 0)]
    assert table(st, 10) == [(1, 20, 13), (29, 62, 0)]
    assert table(incl) == [(1, 48, 32), (164, 583, 1)]
    assert sum(x["equal_broad"] == "1" for x in st) == 3
    assert max(int(x["max_codes_per_detail"]) for x in t if x["study"] != CASE) == 4
    assert next(x["max_codes_per_detail"] for x in t if x["study"] == CASE) == "46"
    assert sum(int(x["samples"]) for x in labels if x["code"] == "EMCHS") == 105
    assert (
        sum(
            int(x["samples"])
            for x in labels
            if x["code"] == "EMCHS"
            and x["detail"] == "EXTRASKELETAL MYXOID CHONDROSARCOMA"
        )
        == 94
    )
    print("507 paths. 466 files. 429 files with code and detail pairs.")
    print("Multi-code groups as (studies, groups, one label)", table(st))
    print("At least ten codes", table(st, 10))
    print("Keep nonblank placeholders", table(incl))
    if dirs:
        for x in t:
            s = x["study"]
            candidates = [
                p
                for base in dirs
                for p in (
                    base / (s + "_clinical_sample"),
                    base / s / "data_clinical_sample.txt",
                )
                if p.is_file()
            ]
            f = next(
                p
                for p in candidates
                if hashlib.sha256(p.read_bytes()).hexdigest() == x["sha256"]
            )
            g, l, r = check(f)
            assert text(r) == {k: v for k, v in x.items() if k in r}
            for stored, computed in [(st, g), (labels, l), (incl, check(f, {""})[0])]:
                assert [row for row in stored if row["study"] == s] == [
                    dict(study=s, **text(row)) for row in computed
                ]
        print("Reproduced all aggregates from sample files.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main([Path(p) for p in sys.argv[1:]])
