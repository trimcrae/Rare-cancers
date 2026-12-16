"""Linked reports and citation contexts. Numerical ties cannot establish provenance."""

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
src = json.loads((here / "sources.json").read_text())
ledger = list(csv.DictReader((here / "citations.csv").open()))
claims = list(csv.DictReader((here / "checks.csv").open()))
assert len(ledger) == len({v["work"] for v in ledger}) == 19
assert Counter(v["body"] for v in ledger) == {
    "XML": 13,
    "PDF": 1,
    "HTML": 1,
    "unavailable": 4,
}
assert Counter(v["anchor"] for v in ledger) == {"endo": 11, "husain": 8}
assert (
    len(claims) == 19 and sum(c["status"] == "conflict_as_printed" for c in claims) == 8
)
assert 7 + 22 + 7 + 1 == 37 and round(700 / 37) == 19 and round(400 / 31) == 13
assert round(2900 / 37) == 78 and 7 + 22 == 29 and 2 / 4 == 1 / 2
assert round(500 / 46) == 11 and round(600 / 46) == 13 and round(600 / 50) == 12
assert round(800 / 37) == 22 and 345 + 173 == 518 and round(100 * (1 - 0.55)) == 45
for v in ledger:
    obj = src["identifiers"][v["key"]]
    assert v["source"] == (
        obj["url"] if "urn" in obj else "https://doi.org/" + obj["doi"]
    )
    assert bool(v["locator"]) == (v["body"] != "unavailable")


def clean(x):
    return " ".join(" ".join(x.itertext()).split())


