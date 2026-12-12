"""Optional PDF text check. Requires pdftotext -layout paz.pdf paz.txt."""

import csv
import hashlib
from pathlib import Path

if Path("paz.pdf").exists():
    assert (
        hashlib.sha256(Path("paz.pdf").read_bytes()).hexdigest()
        == "d4c465946c1a167b0e142835e362d2b69fd9936d3b869684b3ae5215ec423b7d"
    )
s = Path("paz.txt").read_text()
for pre in ["", "angiogenesis_", "prpd_"]:
    if not pre:
        p = s.split("FDR p-value")[1].split("2-2: Functional annotation")[0]
        rows = [x.split() for x in p.splitlines() if len(x.split()) == 5]
    elif pre == "angiogenesis_":
        p = s.split("Gene symbol    Fold Change")[1].split("2-5: Top 10 IPA")[0]
        rows = [
            [x[0], None, x[1]]
            for r in p.splitlines()
            if (x := r.split()) and x[-1] == "x"
        ]
    else:
        p = s.split("Comparison:4 PR vs 2 PD")[1].split("Supplementary Table 3:")[0]
        rows = [x.split() for x in p.splitlines() if "E-" in x or "E+" in x]
    with open("inputs/" + pre + "signs.csv") as f:
        expected = list(csv.reader(f))[1:]
    got = [
        [
            x[0],
            str(1 if float(x[2]) > 0 else -1),
            "" if pre == "angiogenesis_" else str(int(float(x[-1]) <= 0.05)),
        ]
        for x in rows
    ]
    assert got == expected
    print("Matched", len(got), "rows")
