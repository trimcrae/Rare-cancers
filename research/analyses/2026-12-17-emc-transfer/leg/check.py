import csv
import hashlib
import json
import re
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


from collections import Counter
from decimal import Decimal as D
from subprocess import check_output

checks = read("checks.csv")
links = read("passages.csv")
cov = read("coverage.csv")
book = json.loads((here / "sources.json").read_text())
for rows in [checks, links, cov]:
    assert all(all(r.values()) and None not in r for r in rows)
assert len(checks) == 17 and len(links) == 63 and len(cov) == 23
assert [q["id"] for q in checks] == [f"leg-{i:02}" for i in range(1, 18)]
assert [q["id"] for q in links] == [f"leg-link-{i:02}" for i in range(1, 64)]
assert Counter(q["report"] for q in checks) == {
    "10.1120/jacmp.v2i1.2624": 12,
    "10.12688/f1000research.15953.1": 4,
    "10.1016/j.ijrobp.2020.03.041": 1,
}
assert Counter(q["record"] for q in cov) == {
    "PMID:11674833": 15,
    "PMID:30519452": 6,
    "PMID:32289473": 2,
}
assert [z["id"] for z in checks if z["root"] == "leg-symbol"] == ["leg-14", "leg-17"]
assert all(book["items"][r["source"]]["sha256"] for r in links)
assert all(book["items"][f"fig{i}"]["url"].endswith(f"g00{i}.jpg") for i in range(1, 6))
assert [D(x) / 100 for x in [6600, 7000, 5000]] == [66, 70, 50]
base = D("59.4")
assert [base * v / 100 for v in [100, 112, 118, 120, 108]] == list(
    map(D, ["59.4", "66.528", "70.092", "71.28", "64.152"])
)
assert round(D("66.6") * 100 / base, 2) == D("112.12")
assert round(D(17) * 100 / base, 1) == D("28.6")
assert 33 + 25 == 58 and 24 + 18 == 42
assert 51 + 22 == 73 and [round(x * 100 / 73) for x in [27, 19, 36]] == [37, 26, 49]
# Inclusion-exclusion only assuming a shared population and complete event union
assert 27 + 19 - 36 == 10


