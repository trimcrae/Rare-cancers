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


def main():
    checks = read("checks.csv")
    assert [a["id"] for a in checks] == [f"meeting-{i:02d}" for i in range(1, 24)]
    assert all(
        a["status"]
        in {"compatible", "conditional", "conflict_as_printed", "unresolved"}
        for a in checks
    )
    coverage = read("coverage.csv")
    assert {a["record"].lower() for a in coverage} == {a["report"] for a in checks}
    assert {a["area"] for a in coverage if a["record"] == "PMID:26284114"} == {
        "text",
        "results",
        "figures",
        "tables",
        "supplements",
        "linked sources",
    }
    assert all(
        a["outcome"] in {"Checked", "Not applicable", "Unresolved"} for a in coverage
    )
    links = read("passages.csv")
    assert [int(a["slot"]) for a in links] == list(range(96))
    assert links[86]["record"] == links[49]["record"] == "PMID:31090579"
    assert links[91]["record"] == links[10]["record"]
    history = read("history.csv")
    assert (
        len({a["pmid"] for a in history}) == 97
        and sum(a["route"] == "keywords" for a in history) == 26
    )
    assert 181 + 207 == 388 and round(17 / 18 * 100, 1) == 94.4
    assert sum([4, 3, 3]) == 10 and round(15 / 43 * 100) == 35
    assert round(4 / 22 * 100) == 18
    primary = [6, 2, 2]
    additive = [2 + 6, 2, 0]
    assert sum(primary) == sum(additive) == 10
    assert 100 * (additive[0] - primary[0]) / 10 == 20
    assert [primary[0] - 2, *primary[1:]] == [4, 2, 2]
    assert sum([2, 3, 2]) == 7
    assert round(700 / 48, 1) == 14.6 and round(1400 / 48, 1) == 29.2
    if len(sys.argv) == 2:
        source(Path(sys.argv[1]), history, links)
    print(
        "23 tests, four reports, 97 historical leads, 96 forward slots. AI checks only."
    )


