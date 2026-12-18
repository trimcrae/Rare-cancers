"""Run offline, optionally with the courses18/raw cache."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

base = Path(__file__).resolve().parent
manifest = json.loads((base / "sources.json").read_text())
ids = ["42172443", "32864096", "37829338", "31016866", "29546033"]
pmcs = ["PMC13203055", "PMC7453529", "PMC10565213", "PMC6558450", "PMC5837964"]
dois = [manifest["identifiers"][p]["doi"].lower() for p in pmcs]


def read(name, fields):
    with (base / name).open(encoding="utf8") as f:
        data = csv.DictReader(f)
        assert data.fieldnames == fields.split()
        rows = list(data)
        assert all(None not in x and all(x.values()) for x in rows)
        return rows


tests = read(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
areas = read("coverage.csv", "record area locator assessment outcome")
assert [x["id"] for x in tests] == [f"claims18-{i:02}" for i in range(1, 12)]
assert [x["report"] for x in tests] == [
    dois[i] for i in (0, 0, 1, 1, 1, 2, 2, 3, 3, 4, 4)
]
assert [x["id"] for x in tests if x["status"] == "conflict_as_printed"] == [
    "claims18-03"
]
assert all(
    x["status"] in {"compatible", "conditional", "conflict_as_printed", "unresolved"}
    and x["root"].startswith("claims18-")
    for x in tests
)
assert all(x["outcome"] in ["Checked", "Not applicable", "Unresolved"] for x in areas)
assert {x["record"] for x in areas} == {"PMID:" + i for i in ids}
for i in ids:
    assert {x["area"] for x in areas if x["record"] == "PMID:" + i} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "results",
        "linked sources",
    }


def km(values):
    # Unique times within each reconstructed endpoint.
    a = sorted((float(x.rstrip("*")), x.endswith("*")) for x in values)
    assert len(a) == len({x for x, _ in a})
    survival = Fraction(1)
    for j, (time, censored) in enumerate(a):
        if not censored:
            survival *= Fraction(len(a) - j - 1, len(a) - j)
            if survival <= Fraction(1, 2):
                return time


def replay(t, c, o):
    assert [km(x) for x in [t, c, o]] == [12.5, 1, 26.4]
    assert min(float(x.rstrip("*")) for x in t) > 6
    assert len(t) == len(o) == 5 and len(c) == 3


replay(
    ["13", "7.4", "22.2*", "7.5", "12.5"],
    ["0.5*", "0.3", "1"],
    ["26.4", "10.4", "23*", "19.2*", "12.5"],
)
assert sum([2, 1, 1, 3, 4, 5, 1, 2, 2, 1]) == 29 - 7 == 22 and round(400 / 22) == 18
assert 1 + 5 + 33 + 7 == 46 and 24 / 12 == 2


def text(node):
    return " ".join("".join(node.itertext()).split())


def table(node, n):
    return [
        [text(cell) for cell in row]
        for row in list(node.iter("table-wrap"))[n - 1].iter("tr")
    ]


def verify(raw):
    for k, v in manifest["items"].items():
        data = (raw / k).read_bytes()
        assert hashlib.sha256(data).hexdigest() == v["sha256"], k

    def xml(k):
        return ET.parse(raw / k).getroot()

    def obj(k):
        return json.loads((raw / k).read_text())

    pubs = {x.findtext(".//PMID"): x for x in xml("pm")}
    for i, p, doi, counts in zip(
        ids, pmcs, dois, [(1, 0, 0), (0, 2, 0), (0, 4, 1), (5, 2, 0), (0, 1, 0)]
    ):
        a = xml(p)
        assert a.findtext('.//article-id[@pub-id-type="doi"]').lower() == doi
        assert i == a.findtext('.//article-id[@pub-id-type="pmid"]')
        assert "extraskeletal myxoid chondrosarcoma" in text(a.find("body")).lower()
        assert (
            tuple(len(list(a.iter(k))) for k in ["table-wrap", "fig", "media"])
            == counts
        )
        assert not pubs[i].findall(".//CommentsCorrections")
        meta = obj(i + "pub")["message"]
        assert meta["DOI"].lower() == doi and not any(
            meta.get(k) for k in ["update-to", "updated-by", "relation"]
        )
    assert "single-arm, randomized" in text(xml(pmcs[1]))
    assert "durable, partial responses to sunitinib" in text(xml(pmcs[2]))
    a = table(xml("PMC4946242"), 2)
    treated, controls = a[2:7], a[8:11]
    assert [x[4] for x in treated if x[1] == "EMCS"] == ["SD", "SD"]
    assert all(x[1] == "MCS" for x in controls)
    replay([x[3] for x in treated], [x[3] for x in controls], [x[6] for x in treated])
    a = xml("PMC7674086")
    assert any(
        x[0].startswith("Extraskeletal myxoid") and x[2].startswith("4 ")
        for x in table(a, 1)
    )
    assert all(
        x in text(a)
        for x in [
            "extraskeletal myxoid chondrosarcoma (n=1)",
            "46 evaluable patients",
            "24 months",
            "48%",
        ]
    )
    a = table(xml(pmcs[3]), 2)[1:]
    assert len(a) == 10 and sum(int(x[1].split()[0]) for x in a) == 22
    comp = {x.findtext(".//PMID"): text(x) for x in xml("comparators")}
    assert all(
        x in comp["24703573"] for x in ["Six patients", "EWSR1-NR4A3", "8.5 months"]
    )
    assert all(
        x in comp["31331701"]
        for x in ["NCT02066285", "26 patients", "23 met", "22 patients", "four (18%"]
    )
    for trial, count in [
        ("NCT02267083", 22),
        ("NCT02066285", 96),
        ("NCT03277924", 197),
    ]:
        p = obj(trial)["protocolSection"]
        assert p["designModule"]["enrollmentInfo"]["count"] == count
        s = p["eligibilityModule"]["eligibilityCriteria"].lower()
        assert "extraskeletal myxoid chondrosarcoma" in s
        if count == 22:
            assert s.index("excluded are") < s.index("extraskeletal")
        if count == 96:
            assert "chondrosarcoma (stratum 2)" in s


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
    print("Source hashes and original data verified")
print(
    "11 checks across five reports. Mixed PFS 12.5 vs 1.0 and treated OS 26.4 months."
)
