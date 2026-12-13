"""Search public sample attributes. Retain aggregate hits only."""

import csv
import hashlib
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parents[1] / "2026-12-13-emc-cohort-labels"
TERM = re.compile(
    r"myx|chond|chordoid|nr4a3|(?:\b|_)(?:emchs|emc|emcs|emcsa|emhcs|esmc|esmcs|exmcs|exmc|exmch|esmx|mychs|mchs|chs|chn|nor1|rns1|tec|tec1|chmc|e-mc|chsa|mcs)(?:\b|_)|^(?:9231|9240)(?:[/.-]?3)?$",
    re.IGNORECASE,
)
SKIP = re.compile(
    r"(^|_)(?:ID|IDENTIFIER|BARCODE|MRN|UUID|SPOT_ID|ACCESSION|SAMPLE_DISPLAY_NAME|FILE_NAME|FILENAME|NAME_OF_PATIENT|PATIENT_NUMBER|PATIENT|SUBJECT|DATE|DOB)(?:_|$)|_ID$"
)
TRIO = ["ONCOTREE_CODE", "CANCER_TYPE_DETAILED", "CANCER_TYPE"]
EMC = "EXTRASKELETAL MYXOID CHONDROSARCOMA"


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def norm(v):
    return " ".join(v.upper().split())


def verified(path, sha):
    b = path.read_bytes()
    if hashlib.sha256(b).hexdigest() != sha:
        raise ValueError(path.name)
    return b


def examine(s, t, cells, n, typed, hits):
    for field, value in cells:
        if not TERM.search(value):
            continue
        v = norm(value)
        if field == "GDNA(NG)" and v.isnumeric():
            continue
        hits[s, t, field, v] += n


def audit(files, dirs, reference):
    hits = Counter()
    typed = Counter()
    for row in files:
        s = row["study"]
        f = next(
            p
            for folder in dirs
            for p in [
                folder / (s + "_clinical_sample"),
                folder / s / "data_clinical_sample.txt",
            ]
            if p.exists()
        )
        data = verified(f, row["sha256"]).decode("utf-8-sig", errors="replace")
        lines = (l for l in data.splitlines() if l and not l.startswith("#"))
        headers = next(lines).upper().split("\t")
        cols = [(k, index) for index, k in enumerate(headers) if not SKIP.search(k)]
        n = 0
        for line in lines:
            n += 1
            if not (
                re.search("myx|chond|chordoid|nr4a3|9231|9240", line, re.IGNORECASE)
                or TERM.search(line)
            ):
                continue
            cells = line.split("\t")
            vals = {k: cells[i] for k, i in cols}
            examine(s, "file", [(k, cells[i]) for k, i in cols], 1, typed, hits)
            code, detail = [norm(vals.get(k, "")) for k in TRIO[:2]]
            if code in ["EMCHS", "MYCHS"] or detail in [EMC, "MYXOID CHONDROSARCOMA"]:
                typed[s, code, detail] += 1
        assert n == int(row["rows"])
    for r in rows(reference / "api/counts.csv"):
        s = r["study"]
        code, detail = [r[k] for k in TRIO[:2]]
        examine(
            s, "API core", [(k, r[k]) for k in TRIO], int(r["records"]), typed, hits
        )
        if code in ["EMCHS", "MYCHS"] or detail in [EMC, "MYXOID CHONDROSARCOMA"]:
            typed[s, code, detail] += int(r["records"])
    return hits, typed


def extended(receipts):
    hits = Counter()
    for s, attrs in receipts["selected"].items():
        for a, meta in attrs.items():
            time.sleep(0.6)
            with urlopen(meta["url"], timeout=30) as h:
                b = h.read()
            assert hashlib.sha256(b).hexdigest() == meta["sha256"], (s, a)
            records = json.loads(b)
            assert len(records) == meta["rows"] < 50000
            for r in records:
                assert r["studyId"] == s and r["clinicalAttributeId"] == a
                examine(s, "API extra", [(a, r["value"])], 1, None, hits)
    return hits


def agg(path):
    return Counter(
        {
            (r["study"], r["origin"], r["field"], r["label"]): int(r["count"])
            for r in rows(path)
        }
    )


def main(ref, dirs):
    files = rows(ref / "scope/studies.csv")
    api = json.loads((ref / "api/sources.json").read_bytes())["studies"]
    sources = json.loads((ROOT / "sources.json").read_bytes())
    assert sources["attributes"].keys() == api.keys()
    assert len(api) == 41 and len(files) == 466
    assert len(set(api) | {r["study"] for r in files}) == 507
    selected = sources["selected"]
    assert set(selected) <= set(api) and len(selected) == 14
    assert sum(len(g) for g in selected.values()) == 22
    counts = agg(ROOT / "core.csv")
    extra = agg(ROOT / "extra.csv")
    assert all(field in selected[s] for s, origin, field, value in extra)
    sel = Counter(
        {
            (r["study"], r["code"], r["detail"]): int(r["rows"])
            for r in rows(ROOT / "selectors.csv")
        }
    )
    for is_api in [False, True]:
        entries = [(c, d, n) for (s, c, d), n in sel.items() if (s in api) == is_api]
        tally = [
            sum(n for c, d, n in entries if c == code) for code in ["EMCHS", "MYCHS"]
        ]
        names = [
            sum(n for c, d, n in entries if d == text)
            for text in [EMC, "MYXOID CHONDROSARCOMA"]
        ]
        assert tally == ([15, 5] if is_api else [105, 16])
        assert names == ([15, 5] if is_api else [107, 11])
        print(
            "API" if is_api else "Fixed",
            "code and name totals in specific then generic order",
            tally,
            names,
        )
    assert (
        sel["msk_ch_2023", "EMCHS", "EWING SARCOMA"] == 10
        and sel["msk_ch_2023", "MYCHS", "EWING SARCOMA"] == 8
    )
    assert all(
        (field == "ONCOTREE_CODE" if l == "EMCHS" else field == "CANCER_TYPE_DETAILED")
        for s, t, field, l in counts | extra
        if l in {"EMCHS", EMC}
    )
    decisions = {r["label"]: r["classification"] for r in rows(ROOT / "terms.csv")}
    assert set(decisions) == {l for s, t, k, l in counts | extra}
    print(len(decisions), "distinct candidate labels. Reviewed all.")
    if dirs:
        h, t = audit(files, dirs, ref)
        assert h == counts and t == sel
        print("Sample-file and API diagnosis aggregates agree.")
    if "--live" in sys.argv:
        assert extended(sources) == extra
        print("Additional live fields agree.")


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    args = [Path(x) for x in sys.argv[1:] if x != "--live"]
    main(args[0] if args else BASE, args[1:])
