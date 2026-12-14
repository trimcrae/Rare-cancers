"""Offline checks or optional local cache verification. No network access."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

here = Path(__file__).resolve().parent
records = json.loads((here / "sources.json").read_text())
rows = list(csv.DictReader((here / "citations.csv").read_text().splitlines()))
target = "10.1371/journal.pone.0254866"
assert len(rows) == len({x["doi"] for x in rows}) == 12
assert Counter(r["access"] for r in rows) == {"body": 7, "abstract": 4, "preview": 1}
assert [sum(int(r[i]) for r in rows) for i in ["OC", "SS", "EP", "PM"]] == [10, 9, 9, 6]
for rec in records.values():
    assert rec["url"].startswith("https://") and rec["checked"].startswith("2026-12-14")
    if "error" not in rec:
        assert rec["status"] == 200 and re.fullmatch("[a-f0-9]{64}", rec["sha256"])
for r in rows:
    assert (
        records[r["key"]]["url"].endswith("/" + r["doi"])
        and records[r["source"]]["bytes"]
    )
    assert int(r["OC"]) or int(r["SS"])
assert records["origS1"]["sha256"] == records["figs1"]["sha256"]
print(
    "12 distinct citing DOI records. Seven bodies, four abstracts and one preview. S1 digests match."
)

strata = list(csv.DictReader((here / "strata.csv").read_text().splitlines()))
pairs = [(int(r["ptx"]), int(r["total"])) for r in strata]
assert pairs == [(1, 1), (4, 5), (0, 14), (4, 7), (1, 13)]
assert [sum(x) for x in zip(*pairs[:3])] == [sum(x) for x in zip(*pairs[3:])] == [5, 20]
assert [sum(x) for x in zip(*pairs[:2])] == [5, 6]
print("S1 with cavity, all ages 5/6. Listed ages 18+ with cavity 4/5.")


def verify(root):
    import fitz

    with fitz.open(stream=(root / "japdf").read_bytes(), filetype="pdf") as f:
        assert (
            "5mm以上" in "".join(f[3].get_text().split()) and "Aiba" in f[4].get_text()
        )
    from lxml import html

    def j(key):
        return json.loads((root / key).read_bytes())

    def visible(key):
        return " ".join(html.parse(str(root / key)).getroot().text_content().split())

    for key, rec in records.items():
        if "error" not in rec:
            assert (
                hashlib.sha256((root / key).read_bytes()).hexdigest() == rec["sha256"]
            ), key
    oc = {re.search("doi:([^ ]+)", o["citing"])[1].lower() for o in j("oc")}
    ss = {o["citingPaper"]["externalIds"]["DOI"].lower() for o in j("ss")["data"]}
    ep = {o["id"] for o in j("ep")["citationList"]["citation"]}
    pm = set(j("pm")["linksets"][0]["linksetdbs"][0]["links"])
    ids = {
        p.findtext('.//ArticleId[@IdType="doi"]'): p.findtext(".//PMID")
        for p in ET.parse(root / "pubs").findall("PubmedArticle")
    }
    ids[j("ep2")["resultList"]["result"][0]["doi"]] = "PPR1042451"
    assert {r["doi"] for r in rows} == oc | ss and {
        r["identifier"] for r in rows if r["identifier"]
    } == pm | ep | set(ids.values())
    for r in rows:
        d = r["doi"]
        assert r["identifier"] == ids.get(d, "")
        for key, flag in [
            ("OC", d in oc),
            ("SS", d in ss),
            ("EP", r["identifier"] in ep),
            ("PM", r["identifier"] in pm),
        ]:
            assert int(r[key]) == flag
        m = j(r["key"])["message"]
        assert m["DOI"].lower() == d and any(
            t.get("DOI") == target for t in m["reference"]
        )
    assert len(j("cr2")["message"]["reference"]) == 1
    assert "Pneumothorax: 5 case reports" in visible("react")
    assert "83% of adults with soft tissue sarcoma.15,16,35" in visible("pc0")
    assert "patients with tumor cavitation reported a pneumothorax" in visible("pc0")
    assert "maximum dosage of pazopanib (800 mg/day)" in visible("pc1")
    for key in [
        "pc0",
        "pc1",
        "PMC13386895",
        "PMC10291139",
        "PMC13091659",
        "PMC12076265",
    ]:
        t = visible(key)
        assert "Aiba" in t and not re.search(r"chondrosarcoma|nr4a3", t, re.IGNORECASE)
    assert j("cr")["message"]["is-referenced-by-count"] == 12
    assert j("alex")["cited_by_count"] == 13 and j("ppOA")["id"] == j("alex")["id"]
    assert (
        not j("ppOC")
        and j("ppCR")["message"]["is-referenced-by-count"] == j("ppEP")["hitCount"] == 0
    )
    assert (
        "Document is current" in visible("crossmark")
        and j("xref")["message"]["total-results"] == 0
    )
    assert not ET.parse(root / "ab").findall(".//CommentsCorrections")
    assert j("dc")["meta"]["total"] == j("ppDC")["meta"]["total"] == 0
    assert [v["version"] for v in j("links")] == [1] and len(j("fig")) == 6
    assert (root / "figs1").read_bytes() == (root / "origS1").read_bytes()
    with ZipFile(root / "figs1") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
        data = [
            ["".join(c.itertext()) for c in r.findall("{*}tc")]
            for r in doc.findall(".//{*}tr")
        ]
        assert len(data) == 21
        assert data[8][2] == "exCS" and data[8][6:9] == ["23 (18/5)", "SD", "+, 8m"]
        assert (
            data[4][1] == "15"
            and data[4][8] == "+, 2w"
            and data[4][10].startswith("2w")
        )
        assert "preexist" in data[2][8] and not data[5][10]
        cases = data[1:]

        def tally(f):
            group = [r for r in cases if f(r)]
            return sum(bool(r[10].strip()) for r in group), len(group)

        assert [
            tally(lambda r: r[8].startswith("+") and int(r[1]) < 18),
            tally(lambda r: r[8].startswith("+") and int(r[1]) >= 18),
            tally(lambda r: r[8] == "No"),
            tally(lambda r: int(r[5]) == 800),
            tally(lambda r: int(r[5]) < 800),
        ] == pairs
    print(
        "Cache digests, citing sets, references, selected text and deposit verified. Interpretation requires review."
    )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
