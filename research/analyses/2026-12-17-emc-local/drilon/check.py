"""Replay Drilon comparisons from transcribed aggregates and, optionally, source receipts."""

import csv
import hashlib
import json
import re
import sys
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

base = Path(__file__).resolve().parent


def read(name):
    with (base / name).open() as fp:
        return list(csv.DictReader(fp))


def norm(x):
    return " ".join("".join(x.itertext()).split()) if x is not None else ""


def find(path, ref, verbose=False):
    from lxml import etree as et
    from lxml import html

    h = path.name.endswith("h")
    doc = html.parse(str(path)) if h else et.parse(str(path))
    matched = [
        x
        for x in doc.xpath("//li[@id]" if h else "//ref")
        if re.search(r"(?i)(?:Drilon.*(?:myxoid|EMC)|cncr\.23978|18951519)", norm(x))
    ]
    assert matched, path
    ids = {x.get("id", "") for x in matched}
    assert ref == "" or ids == set(ref.split("|"))
    nums = [int(m[1]) for x in matched if (m := re.match(r"^\[?(\d+)", norm(x)))]
    hits = []
    for i, p in enumerate(
        doc.xpath(
            "//p[not(ancestor::li)]|//tr" if h else "//body//p|//tr|//floats-group//p"
        ),
        1,
    ):
        s = norm(p)
        link = p.xpath(".//a/@href") if h else p.xpath(".//xref/@rid")
        direct = any(set(v.lstrip("#").split()) & ids for v in link)
        span = any(
            int(a) < n < int(b)
            for a, b in re.findall(r"(?<!\d)(\d{1,3})\s*[-–−—]\s*(\d{1,3})(?!\d)", s)
            for n in nums
        )
        m = re.search(
            r"(?i)\b(?:41[,.]6|17[,.]8|1[,.]7|6[,.]8|3[,.]6|3[,.]3|3[,.]2|4[,.]7)\b|\b(?:63|80|17|34)\s*%|(?:lung|pulmon)\w*\W*.{0,30}(?:first|initial)|\b(?:53|68) (?:patients?|cases?)",
            s,
        )
        if m:
            x = "E" if direct else "R" if span else "S"
            hits.append(x + str(i))
            if verbose:
                j = m.start()
                print(path.name, x + str(i), s[max(0, j - 65) : j + 96])
    return "|".join(sorted(ids)), "|".join(hits)


def pct(n, d):
    return (200 * n + d) // (2 * d)


def exact(ns, events):
    from math import prod

    def weight(a):
        return prod(comb(n, x) for n, x in zip(ns, a, strict=True))

    t = sum(events)
    weights = [
        weight(v) for v in product(*(range(min(n, t) + 1) for n in ns)) if sum(v) == t
    ]
    den = comb(sum(ns), t)
    assert sum(weights) == den
    return Fraction(sum(w for w in weights if w <= weight(events)), den)


# Table 4, in original order without the subtotal lines.
drugs = [
    (0, 1, 0),
    (0, 1, 1),
    (1, 0, 0),
    (0, 1, 1),
    (2, 1, 0),
    (0, 1, 0),
    (1, 0, 0),
    (0, 0, 1),
    (1, 1, 1),
    (1, 0, 0),
    (0, 1, 0),
    (1, 1, 0),
    (0, 0, 1),
    (1, 0, 0),
    (0, 1, 0),
    (1, 0, 0),
    (0, 1, 0),
    (2, 3, 3),
]
series = [(0, 1, 0, 0), (1, 1, 0, 4), (0, 0, 0, 7), (0, 0, 14, 9), (0, 0, 21, 11)]
pvals = [
    [".16", ".77", ".95"],
    [".95", ".23", ".95"],
    [".005", ".85", ".051"],
    [".38", ".11", ".06"],
]
sites = [
    (53, 34, 19, 47, 15, 82),
    (15, 11, 4, 46, 29, 72),
    (11, 7, 4, 54, 20, 73),
    (7, 5, 2, 58, 30, 76),
]
arm = [(18, 9), (10, 9), (23, 13)]


