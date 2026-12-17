import csv
import hashlib
import json
import re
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


import subprocess
from datetime import date


def block(s, left, right):
    return " ".join(s[s.index(left) : s.index(right, s.index(left))].split())


def meeting(raw):
    # Pages 43–44 and 69. Abstract-level textual comparison, not file equality.
    pairs = []
    for k in ["uscap1", "uscap2"]:
        s = subprocess.check_output(
            ["pdftotext", "-layout", str(raw / k), "-"], text=True
        )
        a = block(s, "53     TRPV4", "54     Accurate")
        b = block(s, "77     Evaluation", "78     Dysplastic")
        assert (
            "4 EMC were selected" in a
            and "negative in 2 cases of EMC, while 2 cases were positive" in a
        )
        assert "low-grade (n=39)" in b and "high-grade (n=18)" in b
        assert "all 18 high-grade tumors" in b
        assert [
            (int(x), int(y), int(z))
            for x, y, z in re.findall(r"(\d+)/(\d+) \((\d+)%\)", b)
        ] == ratios
        pairs.append((a, b))
    assert pairs[0] == pairs[1]


# Same discordance in both venues. Round halves up, including 5/8.
ratios = [
    (35, 57, 61),
    (19, 39, 49),
    (14, 18, 78),
    (37, 57, 65),
    (20, 39, 51),
    (17, 18, 94),
    (2, 10, 20),
    (5, 8, 63),
    (2, 12, 17),
    (1, 10, 10),
    (7, 10, 70),
    (5, 10, 50),
    (46, 57, 81),
    (28, 39, 72),
]
assert all((200 * x + y) // (2 * y) == z for x, y, z in ratios)
assert 39 + 18 == 57 and 19 + 14 == 33 and ratios[0][0] - (19 + 14) == 2
assert 20 + 17 == 37 and 28 + 18 == 46
assert 19 + 20 - 28 == 11 and 14 + 17 - 18 == 13
assert 35 + 37 - 46 == 26 != 11 + 13
assert round(100 * (35 - 33) / 57, 1) == 3.5
assert sum([5, 5, 1, 4, 1, 4]) == 20 and 2 + 2 == 4
assert 8 + 12 + 7 * 10 == 90 and 5 + 2 + 1 + 7 + 5 == 20
assert 14 / 18 > 19 / 39 and 17 / 18 > 20 / 39 and 18 / 18 > 28 / 39
assert round(28 / 31 * 100, 1) == 90.3
assert 8 / 200 == 0.04 and 2 / 200 == 0.01
deaths = [4, 5, 8, 10, 15, 16, 17]
assert [10 - sum(i < t for i in deaths) for t in (10, 11)] == [7, 6]
assert 48 + 41 + 10 == 99
assert (date(2022, 4, 29) - date(2021, 9, 7)).days == 234
# Manual plot landmarks, conditional on build and pixel selection.
assert round(55594220 + (1059 - 1045) * 20 / (1356 - 1045)) == 55594221
a = "10.1186/s13000-022-01222-7"
b = "10.21203/rs.3.rs-824533/v1"
reports = [a, b, "10.1038/s41379-020-0463-x", "10.1038/s41374-020-0377-8"]
checks = read("checks.csv")
coverage = read("coverage.csv")
edges = read("passages.csv")
assert [r["id"] for r in checks] == [f"wang-{i:02}" for i in range(1, 38)]
assert [sum(r["report"] == d for r in checks) for d in reports] == [28, 1, 4, 4]
assert {r["root"] for r in checks if r["status"] == "conflict_as_printed"} == {
    "wang-us77",
    "wang-necrosis",
    "wang-authors",
    "wang-desmin",
    "wang-kitnegative",
}
assert len(edges) == 31 and len(coverage) == 36
assert [e["edge"] for e in edges] == [f"ref {i}" for i in range(1, 25)] + ["citer"] * 7
assert {r["record"] for r in coverage} == {
    "PMID:35488288",
    b,
    "PMID:32139822",
    "PMID:32139852",
}
assert {r["area"] for r in coverage if r["record"] == "PMID:35488288"} == {
    "text",
    "tables",
    "results",
    "figures",
    "supplements",
    "linked sources",
}
book = json.loads((here / "sources.json").read_text())
for e in edges:
    assert book["items"][e["source"]]["sha256"]
assert all(book["identifiers"][d] == "https://doi.org/" + d for d in reports)
assert book["items"]["final"]["sha256"] == book["items"]["pdf"]["sha256"]
assert all(all(z.values()) for z in checks + coverage + edges)
assert [list(x.values())[2:] for x in checks[-8:-4]] == [
    list(x.values())[2:] for x in checks[-4:]
]
print(
    "37 checks, 36 coverage rows, 24 references, 7 forward links. INSM1 grade totals 33 vs overall 35. Same root in both editions."
)


def admissible(percent_tenths):
    """Integer counts rounding just once to one decimal place."""
    return [
        (n, d)
        for d in range(1, 59)
        for n in range(d + 1)
        if (2 * percent_tenths - 1) * d <= 2000 * n < (2 * percent_tenths + 1) * d
    ]


assert admissible(354) == [(17, 48)]
assert admissible(526) == [(10, 19), (20, 38), (30, 57)]
assert not admissible(546)
assert (2 * 60000 + 11) // 22 == 5455
assert (5455 + 5) // 10 == 546


def source_test(raw):
    verify(raw)
    citations = E.parse(raw / "citemeta")
    huang = next(
        norm(r.find(".//Abstract"))
        for r in citations.findall("PubmedArticle")
        if r.findtext(".//PMID") == "36948401"
    )
    assert "58 EMCs" in huang and "35.4%, 52.6%, and 54.6%" in huang
    assert json.loads((raw / "hupdate").read_text())["message"]["total-results"] == 0

    def xml(k):
        return E.parse(raw / k)

    def j(k):
        return json.loads((raw / k).read_text())

    w = xml("PMC9052449")
    assert (
        len(w.findall(".//fig")) == 6
        and not w.findall(".//table-wrap")
        and not w.findall(".//supplementary-material")
    )
    assert len(xml("obj").findall(".//{*}Key")) == 10
    assert not xml("pub").findall(".//PubmedArticle[1]//CommentsCorrections")
    assert len(w.findall(".//ref")) == 24
    pub = {
        t.findtext(".//PMID"): norm(t.find(".//Abstract"))
        for t in xml("pub").findall("PubmedArticle")
    }
    for r, e in zip(w.findall(".//ref"), edges[:24], strict=True):
        if e["linked"].isdigit():
            assert e["linked"] in pub and e["linked"] in norm(r)
    assert len(pub) == 23
    assert "4, 5, 8, 10, 15, 16, and 17 years" in pub["1451062"]
    assert "13, 14, and 16 years" in pub["1451062"]
    assert "90%, 70%, and 60%" in pub["10366145"] and "29%" in pub["10366145"]
    assert "Ki-67 > or = 10%" in pub["10955458"] and "univariate" in pub["10955458"]
    assert "Twenty-eight of the 31" in pub["29327709"] and "(2/20)" in pub["11865845"]
    assert "62-75%" in pub["28383167"]
    assert "Brooke J, John R, Travis S, Mohammed M" in norm(w.findall(".//ref")[22])
    assert [
        v.text for v in xml("PMC8395296").findall(".//front//contrib/name/surname")
    ] == ["Jennings", "Rieth", "Snyders", "Milhem"]
    case = norm(w.find("body"))
    for t in [
        "no necrosis within the tumor",
        "Local necrosis was observed",
        "> 80%",
        "> 90%",
        "2/10 HPF",
        "~ 40%",
        "a single nucleotide variant (A to G)",
        "7.0 × 5.4 × 2.7",
        "7 × 6 × 3",
        "7.5 × 5.1 × 3.3",
    ]:
        assert t in case, t
    pre = j("preprintcr")["message"]
    final = j("journalcr")["message"]
    assert pre["posted"]["date-parts"] == [[2021, 9, 7]] and final["published"][
        "date-parts"
    ] == [[2022, 4, 29]]
    for v in pre, final:
        assert [r["family"] for r in v["author"]] == [
            "Wang",
            "You",
            "Chen",
            "Lin",
            "Wu",
        ]
    assert "nearly 2 months" in pre["abstract"] and "~ 10 month" in norm(
        w.find(".//abstract")
    )
    negatives = "myogenin, S-100, SYN, INSM1, CD34, STAT6, INI-1, Brachyury, ERG, TLE1, AE1/AE3, WT-1, CD99 and SMA"
    assert len(negatives.split(", ")) + 1 == 14
    for s in (pre["abstract"], norm(w.find(".//abstract")), case):
        assert negatives in s and re.search(
            r"positive for CD117.*?(?:Vim|vimentin), CD56.*?and NSE.*?focal.*?desmin", s
        )
    assert j("preprintoa")["id"] == j("journaloa")["id"]
    assert sorted(len(t["Exon"]) for t in j("nrGene")["Transcript"]) == [5, 7, 8, 9]
    c = j("cvfull")["result"]["13866"]
    assert "p.Lys642Glu" in c["title"] and {
        v["assembly_name"]: v["start"] for v in c["variation_set"][0]["variation_loc"]
    } == {"GRCh37": "55594221", "GRCh38": "54728055"}
    for k in ["uscr0", "uscr1alt", "journalnotices", "crossmark"]:
        assert j(k)["message"]["total-results"] == 0
    assert j("citingOA")["meta"]["count"] == 7
    assert len(j("journaloc")) == len(j("journalss")["citations"]) == 6
    assert "Uniformly, they are negative for SMA, and desmin" in norm(
        xml("PMC10756670").find("body")
    )
    assert "Uniformly, they are negative for keratin, SMA and desmin" in norm(
        xml("PMC3961448").find("body")
    )
    r = xml("PMC12504171")
    assert (
        "consistently negative for KIT (CD117)" in norm(r.find("body"))
        and len(r.findall('.//xref[@rid="CR130"]')) == 2
    )
    assert not re.search(
        r"\bKIT\b|CD117", norm(xml("PMC4015728").find("body")), re.IGNORECASE
    )
    assert "TAF15-NR4A3 fusion an additional EWSR1" in norm(
        xml("PMC3371325").find("body")
    )
    meeting(raw)
    print(
        "Receipts, source passages and two editions verified. Image judgments require visual review."
    )


if len(sys.argv) > 1:
    source_test(Path(sys.argv[1]))
