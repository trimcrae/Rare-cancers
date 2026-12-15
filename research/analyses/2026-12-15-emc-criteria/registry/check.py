"""Check GEIS-52 timing sensitivity. Optional original files in the raw directory."""

import calendar
import csv
import hashlib
import json
import subprocess
import sys
from datetime import date, timedelta
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
with (HERE / "plot.csv").open() as f:
    rows = [
        (r["label"], int(r["y"]), int(r["x"]), int(r["arrow"]))
        for r in csv.DictReader(f)
    ]
assert len(rows) == 49 and sum(r[3] for r in rows) == 12
assert [r[2] for r in rows if r[0] == "EMC"] == [779, 662, 630, 481]
assert min((r[2] - 3 - 36) * 25 / 961 for r in rows if r[0] == "EMC") > 11


# All hypothetical start dates within either accrual period, end-of-month clamped.
def gap(dt):
    year, month = divmod(dt.month - 1 + 6, 12)
    year += dt.year
    month += 1
    then = date(year, month, min(dt.day, calendar.monthrange(year, month)[1]))
    return (then - dt).days - 24 * 7


for start, end in [
    (date(2017, 5, 31), date(2019, 4, 18)),
    (date(2020, 5, 1), date(2024, 7, 31)),
]:
    assert {gap(start + timedelta(days=k)) for k in range((end - start).days + 1)} == {
        13,
        14,
        15,
        16,
    }


def km(t, move):
    n = len(rows)
    s = Fraction(1)
    for _, _, x, arr in sorted(rows, key=lambda r: r[2]):
        if Fraction(25 * (x + move - 36), 961) > t:
            break
        if not arr:
            s *= Fraction(n - 1, n)
        n -= 1
    return n, round(float(s) * 100, 1)


for when, expected in [
    (Fraction(24 * 7 * 12 * 4, 1461), [(22, 48.3), (23, 50.5), (23, 50.5)]),
    (6, [(21, 46.1), (22, 48.3), (22, 48.3)]),
]:
    assert [km(when, d) for d in [-3, 0, 3]] == expected


def extreme(t, side):
    # Fixed axis and integer pixels. Tied events precede censoring.
    limit = 36 + t * Fraction(961, 25)
    positions = []
    for _, _, x, arrow in rows:
        if arrow:
            # Censoring before an event increases its proportional impact.
            new = x + 3 * side
        elif side == 1:
            # Exclude any optional event, otherwise move it before censorings.
            new = x + 3 if x + 3 > limit else x - 3
        else:
            # Include any possible event, as late as possible while included.
            new = max(x - 3, min(int(limit), x + 3))
        assert abs(new - x) <= 3
        positions.append((new, arrow))
    n = len(rows)
    s = Fraction(1)
    for x, arrow in sorted(positions):
        if x > limit:
            break
        if not arrow:
            s *= Fraction(n - 1, n)
        n -= 1
    return round(float(s) * 100, 1)


assert [extreme(Fraction(24 * 7 * 12 * 4, 1461), i) for i in (-1, 1)] == [48.2, 50.5]
assert [extreme(6, i) for i in (-1, 1)] == [46.0, 48.4]


def verify(path):
    import numpy as np
    import pymupdf
    from lxml import etree, html

    def read(name):
        return (path / name).read_bytes()

    def pages(name):
        s = subprocess.check_output(
            ["pdftotext", "-layout", str(path / name), "-"]
        ).decode()
        return [""] + [" ".join(p.split()) for p in s.split("\f")]

    sources = json.loads((HERE / "sources.json").read_text())
    for name, record in sources.items():
        if "sha256" in record:
            assert hashlib.sha256(read(name)).hexdigest() == record["sha256"], name
    v = pages("v8.pdf")
    for s in [v[24], v[45], pages("contract_11.pdf")[22]]:
        assert "at 6 months (24 weeks) since enrollment date" in s
    for quote in [
        "Decrease in size ≥ 10% of SLD or decrease",
        "density ≥ 15% UH",
        "Decrease of 30%",
        "New intra-tumor nodules",
        "every 8 weeks",
        "Sum of longest diameter",
        "axial sections",
    ]:
        assert quote in v[50], quote
    assert v[14].count("Choi") == 2 and "Choi" in v[61] and "Choi" not in v[62]
    assert "EMC" in v[62] and "RECIST 1.1" in v[62]
    assert (
        "Choi" in pages("summary_8.pdf")[5]
        and "cohorte SFT" in pages("summary_12.pdf")[14]
    )
    for file in ["edsp", "it"]:
        doc = html.fromstring(read(file))
        tr = [" ".join(" ".join(r.itertext()).split()) for r in doc.xpath("//tr")]

        def row(prefix, table=tr):
            return next(s for s in table if s.startswith(prefix + " "))

        assert "GEIS-52" in row("A.4.1")
        assert ("first dose" if file == "edsp" else "after enrollment") in row("E.5.1")
        assert "Choi" in row("E.5.2") and "3 months" in row("E.5.2.1")
    j = json.loads(read("nct"))
    assert not j.get("hasResults") and not json.loads(read("ctis"))["results"]
    outcomes = j["protocolSection"]["outcomesModule"]
    assert [
        s["measure"] for s in outcomes["secondaryOutcomes"] if "Choi" in str(s)
    ] == ["Stage 1 (PHASE 2)"]
    assert any(
        "EMC" in r["description"] and "after enrollment" in r["description"]
        for r in outcomes["primaryOutcomes"]
    )
    text = " ".join(" ".join(etree.fromstring(read("article")).itertext()).split())
    for q in [
        "measured from the date of enrollment",
        "every 8 weeks",
        "46 and 40, respectively",
        "25 patients with partial response",
    ]:
        assert q in text, q
    supp = pages("imm-s3")
    assert "Choi" not in " ".join(supp)
    assert "higher than 6.0 months" in supp[5] and "lower than 6.0 months" in supp[5]
    # Recheck each fixed row from the earlier Figure 3 extraction.
    with pymupdf.open(stream=read("imm-s3main"), filetype="pdf") as d:
        pix = pymupdf.Pixmap(d, d[5].get_images()[1][0])
        img = (
            np.frombuffer(pix.samples, dtype=np.uint8).reshape(649, 1033, 3).astype(int)
        )
        labels = ["UPS", "EMC", "ASPS", "SFT", "ES", "CCS", "SS", "ANG"]
        colors = img[436:570:19, 779].copy()
        colors[-1] = [255, 0, 0]
        for label, y, x, arr in rows:
            dist = np.max(
                np.abs(img[y - 3 : y + 4] - colors[labels.index(label)]), axis=2
            )
            assert np.median(dist[:, 42]) <= 15
            assert (
                np.flatnonzero(
                    np.median(dist[:, : 730 if y > 425 else 995], axis=0) <= 15
                )[-1]
                == x
            )
            assert (
                int((img[y - 4 : y + 5, x + 1 : x + 40].max(axis=2) < 60).sum() > 65)
                == arr
            )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print("GEIS-52 timing and mixed-cohort sensitivity checked")
