"""Check the case packet offline. Optional argument is a folder of public source files."""

import csv
import hashlib
import json
import re
import sys
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
source = json.loads((HERE / "sources.json").read_text())
items = source["items"]


def read(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert all(all(row.values()) and None not in row for row in rows)
    return rows


checks = read("checks")
coverage = read("coverage")
refs = read("references")
links = read("passages")
assert [r["id"] for r in checks] == [f"TAKAG-{i:02}" for i in range(1, 31)]
assert all(r["report"] == "10.5114/jcb.2022.115161" for r in checks)
assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "TAKAG-09",
    "TAKAG-24",
]
assert all(
    r["status"] in {"compatible", "conditional", "conflict_as_printed", "unresolved"}
    for r in checks
)
assert {r["record"] for r in coverage} == {"PMID:35494187"}
assert {r["area"] for r in coverage} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
assert sum(r["area"] == "figures" for r in coverage) == 6
assert [r["ref"] for r in refs] == [str(i) for i in range(1, 20)]
assert all(r["receipt"] in items for r in refs + links)
assert len(links) == 5 and len({r["record"] for r in links}) == 3
assert all(r["scope"] == coverage[i - 19]["assessment"] for i, r in enumerate(refs))
assert all(
    r.get("url") and r.get("checked") and ("sha256" in r or "error" in r)
    for r in items.values()
)
assert all(r["pmid"] in source["identifiers"] for r in refs if r["pmid"] != "none")

# Independent transcription by site from the printed table, in column order.
columns = [
    (["177.0", "13.0", "75.4", "32.2", "13.5", "8.8", "8.6"], "Yes", 41, "Gr. 2"),
    (["16.6", "14.2", "87.1", "54.4", "30.3", "8.6", "8.0"], "Yes", 36, "–"),
    (["6.1", "14.0", "86.0", "53.3", "31.7", "7.3", "6.5"], "Yes", 36, "–"),
]
for values, control, months, skin in columns:
    vol, d90, v100, v150, v200, d1, d2 = map(D, values)
    assert vol > 0 and 90 > v100 >= v150 >= v200 >= 0
    assert 0 < d90 < 15 and 15 > d1 >= d2 > 0
assert (D("13.0") / 15 * 100).quantize(D("0.1")) == D("86.7")
assert [D("0.13") * x for x in (15, 30)] == [D("1.95"), D("3.90")]
assert [c[2] for c in columns] == [41, 41 - 5, 41 - 5] and 11 - 5 == 6


def model(total, n):
    return D(total) * (1 + D(total) / n / 4)


assert [model(*p) for p in [(8, 1), (30, 2), (60, 8)]] == [24, D("142.5"), D("172.5")]
assert 12 / 15 == 0.80 and 15 + 5 == 20 and 6 / 13 < 0.5 < 9 / 10
# Tween Table 2 by column. Each key is total Gy and number of fractions.
bone = {
    "8/1": 2,
    "17/2": 1,
    "20/5": 6,
    "30/3": 3,
    "30/10": 4,
    "35/15": 1,
    "36/12": 2,
    "39/13": 1,
    "50/20": 1,
    "50.4/28": 1,
    "60/8": 1,
}
soft = {
    "8/1": 9,
    "12/2": 1,
    "15/10": 1,
    "16/2": 2,
    "17/2": 1,
    "17/5": 1,
    "20/5": 29,
    "21/3": 6,
    "24/4": 1,
    "25/5": 6,
    "30/6": 1,
    "30/10": 9,
    "35/15": 3,
    "36/6": 3,
    "36/9": 12,
    "36/12": 11,
    "39/13": 4,
    "40/15": 4,
    "45/12": 1,
    "45/20": 1,
    "50/20": 3,
}
assert (len(bone), len(soft), len(bone.keys() & soft.keys()), len(bone | soft)) == (
    11,
    21,
    8,
    24,
)
assert (sum(bone.values()), sum(soft.values())) == (23, 109)
assert 109 + 23 == 132 and 114 + 23 == 137
print(
    "Takagawa checks, site clocks, unit alternatives, dose model and schedule counts passed"
)


