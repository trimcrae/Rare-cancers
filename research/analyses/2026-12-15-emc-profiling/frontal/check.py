"""Check the FRONTAL counts and optional primary reports. No patient records reconstructed."""

import hashlib
import json
import re
import sys
from pathlib import Path
from statistics import median
from unicodedata import normalize

BASE = Path(__file__).resolve().parent
d = json.loads((BASE / "inputs.json").read_text())
src = json.loads((BASE / "sources.json").read_text())
lines = d["prior_palliative_lines_Table_3"]
n = d["profiled"]
assert sum(q["patients"] for q in lines) == n == 205
assert [q["lines"] for q in lines] == ["0", "1", "2", "3", ">3"]
assert all(round(100 * q["patients"] / n, 1) == q["pct"] for q in lines)
margins = [sum(q["patients"] for q in lines[: j + 1]) for j in range(len(lines))]
assert margins == [17, 69, 121, 163, 205]
rank = (n + 1) // 2
assert margins[1] < rank <= margins[2]
for upper in [4, d["max"]]:
    # Endpoints of the open upper bin bound every possible median.
    grouped = [
        i
        for i, q in zip([0, 1, 2, 3, upper], lines, strict=True)
        for _ in range(q["patients"])
    ]
    assert (
        median(grouped)
        == median(grouped[lines[0]["patients"] :])
        == 2
        != d["printed_median"]
    )
print("Median rank", rank, "cumulative counts", margins, "median is 2")
assert d["recommended"] - d["died_before_start"] - d["declined"] == d["treated"]
assert d["recommended"] <= d["actionable"] <= n
assert sum(d["assay_counts"]) == n + 1
assert round(100 * d["controlled_16_weeks"] / n, 1) == 14.6
assert d["controlled_16_weeks"] / d["treated"] == 0.6
# The controlled sarcoma is outside the no-prior-palliative group.
naive = d["zero_lines_sarcoma"]
naive_treated = d["zero_lines_sarcoma_receiving_matched_treatment"]
assert naive_treated == 1 and d["zero_lines_receiving_matched_treatment"] == 3
control = d["matched_sarcomas_controlled_in_Table_5"]
assert control == 1
counts = [
    n_prev + naive_treated
    for n_prev in range(control, d["sarcoma"] - naive + 1)
    if n_prev + naive_treated - control <= d["treated"] - d["controlled_16_weeks"]
]
assert counts == list(range(2, 21))
print("Outer limits on matched therapy in all sarcomas", min(counts), max(counts))
assert len(src["frontal_leads"]) == 4
if len(sys.argv) > 1:
    from lxml import etree, html

    path = Path(sys.argv[1])

    def read(k):
        return json.loads((path / k).read_bytes())

    def xml(k):
        return etree.parse(str(path / k))

    def t(x):
        return " ".join(" ".join(x.itertext()).split())

    def tables(root, query):
        return [
            [[t(c) for c in tr] for tr in table.xpath(".//tr")]
            for table in root.xpath(query)
        ]

    for key, item in src["retrieval"].items():
        if item.get("status") == 200:
            assert (
                hashlib.sha256((path / key).read_bytes()).hexdigest() == item["sha256"]
            ), key
    paper = xml("PMC12939597")
    prior = xml("PMC9693140")
    main = tables(paper, "//table-wrap")
    pre = tables(html.parse(str(path / "pre")), "//table")
    pub = tables(html.parse(str(path / "publisher")), "//table")
    assert main[2:6] == pub[3:7]
    assert (
        main[2][8:13]
        == pre[3][8:13]
        == [[r["lines"], str(r["patients"]), str(r["pct"])] for r in lines]
    )
    assert main[2][-1][1] == pre[3][-1][1] == "3 (median)"
    assert main[3][3] == pre[4][3] == ["Sarcomas", "27", "1", "NA", "NA", "28"]
    assert main[4][1:] == pre[6][1:] and main[5][1:] == pre[7][1:]
    assert len({r[0] for r in main[4][1:]}) == len(main[4]) - 1 == 30
    assert [r for r in main[4] if r[1] == "Sarcomas"] == [
        ["70", "Sarcomas", "ALK fusion", "Alectinib", "17"]
    ]
    assert main[5][-1] == ["Total", "30", "60.0", "20", "40.0", "50"]
    assert [sum(int(r[j]) for r in main[5][1:-1]) for j in (1, 3, 5)] == [30, 20, 50]
    s = t(paper.find("body"))
    for text in [
        "median number of palliative lines of treatment until the CGP was three",
        "nine had sarcomas",
        "three received targeted treatment",
        "a sarcoma case without disease control (progressed within 13 weeks)",
        "treated with everolimus",
        "five patients died",
        "one patient refused",
        "56 received targeted treatment recommendations",
        "104 patients with actionable",
        "27 (13.1%)",
        "117 patients (56.8%)",
        "62 (30.1%)",
        "absence of progression",
        "60.0% of those treated",
        "14.6% of all patients",
        "One patient had both primary and metastatic samples tested",
    ]:
        assert text in s, text
    assert not re.search(
        r"NR4A3|myxoid|chondrosarcoma|\bEMCS?\b|pazopanib", s, re.IGNORECASE
    )
    assert "available on request" in t(paper.find("back"))
    assert not paper.xpath("//media|//supplementary-material")
    bucket = xml("files")
    assert bucket.findtext("{*}IsTruncated") == "false"
    names = [k.text for k in bucket.findall("{*}Contents/{*}Key")]
    assert (
        len(names) == 7
        and sum(n.endswith(".jpg") for n in names) == 3
        and all(n.endswith((".xml", ".json", ".pdf", ".txt", ".jpg")) for n in names)
    )
    assert (
        read("prebiblio")["message"]["relation"]["is-preprint-of"][0]["id"]
        == "10.3390/curroncol33020066"
    )
    assert "146 patients" in read("ascobiblio")["message"]["abstract"]
    assert (
        len(
            {
                q.get("DOI")
                for q in read("xreg")["message"]["items"]
                if "Portugal" in q.get("title", [""])[0]
            }
        )
        == 4
    )
    assert (
        read("fig") == []
        and read("bio")["totalHits"] == 0
        and read("updates")["message"]["total-results"] == 0
    )
    assert read("data")["meta"]["total"] == read("datacite")["meta"]["total"] == 0
    assert (
        len(
            {
                p.text
                for k in ("pubdocs", "pubtitleinfo")
                for p in xml(k).xpath("//MedlineCitation/PMID")
            }
        )
        == 46
    )
    assert (
        read("eurofollow")["hitCount"] == 17
        and len(xml("citerecs").xpath("//PubmedArticle")) == 17
    )
    assert all("nextPageToken" not in read(key) for key in ("pttrial", "who"))

    def authors(root):
        return {
            normalize("NFKD", t(el)).encode("ascii", "ignore").decode()
            for el in root.xpath('//contrib[@contrib-type="author"]/name')
        }

    assert authors(paper) & authors(prior) == {"Lopes-Bras Raquel", "Costa Luis"}
    old = tables(prior, "//table-wrap")
    row = next(r for r in old[5] if r[0] == "29")
    assert "EWSR1-NR4A3" in " ".join(row) and "Pazopanib" in " ".join(row)
    assert "regardless of NGS results" in t(prior.find("body"))
    print(
        "Verified source hashes, linked versions, all controlled rows and outcome totals."
    )
