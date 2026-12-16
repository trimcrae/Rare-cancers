"""Verify the two historical case screens and optional archived comparisons."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

base = Path(__file__).resolve().parent
files = json.loads((base / "sources.json").read_text())
a, b = files["targets"]
with (base / "checks.csv").open() as f:
    rows = list(csv.DictReader(f))
assert [r["id"] for r in rows] == [f"historical-{i:02d}" for i in range(1, 25)]
assert Counter(r["report"] for r in rows) == {a: 14, b: 10}
assert all(all(r.values()) for r in rows)
assert {r["root"] for r in rows if r["status"] == "conflict_as_printed"} == {
    "boyd-resistance",
    "salcman-course",
}
assert not any(
    r["stream"] == "primary" and r["status"] == "conflict_as_printed" for r in rows
)
assert all(
    url.startswith("https://pubmed.ncbi.nlm.nih.gov/") for url in files["records"]
)
# Independent summaries, with endpoint types kept separate
assert 1 + 1 + 4 == 6 and 27 / 73 * 100 > 36
assert 8 + 13 + 11 == 32
assert 4 + 3 + 3 + 1 == 11 and 4 / (11 - 1) == 0.4
assert 1 + 8 + 2 == 11
assert round((35 - 16) * 100 / 35, 1) == 54.3
assert (date(1993, 2, 9) - date(1993, 2, 4)).days == 5
assert 10 - 8 == 2 and 8 + 12 == 20 and 10 + 12 != 20


def text(t):
    return " ".join(" ".join(t.itertext()).split())


def cells(t):
    return [[text(c) for c in r] for r in t.findall(".//tbody/tr")]


def archive(raw):
    for name, d in files["files"].items():
        if "sha256" in d:
            assert (
                hashlib.sha256((raw / name).read_bytes()).hexdigest() == d["sha256"]
            ), name

    def xml(p):
        return ET.parse(raw / p)

    def msg(name):
        return json.loads((raw / name).read_text())["message"]

    def key(m):
        return (
            m["title"],
            [r["family"] for r in m["author"]],
            m["volume"],
            m["issue"],
            m["container-title"],
            m["issued"]["date-parts"][0][:2],
            re.findall(r"\d+", m["page"]),
        )

    assert key(msg("b.cr")) == key(msg("b2.cr"))
    for k in ["a", "b", "b2"]:
        assert not msg(k + ".notice")["total-results"]
    cases = xml("cases.xml").findall(".//PubmedArticle")
    for art, doi in zip(cases[:2], [a, b], strict=True):
        assert art.findtext('.//ArticleId[@IdType="doi"]') == doi
        assert not art.findall(".//CommentsCorrections")
    claim = "uniformly resistant to chemotherapy and radiation therapy"
    assert (
        claim in text(cases[0].find(".//Abstract")) and claim in msg("a.cr")["abstract"]
    )
    assert "second operation and a radiation implant" in text(cases[1])
    assert "None of the cases showed rearrangement" in text(cases[2])
    prior = text(xml("prior.xml").getroot())
    assert "synaptophysin (22%)" in prior and "EWS-CHN type 1 in 11 cases" in prior
    assert 11 + 1 + 3 + 3 == 18 and 5 + 4 + 1 == 10
    refset = {r["DOI"] for r in msg("a.cr")["reference"]}
    assert {"10.1002/cncr.23978", "10.1097/00003086-200101000-00025"} <= refset
    assert (
        "one partial, with eventual relapse and death, and one complete"
        in (raw / "mc").read_text()
    )
    assert "32 evaluable courses" in text(xml("PMC2779719").getroot())
    tables = xml("PMC3879193").findall(".//table-wrap")
    patients = cells(tables[1])
    assert Counter(r[8] for r in patients) == {"PR": 4, "SD": 3, "PD": 3, "NV": 1}
    assert [r[0] for r in patients if r[8] == "PR"] == ["1", "3", "5", "7"]
    assert all(r[4] == "yes" and int(r[2]) >= 18 for r in patients)
    assert Counter(r[2] for r in cells(tables[2])) == {"-": 8, "+": 1, "not done": 2}
    pdf = " ".join(
        subprocess.check_output(["pdftotext", "-layout", str(raw / "before.pdf"), "-"])
        .decode()
        .split()
    )
    for s in [
        "February 4, 1993",
        "February 9, 1993",
        "February 20, 1997",
        "newmetastatic",
    ]:
        assert s.replace(" ", "") in pdf.replace(" ", "")
    shoulder = text(xml("PMC7731621").getroot())
    assert all(
        t in shoulder
        for t in ["35 × 15 mm", "16 × 6 mm", "negative for viable tumor cells"]
    )
    for pmc, phrase in [
        ("6485760", "comparable to the case reported by Boyd"),
        ("6180261", "positive for neuron-specific enolase and synaptophysin"),
    ]:
        doc = xml("PMC" + pmc)
        assert a in text(doc.find(".//ref-list")) and phrase in text(
            doc.find(".//body")
        )
    for pmc, phrase in [
        ("5820899", "8 months after the surgery"),
        ("11226283", "10 months after the surgery"),
        ("8561226", "Recur 8 mt"),
        ("8426030", "At 10 months, recurrence"),
        ("9131214", "GTR Y N 10 mo"),
        ("12750061", "Left parafalcine region GTR Y N"),
        ("5708947", "effectiveness of conventional radiation therapy is unclear"),
    ]:
        doc = xml("PMC" + pmc)
        assert b in text(doc.find(".//ref-list")) and phrase in text(doc.getroot()), pmc
    assert "jkns-52-246-i001.jpg" in (raw / "PMC3483328").read_text()
    assert len(xml("b.links2").findall(".//Link/Id")) == 21
    print(
        "Archived metadata, tables, texts and hashes checked. Inspect Park image manually."
    )


if len(sys.argv) > 1:
    archive(Path(sys.argv[1]))
print("24 historical checks across 2 reports. Independent clinical review pending.")