def replay(folder):
    import fitz
    from lxml import etree as et
    from lxml import html

    for name, r in items.items():
        if "sha256" in r:
            raw = (folder / name).read_bytes()
            assert hashlib.sha256(raw).hexdigest() == r["sha256"] and len(raw) == int(
                r["bytes"]
            ), name

    def J(name):
        return json.loads((folder / name).read_bytes())

    def X(name):
        return et.parse(str(folder / name))

    def S(e):
        return " ".join("".join(e.itertext()).split())

    def B(k):
        return S(X("PMC" + str(k)).find(".//body"))

    def pdf(name):
        with fitz.open(str(folder / name), filetype="pdf") as doc:
            return [" ".join(p.get_text().split()) for p in doc]

    def tb(t):
        return [[S(c) for c in tr] for tr in t.findall(".//tr")]

    a = X("PMC9044308")
    assert a.findtext('.//article-id[@pub-id-type="pmid"]') == "35494187"
    assert len(a.findall(".//ref")) == 19
    for r in refs:
        n = a.find('.//ref[@id="ref' + r["ref"] + '"]')
        assert (n.findtext('.//pub-id[@pub-id-type="pmid"]') or "none") == r["pmid"]
    fig = a.findall(".//body//fig")
    assert len(fig) == 6 and all("100% (15 Gy)" in S(fig[n]) for n in (0, 2, 4))
    assert len(a.findall(".//supplementary-material")) == 1
    files = X("files").findall(".//{*}Key")
    assert sum(k.text.endswith(".jpg") for k in files) == 6
    assert sum("s001.pdf" in k.text for k in files) == 1
    assert len(a.findall(".//table-wrap")) == 1
    table = tb(a.find(".//table-wrap"))
    assert table[0][1:] == ["Rt inguinal lymph node", "Rt breast", "Rt popliteal fossa"]
    assert table[3][-4] == "CTV D90 (Gy)"
    for i, (values, control, m, skin) in enumerate(columns):
        assert [r[-3 + i] for r in table[2:]] == values + [control, str(m), skin]
    sentence = "13.0%, 75.4%, 32.2%, and 13.5%"
    p = pdf("pdf")
    assert len(p) == 7 and sentence in p[2] and "CTV D90 (Gy) 13.0 14.2 14.0" in p[2]
    assert sentence in B(9044308) and sentence in S(
        html.parse(str(folder / "whole")).find('.//div[@id="article-body"]')
    )
    assert all(
        x in B(9044308)
        for x in (
            "solitary lung metastasis",
            "multiple lung metastasis",
            "12-cm lymph node",
            "5 months",
            "11 months",
            "41 months",
            "grade 2 dermatitis",
            "142 Gy",
            "24 Gy",
        )
    )
    assert "392: 185-190" in p[6] and "392: 185-190" in S(a.find('.//ref[@id="ref13"]'))
    supp = pdf("supp")
    assert len(supp) == 2 and all(s in supp[0] for s in ("2007", "2015"))
    assert "specimen" in supp[1] and "MRI" in supp[1]
    ab = {
        e.findtext(".//PMID"): e
        for key in ("refs", "hist", "search")
        for e in X(key).findall(".//PubmedArticle")
    }
    assert (
        ab["11153986"].findtext(".//JournalIssue/Issue")
        == J("series")["resultList"]["result"][0]["issue"]
        == J("mcoryoa")["biblio"]["issue"]
        == "382"
    )
    for ref in a.findall(".//ref"):
        pid = ref.findtext('.//pub-id[@pub-id-type="pmid"]')
        if pid is None:
            continue
        assert ab[pid].findtext(".//LastName").casefold() in S(ref).casefold()
        assert ab[pid].findtext(".//JournalIssue//Year") in S(ref)
        ds = ref.findtext('.//pub-id[@pub-id-type="doi"]')
        assert ds.lower() == ab[pid].findtext('.//ArticleId[@IdType="doi"]').lower()
    for key in ("novel", "nr"):
        q = J(key)["esearchresult"]
        assert int(q["count"]) == len(q["idlist"]) and all(k in ab for k in q["idlist"])
    assert not ab["35494187"].findall(".//CommentsCorrections")
    for pid, s in [
        ("1782363", "9;22"),
        ("7635565", "might also be involved"),
        ("8634690", "named TEC"),
        ("2111968", "192-iridium implantation"),
        ("1513440", "radiation implant"),
        ("11153986", "six of 13"),
        ("1451062", "all patients but one"),
    ]:
        assert s in S(ab[pid]), pid
    assert "125I Brachytherapy" in S(X("PMC8426030").getroot()) and "Stenman" in B(
        7563993
    )
    assert "wide excision with negative margins" in pdf("guide")[3]
    assert "made under authorship" in " ".join(pdf("guideerr"))
    assert "12 out 15 cases" in B(2834957)
    tw = X("PMC6955748").findall(".//table-wrap")

    def pair(s):
        return re.sub(r"\s+gy\s+", "/", s.lower()).rstrip("#")

    col = tb(tw[1])[2:]

    def values(idx):
        return {pair(row[i]): int(row[i + 1]) for row in col for i in idx if row[i]}

    assert values([0]) == bone and values([2, 4]) == soft
    assert {pair(r[i]) for r in tb(tw[3])[1:] for i in (0, 2)} == set(bone | soft)
    assert "no. of patients treated" in pdf("tween")[2]
    assert all(s in B(6955748) for s in ("25 different", "56%", "67%", "70%", "55%"))
    for key in ("upd", "updb", "updrem", "twcorr", "ss", "sh"):
        assert J(key)["message"]["total-results"] == 0
    assert set(J("cite")["linksets"][0]["linksetdbs"][0]["links"]) == {
        "37301983",
        "41055792",
    }
    citing = {"10.1093/jrr/rrad041", "10.1007/s00432-025-06316-5"}
    assert {r["doi"].split("doi.org/")[1] for r in J("citers")["results"]} == citing
    assert {r["citing"].split("doi:")[1].split()[0] for r in J("oc")} == citing
    assert "controlling metastatic" in S(
        X("PMC10354856").find('.//body//xref[@rid="ref9"]').getparent()
    )
    review = X("PMC12504171")
    assert len(review.findall('.//body//xref[@rid="CR118"]')) == 2

    def passage(ref):
        return S(review.find('.//body//xref[@rid="' + ref + '"]').getparent())

    a, b = passage("CR96"), passage("CR118")
    assert all(
        "adductor magnus" in p
        and "partial radiographic response" in p
        and "40 Gy in 10 fractions" in p
        for p in (a, b)
    )
    assert "Qiu" in a and "Takagawa" in b and "36 months" in b and "13.0%" not in b
    left, right = [re.findall(r"[a-z0-9]+", s.lower()) for s in (a, b)]
    assert len(left) == 508 and len(right) > len(left)
    assert [(i, x, y) for i, (x, y) in enumerate(zip(left, right), 1) if x != y] == [
        (28, "qiu", "takagawa"),
        (31, "2014", "2022"),
    ]
    for key in ("CR96", "CR118"):
        assert "13.0%" not in passage(key)
    assert "13.0%" not in B(10354856)
    assert "ten courses" in S(html.parse(str(folder / "qpub")).getroot())
    print(
        "Public file hashes, case displays, linked tables, notices and citations passed"
    )


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
