"""Recheck extractions. Optional source directory requires Poppler pdftotext."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
META = json.loads((HERE / "sources.json").read_text())


def rows(file):
    with (HERE / file).open(encoding="utf8", newline="") as handle:
        return list(csv.DictReader(handle))


def norm(x):
    return " ".join("".join(x.itertext()).split())


def percent(n, d):
    return round(100 * n / d, 1)


data = rows("checks.csv")
cov = rows("coverage.csv")
edges = rows("passages.csv")
ex = rows("exclusions.csv")
assert [r["id"] for r in data] == [f"penile-{i:02d}" for i in range(1, 55)]
assert len(edges) == 27 and len(ex) == 3
assert {r["status"] for r in data} == {
    "compatible",
    "unresolved",
    "conditional",
    "conflict_as_printed",
}
assert all(r["root"].startswith("penile-") and all(r.values()) for r in data)
assert all(r["report"] in META["identifiers"] for r in data)
assert all(r["outcome"] in {"Checked", "Unresolved", "Not applicable"} for r in cov)
complete = {
    "PMID:34381680",
    "PMID:35812465",
    "PMID:20694088",
    "PMID:29118536",
    "W2786940994",
}
areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
assert len({r["record"] for r in cov}) == 11
assert not {r["record"] for r in ex} & {r["record"] for r in cov}
for record in {r["record"] for r in cov}:
    assert ({r["area"] for r in cov if r["record"] == record} == areas) == (
        record in complete
    )
byroot = {r["root"][7:]: r for r in data}
assert "16%" in byroot["x-denom"]["reported"]
assert byroot["x-time"]["status"] == "compatible"
assert byroot["q-overlap"]["status"] == "unresolved"
assert (
    byroot["q-guideline"]["status"]
    == byroot["x-denom"]["status"]
    == "conflict_as_printed"
)

# Elarabi Table 1, in printed order. Bounds are transcription, not clinical reference limits.
labs = [
    (6.9, 4, 10),
    (184, 15, 400),
    (13, 13, 17),
    (78, 62, 106),
    (79, 0, 5),
    (302, 0, 41),
    (37.2, 0, 5.1),
    (1439, 13, 16),
    (3000, 13, 16),
    (271, 135, 225),
    (21.9, 0, 29),
    (0.9, 3.8, 5),
]
assert [i for i, (n, a, b) in enumerate(labs, 1) if not a <= n <= b] == [
    5,
    6,
    7,
    8,
    9,
    10,
    12,
]
assert percent(47, 296) == 15.9
assert percent(11, 86) == 12.8 and percent(4, 40) == 10
assert "76.5%" in byroot["q-survival"]["test"]
# One case cannot yield either 16% patient fraction.
assert 16 not in {percent(k, 1) for k in range(2)}
assert "91%" in byroot["s-survival"]["reported"] and percent(99 - 18, 99) == 81.8
assert 48 + 41 + 10 == 99
# Mixed cohort totals. Recurrence is person-based even if events repeat.
assert 15 + 23 == 27 + 11 == 32 + 6 == 34 + 4 == 38
assert 11 + 4 == 14 + 1 == 15 and 16 + 7 == 18 + 5 == 23
assert (percent(4, 11), percent(4, 15), percent(7, 11)) == (36.4, 26.7, 63.6)
assert 18 + 6 + 4 + 1 + 1 + 1 == 31 and 2 + 1 + 1 + 1 + 1 + 1 == 7
assert (percent(18, 38), percent(18, 31)) == (47.4, 58.1)
assert 7 + 15 == 22 and 22 + 8 + 4 + 2 + 2 == 38
means = (12, 25.9)
assert round((15 * means[0] + 23 * means[1]) / 38, 2) == 20.41 and max(means) < 36.05
assert abs(1096.81 / 30.43 - 36.05) < 0.02
assert (percent(13 + 19, 38), percent(31, 38), percent(29, 38)) == (84.2, 81.6, 76.3)
assert (percent(24, 38), percent(17, 38), percent(24, 34), percent(17, 34)) == (
    63.2,
    44.7,
    70.6,
    50.0,
)
assert 8 + 18 + 3 + 3 == 32 and 2 + 15 + 2 + 5 == 24 and 9 + 6 + 2 + 2 == 19
assert [percent(k, 38) for k in [6, 3, 2, 4, 11]] == [15.8, 7.9, 5.3, 10.5, 28.9]
assert 81 - 77 == 4 and 14 - 10 == 4
items = META["items"]
assert all(
    r.get("url") and r.get("checked") and (r.get("sha256") or r.get("error"))
    for r in items.values()
)
assert items["jamArk10"]["sha256"] == items["jamArk11"]["sha256"]
print(
    f"{len(data)} checks, {len(cov)} coverage entries, {len(edges)} linked uses, {len(ex)} proposed exclusions. Arithmetic and ledger verified."
)

if len(sys.argv) == 1:
    sys.exit(0)
raw = Path(sys.argv[1])
hashed = 0
for key, receipt in items.items():
    if "sha256" not in receipt:
        continue
    b = (raw / key).read_bytes()
    assert (
        len(b) == int(receipt["bytes"])
        and hashlib.sha256(b).hexdigest() == receipt["sha256"]
    ), key
    hashed += 1


def xml(key):
    return ET.parse(raw / key)


def get(key):
    return json.loads((raw / key).read_bytes())


def pdf(key):
    run = subprocess.run(
        ["pdftotext", str(raw / key), "-"], check=True, capture_output=True
    )
    return " ".join(run.stdout.decode().replace("\u00ad", "").split())


def has(s, *phrases):
    for phrase in phrases:
        assert phrase.lower() in s.lower(), phrase


a = xml("PMC8339337")
b = xml("PMC9263521")
table = []
for row in a.findall(".//table-wrap//tr")[1:]:
    _, val, limits = map(norm, row.findall("td"))
    pair = re.findall(r"\d+(?:\.\d+)?", limits)[:2]
    table.append((float(val), *map(float, pair)))
assert table == labs
for x in [a, b]:
    has(
        norm(x.getroot()),
        "Hamad Medical Corporation",
        "pancreatitis",
        "spongiosum",
        "800 mg daily",
        "EWSR1",
        "stable lung",
        "metabolic response",
    )
    assert len(x.findall(".//fig")) == 3
    assert x.find(".//supplementary-material") is None
has(
    norm(a.getroot()),
    "remission for the following year",
    "followed by chemotherapy",
    "5–30 mm",
    "37.2",
    "mmol/L",
)
has(
    norm(b.getroot()),
    "2 months",
    "3-months-interval",
    "failed to detect",
    "endocrine failure",
)
assert {norm(x) for x in a.findall(".//contrib/name/surname")}.isdisjoint(
    {norm(x) for x in b.findall(".//contrib/name/surname")}
)
for k in ["esmopdf1", "esmopdf8"]:
    has(
        pdf(k),
        "all CSs of the pelvis",
        "excised with wide margins",
        "Mesenchymal CS",
        "Dedifferentiated CS",
    )
case = pdf("ark2")
has(
    case,
    "4-year follow up",
    "Sixteen percent of our patients",
    "16% of our cases",
    "no recurrence",
    "Figure 3 Histopathology",
    "Tateishi",
)
assert len(re.findall("Figure 2 ", case)) >= 2
w = get("w")["abstract_inverted_index"]
idx = " ".join(
    token
    for _, token in sorted((i, token) for token, indexes in w.items() for i in indexes)
)
has(idx, "2 year", "4 years")
has(
    pdf("urol5"),
    "91% overall",
    "12 months",
    "not been reported",
    "mesenchymal chondrosarcoma",
    "upper extremities",
)
j = pdf("jamArk10")
has(j, "no evidence of cardiac metastasis", "77 HU", "81", "14 mm", "45x20 mm")
assert not re.search(r"myxoid|EWSR1|NR4A3", j, re.IGNORECASE)
for p in ["PMC7784739", "PMC8210708"]:
    assert not re.search(r"myxoid|EWSR1|NR4A3", norm(xml(p).getroot()), re.IGNORECASE)
pms = {
    r.findtext(".//PMID"): norm(r.find(".//Abstract"))
    if r.find(".//Abstract") is not None
    else ""
    for key in ["pub", "poolB", "refs0"]
    for r in xml(key).iter("PubmedArticle")
}
has(pms["15157219"], "urethroplasty followed by combination chemotherapy")
has(
    pms["10366145"],
    "99 cases",
    "median, 9 years",
    "90%, 70%, and 60%",
    "18 of these",
    "proximal extremity or limb girdle",
)
has(pms["35144048"], "76.5%", "270")
has(pms["15471258"], "mesenchymal chondrosarcoma")
has(pms["4035849"], "nine local recurrences", "two metastatic lung lesions")
has(
    norm(xml("PMC2779719").find(".//table-wrap")), "Abdomen/retroperitoneum/pelvis1113%"
)
has(norm(xml("PMC10051176").getroot()), "10~13%")
has(norm(xml("PMC12481103").getroot()), "10–13")
d = xml("PMC5656959")
assert len(d.findall(".//table-wrap")) == 2
has(
    norm(d.getroot()),
    "36.05 months",
    "EWSR1",
    "myxoid chondrosarcoma",
    "76.3%",
    "81.6%",
)
has(norm(xml("PMC8812161").getroot()), "n=31, 81.6%", "n=24", "44.7%")
for m in [
    "34381680",
    "35812465",
    "29118536",
    "20694088",
    "35466656",
    "41036096",
    "36984455",
    "33426492",
    "34194145",
    "558675",
    "15157219",
    "18308379",
]:
    assert get("up" + m)["message"]["total-results"] == 0
assert get("cross4035849")["message"]["total-results"] == 0
print(
    f"Verified {hashed} source hashes and XML, index and PDF anchors. Image interpretations require independent review."
)