def verify(path):
    for name, m in src["items"].items():
        if "sha256" in m:
            assert (
                hashlib.sha256((path / name).read_bytes()).hexdigest() == m["sha256"]
            ), name

    def doc(n):
        return ET.parse(path / n)

    def js(n):
        return json.loads((path / n).read_bytes())

    for k, n in [("endo", 12), ("husain", 8)]:
        assert js(k + "id")["cited_by_count"] == n
        target = [v for v in ledger if v["anchor"] == k]
        works = {v["work"]: v for v in target}
        links = {x.text for x in doc(k + "link").findall(".//Link/Id")}
        assert links == {
            src["identifiers"][v["key"]]["pubmed_url"].split("/")[-2]
            for v in target
            if v["pubmed_citedin"] == "1"
        }
        hits = js(k + "cit")["results"]
        assert {r["id"].split("/")[-1] for r in hits} == set(works)
        if k == "endo":
            assert {r["id"] for r in hits} == {
                r["id"] for r in js("openalex2")["results"]
            }
        for r in hits:
            v = works[r["id"].split("/")[-1]]
            assert (r["title"], r["publication_date"]) == (
                v["title"],
                v["date_openalex"],
            )
            if v["body"] == "XML":
                refs = [clean(a) for a in doc(v["key"]).iter("ref")]
                assert any(
                    ("cam4.2991" in t.lower() or "time lapse analysis" in t.lower())
                    if k == "endo"
                    else (
                        "oyad052" in t.lower()
                        or "emerging trends in immunotherapy" in t.lower()
                    )
                    for t in refs
                ), v

    def body(key):
        return clean(doc("PMC" + key).find("body"))

    def table(key):
        return [clean(x) for x in doc("PMC" + key).iter("tr")]

    h = body("10166169")
    assert (
        "A randomized phase I/II trial" in h
        and "78% complete response rate with a median OS that has not been reached" in h
    )
    assert any(
        "nonrandomized clinical trial" in clean(x) and "32910151" in clean(x)
        for x in doc("PMC10166169").iter("ref")
    )
    assert {
        "Partial response 7 (19)",
        "Stable disease 22 (59)",
        "Progressive disease 7 (19)",
        "Not evaluable 1 (3)",
    } <= set(table("7489365"))
    p = clean(doc("PMC7489365").getroot())
    for t in [
        "nonrandomized clinical trial",
        "2 of 4 patients with dedifferentiated",
        "29 of 37 patients (78.4%)",
        "7.6-10.8",
        "18.7-not reached",
        "27.6",
    ]:
        assert t in p, t
    thesis = (
        subprocess.check_output(
            ["pdftotext", "-layout", str(path / "W7152935653"), "-"]
        )
        .decode()
        .split("\f")
    )
    example = (
        " ".join(thesis[25].split())
        .split("2.6.4 Immunotherapy combinations")[1]
        .split("(Pollack et al. 2020)")[0]
    )
    assert (
        all(
            t in example
            for t in [
                "Husain et al. 2023",
                "a randomized phase I/II trial",
                "8.1",
                "27.6",
                "1/2",
                "2/3",
                "7.6–10.8",
                "18.7–not reached",
            ]
        )
        and "78%" not in example
    )
    d = body("8756232")
    assert "Compared to doxorubicin" in d and "45% (P<0.001)" in d
    assert any("Chawla 2015 RCT USA Trabectedin 83" in r for r in table("8756232"))
    refs = {x.get("id"): clean(x) for x in doc("PMC8756232").iter("ref")}
    for k, num in [("r20", "26378637"), ("r21", "26371143"), ("r30", "32220056")]:
        assert num in refs[k]
    a = {
        x.findtext(".//PMID"): clean(x.find(".//Abstract"))
        for x in doc("verify").getroot()
        if x.find(".//Abstract") is not None
    }
    assert "aldoxorubicin vs doxorubicin" in a["26378637"]
    for t in [
        "518 patients",
        "45% reduction",
        "compared with dacarbazine",
        "0.55",
        "P < .001",
    ]:
        assert t in a["26371143"]
    assert "case reports" in body("9977011") and "13 – 16" in body("9977011")
    full = (path / "PMC10064283html").read_text()
    assert (
        "time lapse analysis" in full.lower()
        and "initial reduction in tumor size" in full
    )
    interim = table("7669707")
    assert any("50 5.9 69% 50% 11% 5/46" in x for x in interim)
    assert any("37 8.1 UNK UNK 22% 8/37" in x for x in interim)
    assert "50 patients accrued" in body("7669707")
    assert any("11.7% (10.9–12.4) 5.9m (3.0–8.1)" in x for x in table("12578506"))
    assert "5.6" in body("7674086") and "46" in body("7674086")
    ab = js("interim")["abstract"]
    assert "50 eligible pts were included" in ab and "45y (19-77)" in ab
    hist = [9, 7, 7, 6, 6, 5, 4, 3, 3]
    labels = ["SS", "CCS", "SFT", "UPS", "ES", "AS", "ECM", "ASPS", "other"]
    meta = (
        next(r for r in table("12578506") if "Broto" in r)
        .replace(" :", ":")
        .replace(": ", ":")
    )
    for t, n in zip(labels, hist, strict=True):
        assert f"{t} in {n} ({2 * n}%)" in ab
        assert ("Others" if t == "other" else t) + f":{n} ({2 * n}%)" in meta
    assert sum(hist) == 50 and "50 45 (19–77)" in meta
    assert "5.9 m (95% IC 2.7-9.1)" in ab and "median OS not reached" in ab
    assert all(t in ab for t in ["43 evaluable pts", "1 CR", "3 PR", "26 SD", "13 PD"])
    assert 1 + 3 + 26 + 13 == 43 and round(400 / 43, 1) == 9.3
    assert any("9.3" in r and "5.9" in r for r in table("10166169"))
    final = body("7674086")
    for v in [
        "1 complete response in 46",
        "5 partial responses",
        "33 stabilizations",
        "7 progressions",
        "5.6 months (3.0–8.1)",
        "mOS was 24 months",
    ]:
        assert v in final, v
    assert 1 + 5 + 33 + 7 == 46
    assert all(
        t in final
        for t in [
            "43 (19–77)",
            "UPS 2 (13) 8 (15)",
            "Epithelioid sarcoma 0 7 (14)",
            "Alveolar soft part sarcoma 3 (19) 4 (7)",
            "11.7 (10.9 to 12.4)",
        ]
    )
    assert 8 - 6 + 7 - 6 + 4 - 3 > 52 - 50
    assert "24m" in meta
    assert "33203665" in clean(doc("PMC12578506").find('.//ref[@id="oyaf337-B38"]'))
    assert "Table 3 and its citations in the main text were missing" in clean(
        doc("correction").find("body")
    )

    def cells(f):
        tab = next(t for t in doc(f).iter("table-wrap") if t.get("id").endswith("t003"))
        return ["".join(clean(x).split()) for x in tab.iter() if x.tag in ("th", "td")]

    assert len(cells("correction")) == 39 and cells("correction") == cells("c0.xml")
    assert (
        len(
            [x for x in doc("c0.xml").iter("xref") if x.get("rid", "").endswith("t003")]
        )
        == 2
    )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print("19 linked records, 15 accessible texts, 19 comparisons")
