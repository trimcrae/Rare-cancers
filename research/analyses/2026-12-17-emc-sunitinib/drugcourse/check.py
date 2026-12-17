"""Replay arithmetic and optionally validate the precise archived public versions."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import median
from subprocess import check_output
from xml.etree import ElementTree as ET

BASE = Path(__file__).resolve().parent
PMIDS = ["25791363", "24944710", "30985717", "36097623"]
RECORDS = ["pmid:" + k for k in PMIDS]
ARCHIVE = ["PMC4978949", "PMC3961448", "PMC6485760", "PMC9463557"]
REFS = [43, 11, 18, 10]
N = [6, 12, 6, 2, 3, 3, 3, 8, 6]
GRID = [
    [2, 7, 4, 2, 0, 2, 1, 3, 1],
    [4, 5, 2, 0, 3, 1, 2, 5, 5],
    [0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 1, 0, 2, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0],
    [6, 12, 6, 2, 3, 2, 2, 5, 6],
    [0, 4, 1, 0, 2, 0, 2, 4, 3],
    [6, 8, 5, 2, 1, 3, 1, 4, 3],
    [6, 10, 6, 2, 1, 1, 2, 5, 2],
    [5, 10, 6, 2, 2, 2, 2, 8, 4],
    [4, 8, 2, 1, 1, 1, 1, 3, 3],
]
SUMS = [22, 27, 1, 3, 1, 44, 16, 33, 35, 41, 24]
RECEIPTS = json.loads((BASE / "sources.json").read_text())


def rows(name):
    with (BASE / (name + ".csv")).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def norm(node):
    return " ".join("".join(node.itertext()).split())


def core():
    checks = rows("checks")
    cover = rows("coverage")
    refs = rows("references")
    passages = rows("passages")
    assert list(checks[0]) == [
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
    assert list(cover[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert [x["id"] for x in checks] == [f"drugcourse-{n:02d}" for n in range(1, 55)]
    assert all(all(r.values()) for r in checks + cover + passages)
    assert len(cover) == 46 and len(passages) == 20
    assert {x["status"] for x in checks} == {
        "compatible",
        "unresolved",
        "conditional",
        "conflict_as_printed",
    }
    assert {x["stream"] for x in checks} == {
        "primary",
        "mixed_context",
        "secondary",
        "downstream",
    }
    assert {x["report"] for x in checks} == set(RECORDS)
    assert {x["outcome"] for x in cover} == {"Checked", "Unresolved", "Not applicable"}
    assert [
        r["record"]
        for r in cover
        if r["outcome"] == "Not applicable" and r["area"] == "tables"
    ] == [k.upper() for k in RECORDS[1:]]
    for p, n in zip(RECORDS, REFS, strict=True):
        assert {x["area"] for x in cover if x["record"] == p.upper()} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
        assert [int(r["ref"]) for r in refs if r["report"] == p] == list(
            range(1, n + 1)
        )
        assert RECEIPTS["identifiers"][p].endswith("/" + p[5:] + "/")
    assert sum(N) == 49 and list(map(sum, GRID)) == SUMS
    for i, j in [(0, 2), (2, 6), (6, 8)]:
        assert [sum(c) for c in zip(*GRID[i:j], strict=True)] == N
    assert [(100 * x + 49 // 2) // 49 for x in SUMS] == [
        45,
        55,
        2,
        6,
        2,
        90,
        33,
        67,
        71,
        84,
        49,
    ]
    assert round(31 / 49 * 100) == 63 and round(30 / 49 * 100) == 61
    assert (
        (3 + 19) * 100 / 55 == 40
        and round(6 * 100 / 36, 1) == 16.7
        and round(14 * 100 / 36) == 39
    )
    assert [round(x / 15 * 100) for x in (11, 4, 6)] == [73, 27, 40]
    assert [round(x / 29 * 100) for x in [5]] == [17] and round(100 / 17, 1) == 5.9
    assert [
        [i for i in range(59) if round(i * 100 / 58, 1) == p] for p in (5.2, 17.2, 22.4)
    ] == [[3], [10], [13]]
    assert (
        round(14 * 100 / 603, 2) == 2.32
        and 59 - 48 == 11
        and round(48 / 59 * 100) == 81
    )
    assert 15 + 1 + 1 == 17 and 11 - 3 == 8 and 9 - 1 == 8
    assert 11 + 1 + 3 == 15 and round(15 * 100 / 18) == 83 and 3 + 3 == 6
    # With time in months, a nonincreasing survival function above one half
    # at five years cannot have a full-cohort median of twenty months.
    dmfs5, dmfs10 = 64, 35
    assert 20 < 5 * 12 < 10 * 12 and dmfs5 > 50 > dmfs10
    print(
        "Ledger and arithmetic OK",
        len(checks),
        "checks",
        len(cover),
        "coverage rows",
        len(refs),
        "references",
        len(passages),
        "passages or open leads",
        Counter(x["report"] for x in checks),
    )


def files(root):
    def xml(k):
        return ET.parse(root / k)

    def j(k):
        return json.loads((root / k).read_text())

    def pdf(k):
        return " ".join(
            check_output(["pdftotext", "-raw", str(root / k), "-"]).decode().split()
        )

    def find(key):
        return root / key

    checked = 0
    for k, r in RECEIPTS["items"].items():
        assert r["url"].startswith(("https://", "http://"))
        if "sha256" in r:
            assert hashlib.sha256(find(k).read_bytes()).hexdigest() == r["sha256"], k
            checked += 1
        else:
            assert "error" in r, k
    papers = [xml(k) for k in ARCHIVE]
    pm = {
        a.findtext("MedlineCitation/PMID"): a
        for k in ("articles", "refs0", "refs40", "allp", "follow", "su")
        for a in xml(k).iter("PubmedArticle")
    }

    def ab(n):
        return norm(pm[str(n)].find(".//Abstract"))

    for i, h in enumerate(papers):
        p = PMIDS[i]
        assert h.findtext('.//article-id[@pub-id-type="pmid"]') == p
        assert h.find(".//supplementary-material") is None
        assert len(h.findall(".//fig")) == [1, 2, 4, 4][i]
        assert len(h.findall(".//table-wrap")) == [4, 0, 0, 0][i]
        assert pm[p].find(".//CommentsCorrections") is None
        assert j("up" + str(i))["message"]["total-results"] == 0
        assert len(j("oc" + str(i))) == [5, 8, 2, 0][i]
        keys = [x.text for x in xml("list" + str(i)).iter() if x.tag.endswith("}Key")]
        assert len(keys) == [3, 6, 8, 8][i] and not any(
            "supp" in k.lower() for k in keys
        )
        rr = [r for r in rows("references") if r["report"] == RECORDS[i]]
        for z, r in zip(h.iter("ref"), rr, strict=True):
            assert z.get("id") == r["xml_id"]
            ids = {v.get("pub-id-type"): norm(v).lower() for v in z.iter("pub-id")}
            assert (
                ids.get("pmid", "") == r["linked_pmid"]
                and ids.get("doi", "") == r["linked_doi"]
            )
            if r["linked_pmid"]:
                assert r["linked_pmid"] in pm
    tr, knee, child, skull = papers
    table = [[norm(x) for x in row] for row in tr.find(".//table-wrap").iter("tr")]
    assert [int(re.search(r"= (\d+)", v)[1]) for v in table[2]] == N + [49]
    for a, limits in zip(table[3][1:], table[4][1:], strict=True):
        lo, hi = map(int, limits.split("–"))
        assert lo <= float(a) <= hi
    assert table[4][-1] == "31–72"
    grid = [r[1:] for r in table[5:] if len(r) == 11]
    for vals, expected, total in zip(grid, GRID, SUMS, strict=True):
        for raw, m, n in zip(vals, expected + [total], N + [49], strict=True):
            assert int(raw.split()[0]) == m
            if m:
                assert int(raw.split("(")[1][:-1]) == (100 * m + n // 2) // n
    assert "extraskeletal myxoid chondrosarcoma (15 months)" in norm(
        tr.find('.//p[@id="P26"]')
    )
    assert "chemotherapy-naïve and chemotherapy-refractory" in norm(
        tr.find('.//p[@id="P32"]')
    )
    assert all(
        x in ab(9816238)
        for x in [
            "failed previous chemotherapy with platinum",
            "Fifty-five",
            "Twenty-two (40%)",
            "3 complete responders and 19 partial",
        ]
    )
    assert "58 evaluable for response" in ab(12586591)
    assert "11 (73%)" in ab(18379785) and "36 patients" in ab(18497430)
    assert "Three patients (12%) achieved minor responses" in ab(12910529)
    for n, old, new in [
        (9, "2005", "2014"),
        (35, "2007", "2009"),
        (43, "2008", "2012"),
    ]:
        r = tr.find(f'.//ref[@id="R{n}"]')
        a = pm[r.findtext('.//pub-id[@pub-id-type="pmid"]')]
        assert (
            r.findtext(".//year") == old
            and a.findtext(".//JournalIssue/PubDate/Year") == new
        )
    assert j("r9")["message"]["author"][0]["family"] == "Gurtler"
    assert j("rc35")["message"]["items"][0]["author"][0]["family"] == "Morgan"
    assert j("trial")["studies"] == j("clin")["studies"] == []
    ncts = {
        r["protocolSection"]["identificationModule"]["nctId"]: r["protocolSection"][
            "identificationModule"
        ]["orgStudyIdInfo"]["id"]
        for k in ("ctg", "ctg2")
        for r in j(k)["studies"]
    }
    assert len(ncts) == 6 and ncts["NCT00569673"] == "GOG-0186F"
    assert "keratin sulfate" in norm(knee.find("body")) and "keratan sulphate" in ab(
        3522393
    )
    assert "b5-ol-07-04-1289" not in [
        z.get("rid") for z in knee.find("body").iter("xref")
    ]
    assert "~23 HU" in pdf("pdf1") and "(A) CT" in norm(knee.findall(".//fig")[1])
    assert "diffuse pancytokeratin" in norm(xml("PMC3534218").find("body"))
    assert "Four keratin-positive EMCs" in ab(36754860)
    assert [
        norm(x)
        for x in xml("PMC10756670").findall(".//table-wrap")[0].findall(".//tr")[-1]
    ][1:] == ["M/47", "8×6×6", "N", "GTA", "N", "N", "NA"]
    assert "almost 3% of all soft tissue sarcomas" in norm(
        xml("PMC10756670").find("body")
    )
    assert "14 cases of extraskeletal myxoid chondrosarcoma from among 603" in ab(
        7270148
    )
    assert "48 (81%) of the 59" in ab(2476942)
    assert "e50.21310350" in norm(child.find('.//ref[@id="R17"]'))
    printed = pdf("pdf2")
    assert "111:e50." in printed and "21310350" not in printed
    assert pm["21310350"].findtext(".//JournalIssue/Issue") == "3"
    assert "apical leakage" in norm(pm["21310350"].find(".//ArticleTitle"))
    a, b = j("r17")["message"]["items"][:2]
    assert a["title"] == b["title"] and (
        a["page"],
        b["volume"],
        b["issue"],
        b["page"],
    ) == ("e24", "111", "1", "e50")
    assert "Possible radiotherapy" in norm(
        child.find("body")
    ) and "6 months postsurgery" in norm(child.find(".//abstract"))
    assert (
        "A, Magnetic resonance imaging and (B) computed tomography without contrast"
        in pdf("pdf3")
    )
    assert "1 year before presentation" in norm(
        skull.find("body")
    ) and "9 years before" in norm(skull.find("body"))
    assert "26 had distant metastasis" in ab(32572850)
    assert "76.5%" in ab(35144048)
    assert "All twelve patients had lung metastases" in norm(
        xml("PMC4110079").find("body")
    )
    assert "15 (83%) of the 18 cases" in ab(11679947)
    from html import unescape

    def article(k):
        content = (root / k).read_text()
        return " ".join(unescape(re.sub(r"<[^>]*>", "", content)).split())

    pl, gc = article("doc23"), article("doc24")
    assert (
        "median number of cycles was 4.0" in pl
        and "nine maintaining SD >4 months" in pl
    )
    assert (
        "14 had stable disease" in pl and "five patients maintaining SD >6 months" in pl
    )
    assert 6 + 17 + 11 + 2 == 36 and 5 + 9 == 14 and round(100 * 9 / 36) == 25
    assert (
        "unacceptable frequency of adjustments" in gc
        and "no complete or partial responses" in gc
    )
    assert "no DLTs were observed in cycle 1" in gc and "weekly feasible dose" in gc
    assert (
        "Seven (47%)" in gc
        and "definitive conclusions regarding drug interactions could not be made" in gc
    )
    print(checked, "public files and source checks OK")
    from PIL import Image

    for fn, points in [
        ("gr3.jpg", [(206, 23, 252), (205, 61, 82), (579, 32, 34), (570, 86, 82)]),
        (
            "OL-07-04-1289-g01.jpg",
            [
                (47, 58, 235),
                (83, 136, 50),
                (353, 89, 184),
                (318, 98, 29),
                (552, 125, 247),
                (568, 122, 13),
            ],
        ),
    ]:
        with Image.open(find(fn)) as im:
            g = im.convert("L")
            for x, y, want in points:
                val = median(
                    g.getpixel((x + dx, y + dy))
                    for dx in [-1, 0, 1]
                    for dy in [-1, 0, 1]
                )
                assert abs(val - want) <= 3, (fn, x, y, val)
    print(
        "Selected brightness landmarks reproduced. These values cannot determine the scan modality."
    )


if __name__ == "__main__":
    core()
    if len(sys.argv) > 1:
        files(Path(sys.argv[1]))
