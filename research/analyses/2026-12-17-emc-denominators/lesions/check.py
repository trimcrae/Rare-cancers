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


def tab(x, i):
    return [
        [norm(c) for c in r] for r in x.findall(".//table-wrap")[i - 1].findall(".//tr")
    ]


def replay():
    assert [
        round(100 * a / b) for a, b in [(90, 97), (40, 87), (27, 75), (84, 97)]
    ] == [93, 46, 36, 87]
    assert round(100 * 28 / 31) == 90
    assert round(100 * (11 + 1 + 3) / 18) == 83
    assert round(100 * 16 / 26) == 62 and 26 - 16 - 7 == 3
    assert 71 - 5 == 66 == 11 + 19 + 36
    assert [round(100 * n / 66) for n in (30, 36)] == [45, 55]
    assert [d for d in range(1, 72) if round(100 * 36 / d) == 56] == [64]
    assert 14 + 2 + 1 == 17 and 51 + 22 == 73


def sources(raw, records):
    book = verify(raw)
    ref = {
        a.findtext(".//PMID"): a
        for k in ["refs", "more"]
        for a in E.parse(raw / k).findall("PubmedArticle")
    }
    for p in records:
        assert not ref[p].findall(".//CommentsCorrections")
    assert json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
    docs = {}
    for f in raw.glob("PMC*"):
        if f.name not in book["items"]:
            continue
        x = E.parse(f)
        pm = x.findtext('.//article-id[@pub-id-type="pmid"]')
        if pm not in records:
            continue
        docs[pm] = x
        assert (
            x.findtext('.//article-id[@pub-id-type="doi"]').lower()
            == book["identifiers"][pm]["doi"]
        )
        assert "extraskeletal myxoid chondrosarcoma" in norm(x.find(".//body")).lower()
        for g in x.findall(".//graphic") + x.findall(".//media"):
            n = g.get("{http://www.w3.org/1999/xlink}href")
            assert ("sha256" in book["items"][n]) == (
                pm not in ["20815032", "23588365", "31994243"]
            )
    assert docs.keys() == records

    def body(p):
        return norm(docs[str(p)].find(".//body"))

    assert "Whole transcriptome sequencing detected no gene fusion" in body(42216582)
    assert "LSM14A" in body(41531320) and "90%" in body(40188333)
    assert "30 of which were included" in body(31994243)
    assert "Supplementary Table 1" in body(31994243)
    assert "IRF2BP2::CDX2" in body(36448218)
    assert "diffusely positive for epithelial membrane antigen" in body(16259072)
    assert "focally positive for EMA" in norm(docs["16259072"].findall(".//fig")[2])
    assert "AE1/AE3 77%" in norm(E.parse(raw / "PMC7173451").find(".//body"))
    wrist = tab(docs["19740441"], 2)[1:]
    assert [r[-1] for r in wrist] == ["1%", "54%", "59%", "2%", "6%", "31%"]
    assert [r[2] for r in wrist if "%" in r[2]] == ["77%", "46%", "36%", "87%"]
    tables = [tab(docs["20815032"], i)[1:] for i in [1, 2]]
    assert list(map(len, tables)) == [11, 19]
    stains = [r[5] for table in tables for r in table]
    assert sum("EMA-" in s for s in stains) == 6
    assert sum("S100-" in s for s in stains) == 1
    assert sum("EMA+" in s and "S100+" in s for s in stains) == 23
    assert all("EMA+" in s and "S100+" in s for s in stains[:5])
    assert "remaining 36 (56%)" in body(20815032) and "Supplementary Table 3" in body(
        20815032
    )
    assert "Fourteen of seventeen" in body(23588365)
    assert "variable immunoreactivity" in body(23837026)
    assert "uniformly negative for keratin" in body(25253093)
    assert "conservative surgery" in body(28694835)
    assert "C4S, C6S, HA (aggrecan)" in body(19705152)
    fx = tab(E.parse(raw / "PMC3371325"), 3)[-7:-2]
    assert [sum("+" in r[j] for r in fx) for j in [1, 2, 4, 5, 6]] == [0, 2, 1, 2, 1]
    assert not any("+" in r[2] and "+" in r[5] for r in fx)
    ag = tab(E.parse(raw / "PMC4015728"), 1)[2:]
    assert [sum(r[i] == "+" for r in ag) for i in [7, 8, 9, 10]] == [26, 16, 7, 1]
    assert "wide resection with negative microscopic margins" in norm(
        E.parse(raw / "PMC12398172").find(".//body")
    )
    assert "51) had wide local excision" in norm(
        E.parse(raw / "PMC2779719").find(".//body")
    )
    assert "Mesenchymal" in json.loads((raw / "cr").read_text())["message"]["title"][0]
    assert "mesenchymal" in norm(ref["20014564"].find(".//ArticleTitle"))
    for p, words in {
        "20014564": ["myxoid chondrosarcoma"],
        "12960802": ["90 of 97", "84 of 97", "40 of 87", "27 of 75"],
        "29327709": ["Twenty-eight of the 31", "(3 of 10)"],
        "11679947": ["15 (83%)", "11 cases", "in 1", "in 3", "synaptophysin (22%)"],
        "10955458": ["synaptophysin (72%)"],
        "18580682": ["24 extraskeletal", "4 EMCS", "no major fusion"],
        "36754860": ["Four keratin-positive", "N = 2"],
        "10469211": ["All were negative with cytokeratin"],
        "14657948": ["two tumors", "14 extraskeletal"],
        "35932215": ["LSM14A::NR4A3"],
        "34124809": ["SMARCA2-NR4A3"],
        "28383167": ["HSPA8"],
        "11156374": ["TCF12"],
    }.items():
        for word in words:
            assert word in norm(ref[p].find(".//Abstract")), (p, word)


def main():
    book = json.loads((here / "sources.json").read_text())
    c = read("checks.csv")
    v = read("coverage.csv")
    assert list(c[0]) == [
        "id",
        "report",
        "stream",
        "domain",
        "locator",
        "reported",
        "test",
        "status",
        "reader_guidance",
        "root",
    ]
    assert list(v[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert len(c) == 31 and len(v) == 104
    for i, r in enumerate(c, 1):
        assert (
            all(r.values())
            and r["id"] == f"lesions-{i:02}"
            and r["root"].startswith("lesions-")
        )
        assert r["status"] in [
            "compatible",
            "conflict_as_printed",
            "conditional",
            "unresolved",
        ]
        if r["status"] == "conflict_as_printed":
            assert r["stream"] == "mixed_context"
    records = {r["record"].split(":")[1] for r in v}
    assert len(records) == 13 and {r["report"] for r in c} == {
        book["identifiers"][p]["doi"] for p in records
    }
    for p in records:
        assert {r["area"] for r in v if r["record"] == "PMID:" + p} == {
            "text",
            "figures",
            "tables",
            "results",
            "supplements",
            "linked sources",
        }
    assert all(
        all(r.values()) and r["outcome"] in ["Checked", "Unresolved", "Not applicable"]
        for r in v
    )
    replay()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]), records)
    print(
        "lesions: 13 reports, 31 checks, 104 coverage entries"
        + (", raw sources verified" if len(sys.argv) > 1 else "")
    )


if __name__ == "__main__":
    main()