def replay(raw):
    verify(raw)

    def xml(k):
        return E.parse(raw / k)

    def js(k):
        return json.loads((raw / k).read_text())

    def pdf(k):
        return (
            check_output(["pdftotext", "-layout", str(raw / k), "-"])
            .decode()
            .split("\f")
        )

    def body(k):
        return norm(xml(k).find(".//body"))

    def require(t, *terms):
        for e in terms:
            assert e in t, e

    pms = {
        a.findtext("./MedlineCitation/PMID"): a
        for k in ["pm", "pmgroup", "pmmore", "pmgene", "pmfour", "pmciting", "pmextra"]
        for a in xml(k).findall("PubmedArticle")
    }
    for m in pms:
        assert book["identifiers"][m]["pubmed"].endswith("/" + m + "/")
    t = xml("PMC5726022")
    assert (
        len(t.findall(".//fig")) == 5
        and not t.findall(".//table-wrap")
        and not t.findall(".//supplementary-material")
    )
    assert len(t.findall(".//ref")) == 18 and len(xml("s3").findall(".//{*}Key")) == 9
    assert [q["cited"] for q in links[:18] if q["cited"].startswith("PMID:")] == [
        "PMID:" + norm(i) for i in t.findall('.//ref//pub-id[@pub-id-type="pmid"]')
    ]
    assert all(
        pms[q["cited"][5:]].find(".//Abstract") is not None
        for q in links[:18]
        if q["cited"].startswith("PMID:")
    )
    j = body("PMC5726022")
    assert not re.search(
        "mesenchymal|myxoid|NR4A3", j + norm(pms["11674833"]), re.IGNORECASE
    )
    require(
        j,
        "50 cm",
        "66.6 Gy",
        "59.4 Gy",
        "45 Gy",
        "108%",
        "120%",
        "118%",
        "112%",
        "22%",
        "less than 5%",
        "17 Gy",
        "14.5 cm",
        "not actually treated",
    )
    from io import BytesIO

    import fitz
    from PIL import Image

    # PDF p7. Pixel windows set by visual curve identification in the stored raster.
    with fitz.open(raw / "pdf", filetype="pdf") as f:
        im = Image.open(
            BytesIO(f.extract_image(f[4].get_images()[0][0])["image"])
        ).convert("L")
        assert im.size == (850, 705)
        dots = [
            (x, y)
            for y in range(356, 362)
            for x in range(220, 280)
            if im.getpixel((x, y)) < 170
        ]
        # Include ±2 pixels in each axis origin and end. Descriptive bounds only.
        doses = [
            59.4 * 1.4 * (x - a) / (b - a)
            for x, y in dots
            for a in (99, 103)
            for b in (819, 823)
        ]
        assert min(doses) < 17 < max(doses)
        x = round(101 + (821 - 101) * 112 / 140)
        assert x == 677

        def target(lo, hi, cut):
            ys = [y for y in range(lo, hi) if im.getpixel((x, y)) < cut]
            return [(610 - y) * 100 / (610 - 107) for y in ys]

        conventional = target(480, 506, 196)
        intensity = target(555, 605, 100)
        assert 21 < min(conventional) <= max(conventional) < 23
        assert min(intensity) < 5 < max(intensity)
        print(
            "Figure 5 raster sensitivity, Gy at half bone volume",
            round(min(doses), 1),
            round(max(doses), 1),
            "and target percentages at 112%",
            [(round(min(v), 1), round(max(v), 1)) for v in (conventional, intensity)],
        )
    pages = pdf("pdf")
    require(pages[0], "Karen Schupak", "Chicago")
    require(pages[4], "not actually treated")
    require(norm(t.find(".//contrib-group")), "Schupakm")
    assert pms["11674833"].findall(".//LastName")[2].text == "Schupak"
    a, b = [js(k)["message"] for k in ["cr", "ieee"]]
    assert a["title"][0].lower() == b["title"][0].lower() and [
        len(k["author"]) for k in (a, b)
    ] == [6, 5]
    for k in ["updates", "ieeeupdate", "frenchupdate", "chowupdates", "trabupdates"]:
        assert js(k)["message"]["total-results"] == 0
    require(norm(pms["7493839"].find(".//Abstract")), "mesenchymal chondrosarcoma")
    for k, string in [
        ("hgnc", "NR4A3"),
        ("hgnc1", "TCF12"),
        ("hgnc2", "TFG"),
        ("hgnc3", "TAF15"),
    ]:
        assert xml(k).findtext('.//str[@name="symbol"]') == string
    assert {"CHN", "NOR1"} <= {
        norm(z) for z in xml("hgnc").findall('.//arr[@name="alias_symbol"]/str')
    }
    assert xml("hgnc").findtext('.//str[@name="entrez_id"]') == "8013"
    assert "TAF2N" in {
        norm(z) for z in xml("hgnc3").findall('.//arr[@name="prev_symbol"]/str')
    }
    assert pdf("chowpdf")[2].count("NRA3") == 2 == body("PMC6248264").count("NRA3")
    p = next(x for x in pdf("french") if "NRA3" in x)
    require(p, "NRA324", "TCF12.24-26", "33,34")
    assert p.count("NRA3") == 2
    assert "TCF12" not in body("PMC6011095")
    assert not xml("PMC6248264").findall(".//supplementary-material")
    assert len(xml("chowlist").findall(".//{*}Key")) == 5
    for m, term in [
        ("8570200", "CHN"),
        ("10537274", "TAF2N"),
        ("15188455", "TFG"),
        ("11156374", "TCF12"),
    ]:
        require(norm(pms[m].find(".//ArticleTitle")), term)
    require(
        norm(pms["11156374"].find('.//CommentsCorrections[@RefType="ErratumIn"]')),
        "Meis-Kindblom",
    )
    assert any(
        "TCF12" in r.get("article-title", "") for r in js("his")["message"]["reference"]
    )
    require(body("PMC2779719"), "73 of whom", "n = 27", "n = 19", "n = 36")
    require(body("PMC6815626"), "combined 78% vs. conventional 48%")
    require(body("PMC12812003"), "IMRT also demonstrated survival benefits")
    require(norm(xml("PMC12812003").findall(".//ref")[38]), "11674833")
    require(
        body("PMC12504171"),
        "Pulmonary M1",
        "50–90%",
        "over 12 months",
        "beyond 41 months",
    )
    assert len(xml("PMC12504171").findall('.//body//xref[@rid="CR29"]')) == 3
    require(body("PMC7308468"), "showing synergy")
    require(body("PMC12659415"), "single experience of RT")
    a = js("cite2")["results"][0]["abstract_inverted_index"]
    s = " ".join(v for i, v in sorted((i, v) for v, li in a.items() for i in li))
    for v in [s, (raw / "openair").read_text()]:
        require(
            v,
            "distant metastases",
            "41 months",
            "28 after",
            "temporary",
            "four consecutive",
            "could be obtained",
        )
    assert (
        len(js("cite")["results"]) == 23
        and len(js("oc")) == 13
        and len(js("s2alt")["citations"]) == 12
    )
    assert len(js("trabcite")["results"]) == 4
    print(
        "Source hashes, PDF and XML text, references, index counts and nomenclature checked. Inspect figures visually."
    )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]))
    print(
        f"{len(checks)} checks, {len(cov)} coverage rows, {len(links)} passage or reference rows. Units and denominators replayed."
    )
