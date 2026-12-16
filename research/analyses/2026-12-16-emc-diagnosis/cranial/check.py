"""Reconstruct cranial series from publication rows. Optionally check original files."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from statistics import mean, median

here = Path(__file__).resolve().parent


def read(stem):
    with (here / f"{stem}.csv").open() as f:
        return list(csv.DictReader(f))


meta = json.loads((here / "sources.json").read_text())
checks = read("checks")
assert [r["id"] for r in checks] == [f"cranial-{i:02}" for i in range(1, 60)]
assert all(
    len(r) == 10
    and all(r.values())
    and r["report"] in {d["doi"] for d in meta["identifiers"].values()}
    for r in checks
)
c = read("cai")
assert [r["case"] for r in c] == list(map(str, range(1, 15)))
age = [int(r["age"]) for r in c]
assert (sum(age), median(age), sum(int(r["size_mm"]) for r in c)) == (440, 28, 704)
assert round(1200 / 14, 1) == 85.7
assert sum(r["surgery"] == "GTR" for r in c) == 9
assert [r["case"] for r in c if r["rec"] == "NA"] == ["1", "6", "8"]
obs = [r for r in c if r["rec"] != "NA"]
assert len(obs) == 11 and sum(r["surgery"] == "GTR" for r in obs) == 7
assert [sum(int(r[k]) for r in obs) for k in ("rt", "ct", "rec", "lung", "death")] == [
    9,
    3,
    4,
    1,
    3,
]
assert [r["case"] for r in obs if r["rec"] == "1"] == ["2", "4", "7", "9"]
assert [r["case"] for r in obs if r["lung"] == "1"] == ["9"]
assert [r["case"] for r in obs if r["death"] == "1"] == ["4", "5", "7"]
assert all((r["grade"] == "G3") == (r["death"] == "1") for r in obs)
assert [r["case"] for r in obs if r["death"] == "1" and r["surgery"] == "GTR"] == ["7"]
assert c[6]["months"] == "3" and c[6]["ct"] == "0" and c[6]["rt"] == "1"
assert 4 / 11 > 4 / 14 > 21 / 78 > 3 / 12 and 3 / 11 < 60 / 78
assert [sum(int(r["age"]) >= 18 for r in a) for a in (obs, c)] == [10, 12]
assert sum(int(r["age"]) >= 18 and r["rec"] == "1" for r in obs) == 3
print("Cai recurrence 4/11 followed, even 4/14 exceeds 21/78. Lung case 9 only.")

z = read("zhu")
assert len(z) == len({r["ref"] for r in z}) == 16
ages = [int(r["age"]) for r in z]
assert (median(ages), min(ages), max(ages), sum(a < 18 for a in ages)) == (
    42,
    12,
    75,
    2,
)
assert sum(r["sex"] == "M" for r in z) == 6
revised = [35 if r["ref"] == "20" else int(r["age"]) for r in z]
assert (median(revised), max(revised)) == (40, 70)
assert [sum(r[k] == "Y" for r in z) for k in ("dura", "bone")] == [6, 2]
sizes = [float(r["size_cm_max"]) for r in z if r["size_cm_max"] != "NA"]
assert (len(sizes), min(sizes), max(sizes), mean(sizes)) == (8, 2, 7, 3.7625)
assert [r["ref"] for r in z if r["met"] == "Y"] == ["9"]
assert [r["ref"] for r in z if r["rec"] == "NA"] == ["13", "16", "18"]
possible = [r for r in z if r["surgery"] == "GTR"]
assert len(possible) == 13
# Any choice of nine GTR cases, even allowing rows with unspecified outcomes.
assert all(
    not any(r["rt"] == "RT" and r["rec"] == "Y" for r in group)
    for group in combinations(possible, 9)
)
rows = [r for r in z if r["rec"] != "NA" and r["ref"] not in ("6", "11")]
assert Counter(r["surgery"] for r in rows) == {"GTR": 9, "PR": 1, "STR": 1}
g = [r for r in rows if r["surgery"] == "GTR"]


def events(group, labels):
    selected = [r for r in group if r["rt"] in labels]
    assert all(r["rec"] in ("Y", "N") for r in selected)
    return sum(r["rec"] == "Y" for r in selected), len(selected)


assert [
    events(g, k) for k in [{"-"}, {"pre"}, {"RT"}, {"-", "pre"}, {"RT", "pre"}]
] == [(4, 5), (1, 1), (0, 3), (5, 6), (1, 4)]
uncertain = [r for r in g if r["ref"] != "19"]
assert events(uncertain, {"RT", "pre"}) == (1, 3) and events(uncertain, {"RT"}) == (
    0,
    2,
)
assert [r["ref"] for r in g if r["rt"] == "pre"] == ["17"]
assert [(r["rec"], r["fu"]) for r in g if r["rt"] == "pre"] == [("Y", "10 mo")]
assert sorted(int(r["fu"].split()[0]) for r in g if r["rt"] == "RT") == [12, 20, 36]
assert Fraction(4 - 1, 4) > Fraction(1, 2)
old = [26, 28, 21, 17, 43, 70, 39, 69, 43, 37, 12, 55]
assert [median(old), median(old + [41])] == [38, 39]
print(
    "Zhu GTR recurrence in candidate subset. No radiation listed 4/5, preoperative 1/1, other RT 0/3. No RT row with Y except preoperative. No replacement rates."
)


def text(node):
    return " ".join("".join(node.itertext()).split())


def verify(path):
    for key, v in meta["items"].items():
        if "sha256" in v:
            data = (path / key).read_bytes()
            assert hashlib.sha256(data).hexdigest() == v["sha256"], key
    assert (path / "pdf").read_bytes() == (path / "pubpdf").read_bytes()

    def xml(name):
        return ET.parse(path / name)

    def table(name, i=1):
        node = xml("PMC" + name).findall(".//table-wrap")[i - 1]
        return [[text(c) for c in r] for r in node.findall(".//tbody/tr")]

    def pdf(name, p):
        return " ".join(
            subprocess.check_output(
                ["pdftotext", "-f", str(p), "-l", str(p), str(path / name), "-"],
                text=True,
            ).split()
        )

    a, b, d, e, f = [table("10288519", i) for i in range(1, 6)]
    assert (
        "extraskeletal myxoid" in b[6][1]
        and "mesenchymal" in b[8][1]
        and "meningeoma" in d[6][-1]
    )
    assert "20 days" in f[4][3] and f[4][1] == "Yes*"
    for r, i, j, k in zip(c, a, b, e, strict=True):
        assert r["case"] == i[0] == j[0] == k[0]
        assert [r["age"], r["size_mm"], r["grade"]] == [i[2], i[5], j[2]]
        assert r["surgery"] == ("GTR" if k[2].startswith("gross") else "STR")
    for row, r in zip(f, obs, strict=True):
        assert r["case"] == row[0] and r["months"] == row[4].split(",")[-1].strip()
        assert [r[key] == "1" for key in ("rt", "ct", "rec", "lung", "death")] == [
            v.startswith(prefix)
            for v, prefix in zip(
                row[1:3] + row[3].split("/") + [row[4]],
                ["Yes"] * 4 + ["Dead"],
                strict=True,
            )
        ]
    for a, r in zip(table("9131214"), z, strict=True):
        ref = re.search(r"\[(\d+)\]", a[0])
        assert r["ref"] == (ref.group(1) if ref else "self")
        assert [r["sex"], r["age"]] == a[1].split("/")
        assert r["size_cm_max"] == (
            max(a[4].split(" × "), key=float) if a[4] != "NA" else "NA"
        )
        assert [r["dura"], r["bone"]] == a[6:8]
        assert a[8].startswith(r["surgery"])
        assert r["rt"] == (
            "pre"
            if "preoperative" in a[8]
            else "RT"
            if "RT" in a[8]
            else "proton"
            if "proton" in a[8]
            else "-"
        )
        assert [r["rec"], r["met"], r["fu"]] == a[9:]
    assert "preoperative RT" in pdf("zhupdf", 5) and "4/5" in pdf("zhupdf", 9)
    assert "complete surgical excision" in text(xml("PMC5708947").getroot())
    page = pdf("cerebpdf", 2)
    assert "STL" in page and "subtotal resection" in page and "Present case" in page
    for name, expected in [
        ("8561226", "Subtotal"),
        ("8426030", "STR"),
        ("11226283", "STR"),
        ("9131214", "GTR"),
        ("12750061", "GTR"),
    ]:
        rows = [row for row in table(name) if "Qin" in " ".join(row)]
        assert len(rows) == 1 and expected in " ".join(rows[0])
    assert "4,060" in " ".join(table("8561226")[-2])
    assert text(xml("PMC5820899").getroot()).count("35-year-old") >= 2
    refs = {
        x.findtext("PMID"): text(x)
        for x in xml("pubrefs").findall(".//MedlineCitation")
    }
    assert (
        "17 year-old female" in refs["12181708"]
        and "16 and 19 months" in refs["12181708"]
    )
    assert "residual tumor enlarged" in refs["18976082"]
    assert "right frontal mass" in refs["22426765"]
    assert "intraparenchymal" in refs["12692436"]
    assert "32×63×48" in text(xml("PMC3483328").getroot())
    sra = xml("sraxml")
    assert [v.text for v in sra.findall(".//INSTRUMENT_MODEL")] == [
        "Illumina HiSeq 4000"
    ] * 4
    assert {x.get("accession") for x in sra.findall(".//RUN")} == {
        x["run_accession"] for x in json.loads((path / "ena").read_text())
    }
    assert "NovaSeq4000" in text(xml("PMC10288519").getroot())
    word = ET.fromstring(zipfile.ZipFile(path / "rafa").read("word/document.xml"))
    assert any(
        "SH3BP5" in text(row) and "Cai" in text(row) for row in word.findall(".//{*}tr")
    )
    assert [
        json.loads((path / n).read_text())["message"]["total-results"]
        for n in ("updates", "cerebupd", "zhuupdates")
    ] == [0, 0, 0]
    print(
        "Source hashes, case rows, PDF anchors, citation checks and public metadata passed."
    )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
