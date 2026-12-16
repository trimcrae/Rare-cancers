"""Verify citation coverage and the two attributed percentage pairs."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
source = "10.1158/1078-0432.ccr-21-2480"
match = "10.24875/rmu.23000021"


def extract(p):
    import pymupdf
    from lxml import etree, html

    b = p.read_bytes()
    if b[:4] == b"%PDF":
        with pymupdf.open(p, filetype="pdf") as d:
            t = " ".join(pg.get_text() for pg in d)
    elif b"<!DOCTYPE html" in b[:120]:
        tree = html.fromstring(b)
        t = " ".join(tree.xpath("//article//text()"))
    else:
        tree = etree.fromstring(b)
        t = " ".join(tree.xpath("//body//text()|//abstract//text()"))
    return " ".join(t.replace("\xad", "").split())


def assess(t):
    # Hypertension or neutropenia with a nearby candidate rate in either order.
    a = list(
        re.finditer(
            r"hypertens|high blood pressure|neutropen|neutrophil count decreased",
            t,
            re.IGNORECASE,
        )
    )
    b = list(re.finditer(r"\b(?:7[.,]4|16[.,]7|11[.,]1)\b", t))
    return sum(any(abs(k.start() - m.start()) <= 120 for k in b) for m in a)


def compare(raw):
    import pymupdf
    from lxml import etree

    def j(x):
        return json.loads((raw / x).read_text())

    records = j("oa-cites")["results"] + j("ocx")["results"][:1]
    assert j("oa-cites")["meta"]["count"] == 31
    assert {a["id"] for a in records[:-1]} == {a["id"] for a in j("oa2")["results"]}
    dois = [a["doi"].split(".org/")[-1].lower() for a in records] + [
        "10.21203/rs.3.rs-9595294/v1",
        "10.21203/rs.3.rs-2057200/v1",
    ]
    assert len(set(dois)) == 34
    assert dois[22] == match == j("othercr")["message"]["DOI"].lower()
    assert j("cabc")["message"]["DOI"].lower() == source
    assert all(j(x)["message"]["total-results"] == 0 for x in ["ccor", "otherup"])
    assert not any(
        "errat" in x.get("RefType", "").lower()
        for x in etree.parse(str(raw / "ca_pub")).xpath("//CommentsCorrections")
    )
    t = " ".join(etree.parse(str(raw / "ca_pub")).getroot().itertext())
    assert "hypertension (7.4%) and neutropenia (16.7%)" in t
    t = extract(raw / "PMC8776602.2.xml")
    assert "hypertension (9 patients, 11.1%) and neutropenia (4 patients, 7.4%)" in t
    oc = {re.search(r"doi:(\S+)", a["citing"])[1].lower() for a in j("oc")}
    ss = {a["citingPaper"]["externalIds"]["DOI"].lower() for a in j("s2cites")["data"]}
    pm = set(j("pubmedcites")["linksets"][0]["linksetdbs"][0]["links"])
    assert oc | ss <= set(dois)
    assert pm <= {r["ids"].get("pmid", "").split("/")[-1] for r in records}
    assert [len(z) for z in (oc, ss, pm)] == [23, 23, 22]
    with pymupdf.open(raw / "x22", filetype="pdf") as doc:
        pages = [" ".join(p.get_text().replace("\xad", "").split()) for p in doc]
        assert (
            "54 evaluable patients" in pages[2]
            and "Six-month PFS was 49.3%" in pages[2]
        )
        assert (
            "grade 3-4 adverse events were hypertension (11.1%) and neutropenia (7.4%)"
            in pages[2]
        )
        assert (
            "extraskeletal myxoid chondrosarcoma" in pages[3]
            and "tumors14." in pages[3]
        )
        assert (
            "14. O’Sullivan Coyne" in pages[5]
            and "Clin Cancer Res. 2022;28:279-88." in pages[5]
        )
    rows = []
    for i, d in enumerate(dois):
        filename = {6: "u6", 21: "y21", 30: "newpdf"}.get(i, f"x{i}")
        text = extract(raw / filename) if (raw / filename).exists() else ""
        status = "preview" if i in [9, 26, 31] else "text" if text else "unavailable"
        assert not text or len(text) > 10000
        rows.append(
            [d, filename if text else "", status, str(assess(text)) if text else ""]
        )
    return rows


def broader(raw):
    def ids(x):
        return set(json.loads((raw / x).read_text())["esearchresult"]["idlist"])

    a, b = ids("es0"), ids("es1")
    assert [len(a), len(b), len(a | b)] == [42, 3, 44]
    assert ids("new0") == {"11718850", "8776602"}
    assert ids("es2") == {"13170099", "12468834", "11865721", "8776602"}
    hits = []
    for k in sorted((a | b) - {"8776602", "13421586"}):
        p = raw / ("PMC" + k)
        if not p.exists():
            p = raw / ("h" + k)
        t = extract(p)
        assert len(t) > 5000
        if "cabozantinib" in t.lower() and assess(t):
            hits.append(k)
    assert set(hits) == {
        "12572470",
        "12693102",
        "10928813",
        "8495465",
        "7221023",
        "6801695",
        "4621921",
    }
    assert "ORR of 11.1 %" in extract(raw / "u6")
    print("42 additional PMC texts screened, seven lexical candidates")


if __name__ == "__main__":
    records = json.loads((here / "sources.json").read_text())
    with (here / "screen.csv").open() as f:
        rows = list(csv.reader(f))[1:]
    assert len(rows) == len({r[0] for r in rows}) == 34
    assert [
        sum(r[2] == s for r in rows) for s in ["text", "preview", "unavailable"]
    ] == [24, 3, 7]
    assert [r[0] for r in rows if r[3] not in ("", "0")] == [
        "10.1016/j.ejcped.2026.100484",
        match,
    ]
    assert all(r[1] in records for r in rows if r[1])
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        for k, v in records.items():
            if "sha256" in v:
                assert (
                    hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"]
                ), k
        assert rows == compare(raw)
        broader(raw)
    print("34 candidate citations, one paper repeats the Results pair")
