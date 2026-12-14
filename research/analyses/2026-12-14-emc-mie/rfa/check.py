"""Check the same reported baseline fields in Tables 1 and 2, with optional JATS replay."""

import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).parent
# Overall, complete, incomplete. Each variable uses two consecutive rows.
CATEGORIES = [
    ((29, 14, 15), (23, 13, 10)),
    ((14, 7, 7), (38, 20, 18)),
    ((12, 6, 6), (40, 21, 19)),
    ((1, 1, 0), (51, 26, 25)),
    ((18, 16, 16), (34, 11, 9)),
    ((20, 12, 8), (32, 15, 17)),
]
CONTINUOUS = [
    ((55, 48, 61), ((12, 87), (19, 82), (12, 87))),
    ((20, 28, 12), ((0, 107), (0, 107), (0, 68))),
    ((5, 2, 6), ((1, 20), (1, 7), (1, 17))),
    ((13, 12, 14), ((3, 40), (3, 35), (5, 33))),
]
N = (52, 27, 25)


def check_jats(path):
    raw = path.read_bytes()
    assert (
        hashlib.sha256(raw).hexdigest()
        == json.loads((ROOT / "sources.json").read_text())["PMC13017976"]["sha256"]
    )
    doc = ET.fromstring(raw)

    def text(x):
        return " ".join("".join(x.itertext()).split())

    tables = [
        [[text(c) for c in r] for r in t.findall(".//tr")]
        for t in doc.findall(".//table-wrap")[:2]
    ]
    a, b = tables
    assert len(a) == len(b) == 21
    assert (
        tuple(int(re.search("n = ([0-9]+)", x).group(1)) for x in [a[0][2], *b[0][2:4]])
        == N
    )

    def row(i):
        cells = [a[i][-2], *b[i][-3:-1]]
        assert a[i][:-2] == b[i][:-3]
        return tuple(
            tuple(map(int, re.findall("[0-9]+", x)))
            if len(re.findall("[0-9]+", x)) > 1
            else int(x.split()[0])
            for x in cells
        )

    assert [(row(i), row(i + 1)) for i in [3, 5, 7, 11, 13, 19]] == CATEGORIES
    assert [(row(i), row(i + 1)) for i in [1, 9, 15, 17]] == CONTINUOUS
    assert not doc.findall(".//supplementary-material")
    assert all(
        x in text(doc)
        for x in (
            "137 of 209 sessions (64%)",
            "75 of these sessions (54.7%)",
            "76 sessions",
            "76 patients",
            "18 patients with 59 sessions",
            "18 patients before the initial RFA",
        )
    )
    print(
        "Verified JATS against version 1 digest, matched 20 rows, safety and overlap."
    )


def check_related(html, xml):
    receipts = json.loads((ROOT / "sources.json").read_text())
    for k, f in [("ol2011", html), ("tokais3", xml)]:
        assert hashlib.sha256(f.read_bytes()).hexdigest() == receipts[k]["sha256"]
    first = " ".join(re.sub("<[^>]+>", " ", html.read_text()).split())
    assert all(
        x in first
        for x in (
            "extra-skeletal myxoid chondrosarcoma (n=2)",
            "ESCS Lung Lymph node Lung 59",
            "ESCS, extra-skeletal chondro-sarcoma.",
            "RF ablation alone (n=5)",
            "lung RF ablation and chemotherapy (n=6)",
            "metastasectomy and lung RF ablation (n=1)",
        )
    )
    second = " ".join("".join(ET.parse(xml).getroot().itertext()).split())
    assert all(
        x in second
        for x in (
            "conventional chondrosarcoma (n=14",
            "dedifferentiated chondrosarcoma (n=5)",
            "mesenchymal chondrosarcoma (n=1)",
        )
    )
    print("2011 death series and 2016 Tokai study source checks passed.")


def main():
    if len(sys.argv) == 4:
        check_related(Path(sys.argv[2]), Path(sys.argv[3]))
    if len(sys.argv) > 1:
        check_jats(Path(sys.argv[1]))
    assert N[0] == sum(N[1:])
    assert all(tuple(x + y for x, y in zip(*pair)) == N for pair in CATEGORIES)
    assert [
        i for i, pair in enumerate(CATEGORIES) if any(x != y + z for x, y, z in pair)
    ] == [4]
    assert all(v not in (18, 34) for v in (16 + 16, 11 + 9))
    badmeans = []
    maxima = []
    for i, ((overall, c, d), (r, s, t)) in enumerate(CONTINUOUS):
        assert r[0] == min(s[0], t[0])
        if r[1] != max(s[1], t[1]):
            maxima.append((r[1], max(s[1], t[1])))
        pooled = (c * N[1] + d * N[2]) / N[0]
        if abs(overall - pooled) > 1:
            badmeans.append(i)
    assert maxima == [(20, 17), (40, 35)] and badmeans == [2]
    assert round(13700 / 209, 1) == 65.6 and round(7500 / 137, 1) == 54.7
    assert 76 + 1 + 1 == 78 and 76 > N[0]
    print(
        "Unreconciled baseline margins: prior chemotherapy, maximum count and diameter, rounded mean count. Pneumothorax 65.6% of sessions."
    )


if __name__ == "__main__":
    main()
