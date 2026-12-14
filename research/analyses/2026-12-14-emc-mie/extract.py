"""Verify the extracts against versioned full-text XML."""

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent


def extract(year, xml):
    root = ET.fromstring(xml)
    rows = {}
    for i, t in enumerate(root.findall(".//table-wrap"), 1):
        rows[i] = [
            [" ".join("".join(v.itertext()).split()) for v in r]
            for r in t.findall(".//tbody/tr")
        ]
    # 2026 JATS uses rowspan for the first column of binary variables.
    if year == 2026:
        for n, width in ((1, 4), (2, 5), (3, 8)):
            for r in rows[n]:
                if len(r) == width - 1:
                    r.insert(0, "")
                assert len(r) == width
    hr = []
    for n, model, col in {
        2017: [(2, "single", 1), (3, "adjusted", 1)],
        2021: [(5, "adjusted", 2)],
        2026: [(3, "single", 2), (3, "adjusted", 5)],
    }[year]:
        label = ""
        for j, r in enumerate(rows[n], 1):
            if (
                r[0]
                and not r[0].startswith("&emsp,")
                and r[0] not in ("Complete", "RFA")
            ):
                label = r[0]
            if not r[col + 1]:
                continue
            desc = " ".join(
                dict.fromkeys(
                    s.replace("&emsp,", "")
                    for s in [label, *r[: 1 if year == 2017 else 2]]
                    if s
                )
            )
            lo, hi = r[col + 1].split("–")
            hr.append([year, n, j, model, desc, r[col], lo, hi, r[col + 2]])
    if year != 2026:
        return hr, []
    text = " ".join("".join(root.find(".//body").itertext()).split())
    for phrase in [
        "324 lung metastases were treated across 209 RFA sessions",
        "Of the 342 tumors, 266 (78%)",
        "30 of the 266 tumors (11%)",
        "28 tumors ≥2 cm, local progression was found in 10 tumors",
        "20 of the 235 tumors <2 cm (8%) (p = 0.0002",
        "36% of patients with tumors >2 cm",
        "chemotherapy was administered to 18 patients before the initial RFA",
    ]:
        assert phrase in text, phrase
    comparisons = []
    for i in [2, 4, 6, 10, 12, 18]:
        a, b = rows[2][i : i + 2]
        assert rows[1][i][0:2] == a[0:2]
        comparisons.append(
            [
                a[0],
                a[1],
                rows[1][i][2],
                b[1],
                rows[1][i + 1][2],
                a[2],
                b[2],
                a[3],
                b[3],
                a[4],
            ]
        )
    return hr, comparisons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--online", action="store_true")
    group.add_argument(
        "--local", type=Path, help="Directory of 2017.xml, 2021.xml and 2026.xml"
    )
    parser.add_argument(
        "--write", action="store_true", help="Rebuild inputs instead of comparing"
    )
    args = parser.parse_args()
    hr = [
        ["year", "table", "body_row", "model", "variable", "hr", "lower", "upper", "p"]
    ]
    comparisons = [
        [
            "variable",
            "first",
            "all_first",
            "second",
            "all_second",
            "complete_first",
            "complete_second",
            "incomplete_first",
            "incomplete_second",
            "p",
        ]
    ]
    for year, data in json.loads((HERE / "sources.json").read_text()).items():
        info = data["xml"]
        xml = (
            (args.local / f"{year}.xml").read_bytes()
            if args.local
            else urlopen(info["url"], timeout=30).read()
        )
        assert hashlib.sha256(xml).hexdigest() == info["sha256"], year
        h, c = extract(int(year), xml)
        hr.extend(h)
        comparisons.extend(c)
    for fname, rows in [("estimates.csv", hr), ("prior.csv", comparisons)]:
        buf = io.StringIO()
        csv.writer(buf, lineterminator="\n").writerows(rows)
        if args.write:
            (HERE / fname).write_text(buf.getvalue())
        else:
            assert (HERE / fname).read_text() == buf.getvalue(), fname
        print(fname, len(rows) - 1, "data rows")


if __name__ == "__main__":
    main()
