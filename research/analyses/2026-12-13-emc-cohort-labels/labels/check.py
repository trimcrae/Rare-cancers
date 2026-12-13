"""Replay the aggregate audit or verify public inputs with --raw DIR or --fetch."""

import argparse
import csv
import hashlib
import io
import json
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = ["ONCOTREE_CODE", "CANCER_TYPE", "CANCER_TYPE_DETAILED"]
sources = json.loads((HERE / "sources.json").read_bytes())


def get(k, raw):
    meta = sources[k]
    if raw:
        b = (raw / k).read_bytes()
    else:
        with urllib.request.urlopen(meta["url"], timeout=120) as r:
            b = r.read()
    if hashlib.sha256(b).hexdigest() != meta["sha256"]:
        raise ValueError(f"Snapshot changed for {k}. Review before updating.")
    return b


def parse(b):
    lines = [s for s in b.decode().splitlines() if s and not s.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def names(b):
    records = json.loads(b)
    d = {r["cancerTypeId"].upper(): [r["name"], r["parent"].upper()] for r in records}
    assert len(records) == len(d) == 898
    return d


def verify(raw, tab, terms):
    assert names(get("oncocb", raw)) == terms
    rows = parse(get("msk_ch_2023_clinical_sample", raw))
    original = parse(get("original", raw))
    assert (
        len(rows)
        == len(original)
        == len({r["SAMPLE_ID"] for r in rows})
        == len({r["PATIENT_ID"] for r in rows})
        == 42714
    )
    assert original == [{k: v for k, v in r.items() if k != "GENE_PANEL"} for r in rows]
    for k in ("ONCOTREE_CODE", "CANCER_TYPE_DETAILED"):
        data = json.loads(get("msk_ch_2023_" + k, raw))
        pairs = {r["sampleId"]: r["value"] for r in data}
        assert len(pairs) == len(data)
        observed = {r["SAMPLE_ID"]: r[k] for r in rows if r[k]}
        assert observed == pairs
        print(k, "API records matching nonempty data file values", len(pairs))
    assert Counter(tuple(r[k] for k in FIELDS) for r in rows) == tab
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(get("mmc2.xlsx", raw)), read_only=True)
    sheet = wb["ch_data"]
    assert next(sheet.values)[0] == "PATIENT_solidTumorDiagnosis"
    values = Counter(
        r[0] for r in sheet.iter_rows(min_row=2, min_col=1, max_col=1, values_only=True)
    )
    print(
        "Study workbook",
        sum(values.values()),
        values["Bone"],
        [v for v in values if v and "sarcoma" in v.lower()],
    )
    assert sum(values.values()) == 39510 and values["Bone"] == 268
    for ref in ["PMC10875331", "terra", "cbapi"]:
        get(ref, raw)


def audit(tab, terms):
    def ancestors(c):
        seen = set()
        while c != "TISSUE":
            assert c not in seen and c in terms
            seen.add(c)
            c = terms[c][1]
        return seen

    lookup = defaultdict(set)
    for key, (name, parent) in terms.items():
        lookup[name].add(key)

    def classify(code, label):
        if not code or not label:
            return "missing"
        if code not in terms:
            return "unmapped code"
        if code in lookup[label]:
            return "exact"
        if not lookup[label]:
            return "unmapped label"
        if len(lookup[label]) != 1:
            return "ambiguous label"
        target = next(iter(lookup[label]))
        if code in ancestors(target) or target in ancestors(code):
            return "ancestor pair"
        return "separate branches"

    assert sum(tab.values()) == 42714
    assert terms["EMCHS"] == ["Extraskeletal Myxoid Chondrosarcoma", "CHS"]
    assert terms["ES"] == ["Ewing Sarcoma", "BONE"]
    assert tab["EMCHS", "Bone Cancer", "Ewing Sarcoma"] == 10
    assert sum(n for (c, g, l), n in tab.items() if c == "EMCHS") == 10
    assert not any(l == terms["EMCHS"][0] for c, g, l in tab)
    bone = Counter({(c, l): n for (c, g, l), n in tab.items() if g == "Bone Cancer"})
    assert sum(bone.values()) == 453 and bone["ES", "Ewing Sarcoma"] == 118
    assert sum(v for (c, l), v in bone.items() if l == "Ewing Sarcoma") == 452
    for group in [None, "Bone Cancer", "Soft Tissue Sarcoma"]:
        stats = Counter()
        codes = set()
        for (code, broad, detail), n in tab.items():
            if group is None or broad == group:
                stats[classify(code, detail)] += n
                codes.add(code)
        assert (
            stats["separate branches"]
            == {None: 12998, "Bone Cancer": 334, "Soft Tissue Sarcoma": 1749}[group]
        )
        print(group or "All", sum(stats.values()), len(codes), "codes", dict(stats))
    assert len({k for k, l in bone}) == 20
    for code in ("EMCHS", "ES", "SEF"):
        label = terms[code][0]
        summary = [
            sum(n for (c, g, l), n in tab.items() if c == code),
            sum(n for (c, g, l), n in tab.items() if l == label),
            sum(n for (c, g, l), n in tab.items() if c == code and l == label),
        ]
        assert (
            summary
            == {"EMCHS": [10, 0, 0], "ES": [118, 452, 118], "SEF": [12, 1769, 12]}[code]
        )
        print(code, "records by code, by detailed label and by both", summary)
    print("Bone diagnoses", dict(bone))


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--raw", type=Path)
    mode.add_argument("--fetch", action="store_true")
    args = p.parse_args()
    if not __debug__:
        raise ValueError("Assertions must be enabled.")
    with (HERE / "cross-tab.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    tab = {tuple(r[k] for k in FIELDS): int(r["records"]) for r in rows}
    assert len(tab) == len(rows) and min(tab.values()) > 0
    terms = json.loads((HERE / "terms.json").read_text())
    audit(tab, terms)
    if args.raw or args.fetch:
        verify(args.raw, tab, terms)


if __name__ == "__main__":
    main()
