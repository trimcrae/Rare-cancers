"""Verify archived response labels and sensitivity to assumptions about ongoing responses."""

import argparse
import hashlib
import itertools
import json
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def verify(args):
    meta = json.loads((HERE / "sources.json").read_bytes())
    path = (
        args.research / "literature/emc-census-2026-09-12/apatinib-2020-extraction.json"
    )
    record = json.loads(path.read_bytes())
    assert hashlib.sha256(path.read_bytes()).hexdigest() == meta["transcript"]["sha256"]
    raw = record["appendix_rows"]
    expected = [record["appendix_header"]] + raw
    assert {len(row) for row in expected} == {13} and len(expected) == 34
    for doc in args.docx:
        assert (
            hashlib.sha256(doc.read_bytes()).hexdigest()
            == record["source_appendix_sha256"]
            == meta["oldest"]["sha256"]
            == meta["waybackraw"]["sha256"]
        )
        with zipfile.ZipFile(doc) as z:
            root = ET.fromstring(z.read("word/document.xml"))
        rows = [
            [
                "".join(t.text or "" for t in cell.findall(".//{*}t"))
                for cell in r.findall("{*}tc")
            ]
            for r in root.findall(".//{*}tr")
        ]
        assert len(rows) == len(expected) and set(map(len, rows)) == {13}
        assert sum(x != y for a, b in zip(rows, expected) for x, y in zip(a, b)) == 27
        assert all(
            "".join(x.split()) == "".join(y.split())
            for a, b in zip(rows, expected)
            for x, y in zip(a, b)
        )
        print("Word document verified. All 442 cells match after normalizing spaces.")
    data = {int(r[0].replace(" ", "")): [s.strip() for s in r] for r in raw}
    assert set(data) == set(range(1, 34))
    emc = {i: (r[5], r[10], r[11]) for i, r in data.items() if r[1] == "4"}
    assert emc == {6: ("0", "PR", "4"), 14: ("2", "PR", "0"), 33: ("2", "SD", "4")}
    candidates = {i for i, r in data.items() if r[10] == "PR"}
    assert len(candidates) == 8
    ongoing = {i for i in candidates if data[i][11] == "0"}
    assert ongoing == {14, 18}
    assert {i for i in candidates if data[i][12] == "2020/2/2"} == {21}
    options = [
        set(ids)
        for ids in itertools.combinations(sorted(candidates), 6)
        if Counter(data[i][1] for i in ids) == {"0": 3, "1": 1, "2": 1, "4": 1}
    ]
    assert len(options) == 8
    for criterion, n, who in (
        (candidates, 8, {6, 14}),
        (ongoing, 3, {14}),
        (ongoing | {21}, 7, {6, 14}),
    ):
        keep = [s for s in options if len(s & criterion) >= 2]
        assert len(keep) == n and set.union(*keep) & emc.keys() == who
        print(
            "Allowed ongoing pool",
            sorted(criterion),
            "compatible groups",
            len(keep),
            "possible EMC responders",
            sorted(who),
        )
    for estimate, low, high in ((75.8, 87, 100), (61.9, 77, 100)):
        assert estimate < low < high
    if args.xml:
        assert (
            hashlib.sha256(args.xml.read_bytes()).hexdigest()
            == meta["xiexml"]["sha256"]
        )
        z = " ".join(
            "".join(ET.parse(args.xml).getroot().find("body").itertext()).split()
        )
        assert "75.8% (95% CI 87–100) and 24-month OS of 61.9% (95% CI 77–100)" in z
        assert (
            "2/6 (33.3%) still ongoing" in z and "15.0% for conventional CS (3/20)" in z
        )
        print("Article text checked.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--research", type=Path, default=HERE.parents[2])
    parser.add_argument("--xml", type=Path)
    parser.add_argument("docx", type=Path, nargs="*")
    verify(parser.parse_args())
