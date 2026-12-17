import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


assert len(read("checks.csv")) == 12
assert sum((16, 5, 3, 2, 2, 1)) == 29 and 29 - 1 - 6 == 22 and round(5 / 30 * 100) == 17
assert 0.7 * 12 < 24
if len(sys.argv) > 1:
    import numpy as np
    from PIL import Image

    raw = Path(sys.argv[1])
    z = verify(raw)

    def xml(i):
        return E.parse(raw / ("PMC" + str(i)))

    def table(n, k):
        return [
            [norm(q) for q in row.findall("td")]
            for row in xml(n).findall(".//table-wrap")[k - 1].findall(".//tr")
            if row.findall("td")
        ]

    assert ["Myxoid chondrosarcoma", "1"] in table(2941877, 1)
    assert "both in patients with Ewing" in norm(xml(2941877).find(".//body"))
    assert z["items"]["PMC2941877F1"]["url"].endswith("f0002.jpg")
    im = np.array(Image.open(raw / "PMC2941877F1")).astype(int)
    assert im.shape[:2] == (505, 600), im.shape

    def color(x, y):
        return np.ptp(im[y, x]) > 33

    xs = [round(93 + 22 * i) for i in range(22)]
    assert sum(any(color(x, y) for y in range(232, 363)) for x in xs) == 10
    assert sum(any(color(x, y) for y in range(31, 227)) for x in xs) == 11
    assert not any(color(xs[11], y) for y in range(31, 363))
    edge = 1 + max(y for y in range(230, 271) if color(379, y))
    assert 6 <= (edge - 229) / 41 * 20 <= 8
    assert "extraskeletal osteo- or chondrosarcoma" in norm(
        xml(4647667).find(".//body")
    )
    assert not xml(4647667).findall(".//table-wrap")
    x = [r for r in table(4241354, 1) if r[0].isnumeric()]
    y = [r for r in table(4735941, 3) if len(r) > 5]
    assert len(x) == 17 and len(y) == 18
    assert {int(r[0]) for r in x} == set(range(1, 19)) - {9, 18} | {19}
    assert (
        x[2][4] == y[5][1]
        and x[2][1:3] == y[5][2:4]
        and x[2][-1] == y[5][6].strip("%") == "53"
    )
    assert sum(a[3] == "F" for a in y) == 4
    body = norm(xml(4735941).find(".//body"))
    for term in ("5/30", "remaining six", "0.7", "NCT00365872"):
        assert term in body
    for name, n in [("registered", 65), ("expansion", 17)]:
        reg = json.loads((raw / name).read_text())
        assert reg["protocolSection"]["designModule"]["enrollmentInfo"] == {
            "count": n,
            "type": "ACTUAL",
        }
        assert "myxoid" not in str(reg["resultsSection"]).lower()
        if n == 65:
            assert (
                reg["resultsSection"]["participantFlowModule"]["periods"][0][
                    "milestones"
                ][0]["achievements"][5]["numSubjects"]
                == "29"
            )
    measures = reg["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    assert [
        t["classes"][0]["categories"][0]["measurements"][0]["value"]
        for t in measures[:4]
    ] == ["9", "0", "5", "12"]
print("Screen follow-up checks passed")