def numbers():
    assert all(n == m + f and lo <= a <= hi for n, m, f, a, lo, hi in sites)
    assert [sum(x) for x in list(zip(*sites))[:3]] == [86, 57, 29]
    assert [pct(r[0], 86) for r in sites] == [62, 17, 13, 8]
    hist = [2, 10, 10, 24, 20, 10, 7, 3]
    assert (
        sum(hist) == 86
        and sum(hist[3:5]) == 44
        and sum(hist[:3]) < 43
        and 44 <= sum(hist[:4])
    )
    assert [(n, 68 - (n - 73)) for n in [86, 87]] == [(86, 55), (87, 54)]
    assert 68 - 53 > 87 - 73
    assert [i for i in range(87) if pct(i, 86) == 34] == [29]
    assert [i for i in range(88) if pct(i, 87) == 34] == [30]
    assert [pct(j, 87) for j in (76, 11, 11 + 19)] == [87, 13, 34]
    assert [pct(j, 86) for j in (76, 10, 10 + 19)] == [88, 12, 34]
    # 87 - 76 localized, 19 later distant recurrences and up to 3 remaining localized.
    cap = 87 - 76 + 19 + 76 - 73
    splits = [
        (n, a, b, n - a - b)
        for n in range(1, cap + 1)
        for a in range(n + 1)
        for b in range(n - a + 1)
        if [pct(x, n) for x in (a, b, n - a - b, a + b)] == [63, 17, 20, 80]
    ]
    assert splits == [(30, 19, 5, 6)]
    assert 17.85 < 1.65 * 12
    assert [pct(v, 73) for v in (51, 22, 46)] == [70, 30, 63]
    assert [[pct(a, 51), pct(b, 22), pct(a + b, 73)] for a, b in arm] == [
        [35, 41, 37],
        [20, 41, 26],
        [45, 59, 49],
    ]
    assert [a + b - c for a, b, c in zip(*arm)] == [5, 5]
    ps = [float(exact([51, 22], x)) for x in arm]
    assert [round(v, 5) for v in ps] == [0.79229, 0.08123, 0.31514]
    assert round(100 * (9 / 22 - 10 / 51), 1) == 21.3
    pm = float(exact([24, 12, 7], [2, 3, 5]))
    assert round(pm, 6) == 0.002603
    assert (73 - 24 - 12 - 7, 27 - 2 - 3 - 5) == (30, 17)
    assert [pct(a, b) for a, b in [(3, 12), (5, 7)]] == [25, 71]
    assert [float(p) for v in pvals for p in v if float(p) < 0.05] == [0.005]
    assert 22 + 14 + 4 + 46 == 86 and 46 - (73 - 36) == 9
    assert [2 + 3 + 2 + 32, 39 - 32, 32 + 32 - 39, 21 - (32 - 29)] == [39, 7, 25, 18]
    assert sum(1 for r in drugs if sum(r) > 0) == 18
    assert [tuple(map(sum, zip(*g))) for g in [drugs[:6], drugs[6:], drugs]] == [
        (3, 5, 2),
        (8, 8, 6),
        (11, 13, 8),
    ]
    assert 6 + 11 + sum(drugs[-1]) == 25
    assert list(map(sum, series)) == [1, 6, 7, 23, 32]
    assert [pct(x, 32) for x in (8, 13, 11)] == [25, 41, 34]
    for x, x0, step, t, low, high in [
        (284, 79, 29.4, 7, 4.4, 9.6),
        (218, 79, 29.4, 4.7, 4.4, 5),
        (370, 140, 44, 5.2, 3.4, 7.1),
    ]:
        assert abs((x - x0) / step - t) <= 0.1 and low <= t <= high
    print(
        "Size minima 55/54. First sites",
        splits,
        "Fisher local, distant, any, margin",
        *(round(x, 6) for x in ps + [pm]),
    )


