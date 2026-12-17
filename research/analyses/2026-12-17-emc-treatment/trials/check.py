"""Replay counts offline. With cache, check primary tables, text, citations and receipts."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / f"{name}.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
        assert all(all(row.values()) and None not in row for row in rows)
        return rows


checks = read("checks")
coverage = read("coverage")
passages = read("passages")
sources = json.loads((HERE / "sources.json").read_text())
assert len(passages) == 16 and read("exclusions")[0]["record"] == "PMID:36984486"
assert [c["id"] for c in checks] == [f"trials-{i:02}" for i in range(1, 48)]
assert all("DOI:" + c["report"] in sources["identifiers"] for c in checks)
assert all(
    c["outcome"] in {"Checked", "Unresolved", "Not applicable"} for c in coverage
)
for record in ["PMID:22315646", "PMID:33391642"]:
    assert {c["area"] for c in coverage if c["record"] == record} == {
        "text",
        "figures",
        "tables",
        "supplements",
        "linked sources",
        "results",
    }
assert {r["id"] for r in checks if r["status"] == "conflict_as_printed"} == {
    "trials-20",
    "trials-31",
    "trials-36",
    "trials-41",
}
# Han Table 1. Courses, patients, complete, partial, stable, progressive.
historical = {
    "Saleh": [7, 7, 0, 0, 0, 7],
    "Patel": [23, 10, 0, 0, 14, 9],
    "Rubinger": [1, 1, 0, 1, 0, 0],
    "McGrory": [6, 6, 1, 1, 0, 4],
    "Drilon": [32, 21, 0, 0, 21, 11],
}
assert all(v[0] == sum(v[2:]) for v in historical.values())
assert list(map(sum, zip(*historical.values()))) == [69, 45, 1, 2, 35, 31]
assert 1 + 3 == 4 and {5 / 10, 5 * 3 / 10} == {0.5, 1.5} and 100 / 80 == 1.25
assert 3 + 2 + 6 == 9 + 2 == 11 and 10 + 13 == 23 and 3 + 8 == 11
assert [
    round(x * 100 / y) for x, y in [(40, 83), (35, 76), (7, 61), (17, 39), (9, 39)]
] == [48, 46, 11, 44, 23]
assert round(100 * 14 / 603, 2) == 2.32 and 21 + 18 == 39
five_year_os, latest_median_months = 58, 45
assert five_year_os > 50 and 12 * 5 > latest_median_months
assert 10 + 1 == 11 and 4 + 3 + 3 == 10
assert all(
    "url" in v and "checked" in v and ("sha256" in v or "error" in v)
    for v in sources["items"].values()
)
print(
    "47 checks including agreements, 5 reports, 16 linked comparisons or lead groups, 1 exclusion. Arithmetic passed."
)
if len(sys.argv) > 1:
    from lxml import etree, html

    raw = Path(sys.argv[1])

    def xml(k):
        return etree.parse(str(raw / k))

    def webpage(k):
        return html.parse(str(raw / k))

    def text(el):
        return " ".join("".join(el.itertext()).split())

    def js(k):
        return json.loads((raw / k).read_bytes())

    for k, item in sources["items"].items():
        if "sha256" in item:
            assert (
                hashlib.sha256((raw / k).read_bytes()).hexdigest() == item["sha256"]
            ), k
    review = xml("PMC12504171")
    sec = review.xpath('//sec[title="Systemic palliative therapy"]')[0]
    para = next(p for p in sec.iter("p") if "Patel" in text(p))
    assert [r.get("rid") for r in para.iter("xref")][:11] == [
        "CR89",
        "CR80",
        "CR85",
        "CR89",
        "CR80",
        "CR5",
        "CR5",
        "CR12",
        "CR5",
        "CR48",
        "CR126",
    ]
    for ref, pmid in [
        ("CR5", "33391642"),
        ("CR89", "7900708"),
        ("CR80", "22678528"),
        ("CR85", "36636521"),
        ("CR12", "36825763"),
        ("CR48", "22315646"),
    ]:
        assert pmid in text(review.xpath("//ref[@id=$ref]", ref=ref)[0])
    assert "10–20%" in text(para) and "5 g/day" in text(para)
    b = xml("PMC7769219")
    case = text(b.find(".//body")).lower()
    assert (
        "anthracyclines" in text(b.find(".//abstract")) and "190 and 144 grams" in case
    )
    assert not any(
        s in case for s in ["doxorubicin", "ifosfamide", "response", "stable disease"]
    )
    assert len(b.xpath("//fig")) == 3 and not b.xpath(
        "//table-wrap|//supplementary-material"
    )
    assert all(
        s in text(b.getroot())
        for s in ["684–746", "1097–142", "2213–945", "Lancet Oncol Actions"]
    )
    for k in ["bobj", "sab"]:
        assert len(xml(k).xpath('//*[local-name()="Key"]')) == 7
    h = webpage("han")
    assert len(h.xpath("//article//figure")) == 2
    body = text(h.xpath("//article")[0])
    assert all(
        s in body
        for s in ["5 g", "100 mg", "10 g/m2", "80 mg/m2", "up to 6 years", "6 months"]
    )
    assert not h.xpath('//article//a[contains(@href,"supp")]')

    def cells(v):
        return [text(c) for c in v.xpath("./td")]

    hanrows = [cells(r) for r in h.xpath("//article//tr[td]")]
    assert {
        r[0].split()[0]: list(map(int, r[1].split("/") + r[2:])) for r in hanrows[1:]
    } == historical
    dr = xml("PMC2779719")
    rows = [
        cells(r) for r in dr.xpath('//table-wrap[.//tr[contains(.,"Patel")]]//tr[td]')
    ]
    converted = {}
    for report, *outcomes in rows:
        counts = re.search(r"\((\d+)/(\d+)\)", report)
        who = report.split()[0]
        converted["Drilon" if who == "Current" else who] = list(
            map(int, [*counts.groups(), *outcomes])
        )
    assert converted == historical
    assert [
        cells(r)[-3:] for r in dr.xpath("//tr") if "Doxorubicin + ifosfamide" in text(r)
    ] == [["2", "1", ""]]
    assert "one partial, with eventual relapse and death" in text(
        webpage("mcg").getroot()
    )
    meta = {a.findtext(".//PMID"): a for a in xml("meta").iter("PubmedArticle")}
    for pid, phrase in {
        "7900708": "second-line",
        "22678528": "Four patients received ifosfamide",
        "36825763": "was 43%",
        "34612679": "seven of 61",
        "32856598": "complete case model",
    }.items():
        assert phrase in text(meta[pid].find(".//Abstract"))
    assert "Four patients received ifosfamide" in text(webpage("ogura").getroot())
    for pid, pages in [
        ("32963861", "2684746"),
        ("32910462", "5098-5108"),
        ("32828707", "293-299"),
    ]:
        assert pages in text(meta[pid].find(".//Pagination"))
    ab = xml("ablate")
    assert "67 lesions" in text(ab.getroot())
    assert not re.search(
        r"\bEMC\b|chordoid|NR4A3|myxoid|extra.?skeletal",
        text(ab.getroot()),
        re.IGNORECASE,
    )
    row = next(cells(r) for r in ab.xpath("//tr") if "Bourgouin" in text(r))
    assert row[2:6] == ["27", "65", "11", "23"]
    assert "< 1 cm" in row[7] and "< Grade III" in row[8]
    assert re.findall(r"(\d+)%", row[7]) == [
        "97",
        "95",
        "99",
        "98",
        "74",
        "62",
        "86",
        "79",
    ]
    for k in ["bupd2", "opub", "pupd", "hupd", "bcorr", "abupd", "ajupd", "brodcorr"]:
        assert js(k)["message"]["total-results"] == 0
    for k, n in [("boc", 4), ("hoc", 12)]:
        assert len(js(k)["results"]) == n
    assert [len(js(k)["data"]) for k in ("sem", "hsem")] == [4, 13]
    assert [len(js(k)) for k in ("oc", "hocc")] == [3, 10]
    assert [
        len(js(k)["linksets"][0]["linksetdbs"][0]["links"]) for k in ("bpc", "hpc")
    ] == [2, 6]
    ct = js("emct")["studies"]
    assert [len(js(k)["studies"]) for k in ["emct", "bct", "bct2"]] == [25, 9, 1]
    assert sum(s["hasResults"] for s in ct) == 9
    assert [
        s["protocolSection"]["identificationModule"]["nctId"]
        for s in ct
        if "extraskeletal myxoid chondrosarcoma" in str(s.get("resultsSection")).lower()
    ] == ["NCT00642941"]
    print(
        "Source hashes, abstracts, article text, tables, updates, citation indices and registries passed."
    )