def source(raw, history, links):
    import subprocess

    from lxml import html

    book = verify(raw)

    def js(f):
        return json.loads((raw / f).read_bytes())

    def xt(f):
        return E.parse(raw / f)

    def text(f):
        return norm(xt(f).getroot())

    def pdf(f):
        return (
            subprocess.check_output(["pdftotext", "-layout", str(raw / f), "-"])
            .decode()
            .split("\f")
        )

    article = xt("PMC4531125")
    paras = [norm(p) for p in article.find(".//body").iter("p")]
    assert len(paras) == 28 and [
        i for i, p in enumerate(paras, 1) if "myxoid" in p.lower()
    ] == [12]
    assert "considered to be resistant" in paras[11] and "147 analysed" in paras[10]
    assert "osteosarcoma" in paras[10] and "pulmonary implants" in paras[17]
    assert not any(
        article.findall(".//" + k)
        for k in ["fig", "table-wrap", "supplementary-material"]
    )
    assert len(xt("pack").findall(".//{*}Key")) == 4
    assert (raw / "pdf").read_bytes() == (raw / "journal").read_bytes()
    pages = pdf("pdf")
    assert len(pages) == 8 and "extraskeletal myxoid chondrosarcoma" in pages[3]
    assert "147 analysed" in pages[2]
    pm = {r["pmid"]: r for r in pmdata(raw / "pm")}
    refs = article.findall(".//ref")
    assert len(refs) == 19
    for ref in refs:
        key = ref.findtext(".//pub-id[@pub-id-type='pmid']")
        assert (
            key in pm
            and (ref.findtext(".//pub-id[@pub-id-type='doi']") or "").lower()
            == pm[key]["doi"]
        ), key
    for f in ["PMC4531125", "s3879193"]:
        assert any("FerrariStefano4" in norm(x) for x in xt(f).findall(".//contrib"))
        assert any(
            "4Chemotherapy Department, Istituto Ortopedico Rizzoli" in norm(x)
            for x in xt(f).findall(".//aff")
        )
    assert "NCT01524926" in text("s19")
    for f, tid in [("ctcriz", "01524926"), ("asps", "01391962"), ("pazo", "02066285")]:
        a = js(f)["studies"][0]["protocolSection"]
        assert a["identificationModule"]["nctId"] == "NCT" + tid
        assert a["statusModule"]["studyFirstPostDateStruct"]["date"] < "2015-04-29"
        assert (
            "Extraskeletal Myxoid Chondrosarcoma" in a["conditionsModule"]["conditions"]
        ) == (f == "pazo")
    assert a["designModule"]["enrollmentInfo"]["count"] == 96
    assert js("query")["esearchresult"]["idlist"] == [r["pmid"] for r in history]
    assert js("query2")["esearchresult"]["idlist"] == ["24345066"]
    assert set(js("query")["esearchresult"]["idlist"]) == (
        {a["pmid"] for a in pmdata(raw / "qall")} - {"36568164"}
    ) | {p.findtext("PMID") for p in xt("missing").findall(".//BookDocument")}
    assert not any(
        js(k)["message"]["total-results"]
        for k in ["notice", "notice2", "update72", "update6"]
    )
    assert (
        not js("ss")["citations"] and not js("oc") and js("oa")["cited_by_count"] == 0
    )
    assert "linksetdbs" not in js("pubcite")["linksets"][0]
    abstract = {
        a.findtext(".//PMID"): norm(a.find(".//Abstract"))
        for a in xt("pm").findall("PubmedArticle")
    }
    assert "32 evaluable courses" in abstract["18951519"]
    assert "four (18%" in abstract["31331701"]
    assert "partial response (PR) = 4" in text("s3879193")
    assert "dimensional response" in text("s3534218")
    d = abstract["24703573"]
    for phrase in [
        "From July 2011, 10",
        "Six patients had",
        "two were stable, two progressed",
        "6/6",
        "8.5 months",
        "has not been reached",
        "EWSR1-NR4A3",
        "TAF15-NR4A3",
    ]:
        assert phrase in d
    assert "the two progressive patients" in text("PMC6073125")
    refs = xt("PMC5130597").findall(".//ref")
    assert norm(refs[13])[2:] == norm(refs[14])[2:] and "24703573" in norm(refs[13])
    assert (
        sum(
            r.get("DOI", "").lower() == pm["24703573"]["doi"]
            for r in js("study72")["message"]["reference"]
        )
        == 1
    )
    for phrase in ["8 more patients, with 6 having PR", "EWSR1-NRF4A3", "TAF1-NRFA3"]:
        assert phrase in text("PMC5130597") and phrase in norm(
            html.parse(raw / "pm72").getroot()
        )
    for symbol in ["TAF1", "TAF15", "NR4A3", "EWSR1"]:
        assert xt(symbol).findtext(".//str[@name='symbol']") == symbol
    assert "EWSR1::NR4A3" in text("PMC10565213")
    for phrase in [
        "14 patients had disease stability",
        "PALETTE phase II trial",
        "phase III trial (PALETTE",
    ]:
        assert phrase in text("PMC12404982") and phrase in norm(
            html.parse(raw / "pub6").getroot()
        )
    assert "After 24 weeks of treatment, 14" in pdf("pdf6")[4]
    assert js("ctPALETTE")["protocolSection"]["designModule"]["phases"] == ["PHASE3"]
    assert "phase 3 study" in text("recs72")
    geo = html.parse(raw / "george")
    assert "seven patients (14%)" in norm(geo.getroot())
    rows = [norm(z).split() for z in geo.xpath("//table")[1].xpath(".//tbody/tr")]
    assert [int(row[-2]) for row in rows] == [2, 3, 2, 6]
    for f in ["PMC6882314", "PMC9073578"]:
        assert "patients (14%) maintaining" in text(f)
    cites = js("s2update")["citations"]
    assert len(cites) == 92 and len(js("opencites")) == 82
    one = {(a.get("externalIds") or {}).get("DOI", "").lower() for a in cites}
    two = {
        key[4:]
        for a in js("opencites")
        for key in a["citing"].lower().split()
        if key.startswith("doi:")
    }
    assert sorted(two - one) == [
        a["record"][4:]
        if a["record"].startswith("DOI:")
        else js(a["file"])["message"]["DOI"].lower()
        for a in links[92:]
    ]
    assert next(pmdata(raw / "bridge"))["pmid"] == "31090579"
    for link in links:
        assert book["items"][link["file"]]["sha256"]


if __name__ == "__main__":
    main()