def verify(raw, book, passages, references):
    from subprocess import check_output

    from lxml import etree as et
    from PIL import Image

    for k, v in book["items"].items():
        if v.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    t = et.parse(str(raw / "PMC2779719"))
    body = norm(t.find(".//body"))
    assert not t.xpath("//supplementary-material|//related-article|//sub-article|//app")
    assert [
        len(t.xpath("//fig")),
        len(t.xpath("//table-wrap")),
        len(t.xpath("//ref")),
    ] == [3, 5, 39]
    for term in [
        "86 patients of EMC",
        "n = 68",
        "76 of 86",
        "34% of patients",
        "63% with metastasis",
        "17% with metastasis",
        "1.7 years",
        "28 patients with follow-up data was 17.8 months",
        "2 of 24",
        "3 of 12",
        "5 of 7",
        "4.4 years–9.6 years",
        "4.4 years–5.0 years",
        "46 of 73",
        "3.4 months–7.1 months",
        "29 of 32",
        "PGA2",
        "transactivates the EWSR1-NR4A3 fusion protein",
    ]:
        assert term in body, term
    assert "17.8 months" in (raw / "version").read_text()
    tabs = [[[norm(c) for c in r] for r in q.iter("tr")] for q in t.iter("table-wrap")]
    assert "only 53 patients" in norm(t.xpath("//table-wrap")[2])
    for i, r in enumerate(tabs[0][1:]):
        assert tuple(map(int, re.findall(r"\d+", " ".join(r[1:2] + r[3:])))) == sites[i]
    assert [
        tuple(int(re.search(r"\((\d+)\)", c)[1]) for c in r[1:3]) for r in tabs[1][3:]
    ] == arm
    assert [r[-3:] for r in tabs[2][2:]] == pvals
    assert [
        tuple(int(c or 0) for c in r[-3:])
        for i, r in enumerate(tabs[3])
        if 1 <= i <= 19 and i != 7
    ] == drugs
    assert [tuple(map(int, r[-4:])) for r in tabs[4][1:]] == series
    for key, x, y in [("fig2", 284, 187), ("fig2", 218, 623), ("pic25", 370, 337)]:
        im = Image.open(raw / key).convert("L")
        assert all(im.getpixel((x, j)) < 100 for j in range(y - 4, y + 5))

    def get(k):
        return json.loads((raw / k).read_text())

    assert get("cr")["message"]["DOI"].lower() == "10.1002/cncr.23978"
    assert (
        not get("cr")["message"].get("update-to")
        and not get("updates")["message"]["total-results"]
    )
    assert get("euro")["resultList"]["result"][0]["hasSuppl"] == "N"
    assert {
        v.text.split(".")[-1]
        for v in et.parse(str(raw / "list")).xpath('//*[local-name()="Key"]')
    } == {"txt", "xml", "json"}
    pm = et.parse(str(raw / "pm"))
    assert "87 patients" in norm(pm.find(".//Abstract")) and not pm.xpath(
        "//CommentsCorrections"
    )
    pids = {
        a.findtext(".//PMID"): a
        for a in et.parse(str(raw / "refs2")).iter("PubmedArticle")
    }
    for i, r in enumerate(references[:37]):
        pid = t.xpath("//ref")[i].findtext('.//pub-id[@pub-id-type="pmid"]')
        assert pid in pids and "PMID:" + pid == r["source"]
    assert "17 of 22" in norm(pids["15920699"]) and "35 (46%) of 76" in norm(
        pids["10366145"]
    )
    assert "17.8" not in norm(et.parse(str(raw / "pazotrial")).find(".//Abstract"))
    text = check_output(["pdftotext", "-layout", str(raw / "jstage"), "-"]).decode(
        "utf-8"
    )
    assert (
        text.count("EWS") == 1
        and "NOR1" in text
        and all("Fig. " + str(i) in text for i in range(1, 6))
    )
    for k, n, r in [("perifosine", 72, False), ("r1507", 317, True)]:
        s = get(k)
        a = s["protocolSection"]
        assert a["identificationModule"]["nctId"] in norm(t.find(".//ref-list"))
        assert (
            "myxoid chondrosarcoma"
            in a["eligibilityModule"]["eligibilityCriteria"].lower()
        )
        assert (
            a["designModule"]["enrollmentInfo"] == {"count": n, "type": "ACTUAL"}
            and s["hasResults"] == r
        )
    flow = get("r1507")["resultsSection"]["participantFlowModule"]
    assert any(
        g["id"] == "FG008" and "Extraskeletal Myxoid" in g["title"]
        for g in flow["groups"]
    )
    assert any(
        r["type"] == "STARTED"
        and {"groupId": "FG008", "numSubjects": "11"} in r["achievements"]
        for r in flow["periods"][0]["milestones"]
    )
    edges = get("forwardall")
    cited = next(
        r["links"]
        for r in get("linked")["linksets"][0]["linksetdbs"]
        if r["linkname"] == "pubmed_pubmed_citedin"
    )
    assert len(edges) == 154 and {"PMID:" + p for p in cited} == {
        r["record"] for r in passages if r["pubmed"] == "yes"
    }
    for r in passages:
        for idx in filter(bool, r["indexes"].split("|")):
            e = edges[int(idx)]
            assert "doi:10.1002/cncr.23978" in e["cited"]
            ids = e["citing"].lower().split()
            assert (r["doi"] and "doi:" + r["doi"].lower() in ids) or r[
                "record"
            ].lower() in ids, r
        if r["file"]:
            assert find(raw / r["file"], r["ref"]) == (r["ref"], r["hits"])
    for key, i, term in [
        ("PMC3177793", 13, "1.7 years"),
        ("PMC12863220", 1, "in 80%"),
        ("PMC12504171", 10, "17.8 months"),
        ("PMC12504171", 85, "25% in another"),
    ]:
        block = et.parse(str(raw / key)).xpath("//body//p|//tr|//floats-group//p")[
            i - 1
        ]
        assert term in norm(block)
    print(
        sum(bool(v.get("sha256")) for v in book["items"].values()),
        "source hashes and linked comparisons passed",
    )


def main():
    checks = read("checks.csv")
    coverage = read("coverage.csv")
    passages = read("passages.csv")
    references = read("references.csv")
    book = json.loads((base / "sources.json").read_text())
    assert [r["id"] for r in checks] == [f"DRILC-{n:02d}" for n in range(1, 29)]
    assert all(all(r.values()) and r["report"] == "10.1002/cncr.23978" for r in checks)
    assert {r["area"] for r in coverage} == {
        "text",
        "figures",
        "tables",
        "supplements",
        "linked sources",
        "results",
    }
    assert all(
        r["record"] == "PMID:18951519"
        and r["outcome"] in ["Checked", "Unresolved", "Not applicable"]
        for r in coverage
    )
    assert (
        len(coverage) == 29
        and len(passages) == len({r["record"] for r in passages}) == 156
    )
    assert sum(bool(r["file"]) for r in passages) == 69
    assert sum(r["pubmed"] == "yes" for r in passages) == 75
    assert sorted(
        int(s) for r in passages for s in r["indexes"].split("|") if s
    ) == list(range(154))
    assert [int(r["reference"]) for r in references] == list(range(1, 40))
    assert all(r["source"] in str(book["identifiers"]) for r in passages)
    numbers()
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]), book, passages, references)
    print(
        len(checks),
        "checks",
        len(coverage),
        "coverage rows",
        len(references),
        "sources",
        len(passages),
        "citation candidates",
    )


if __name__ == "__main__":
    main()
