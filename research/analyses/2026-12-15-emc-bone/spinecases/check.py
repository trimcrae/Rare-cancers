"""Recompute patient-level timing, preserve unresolved site assignments, check optional originals."""

import csv
import json
import re
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

base = Path(__file__).resolve().parent


def text(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def scan(raw):
    from lxml import etree, html

    qs = [
        set(json.loads((raw / f"q{i}").read_text())["esearchresult"]["idlist"])
        for i in range(3)
    ]
    articles = [
        a
        for i in (0, 100, 200)
        for a in etree.parse(str(raw / f"m{i}")).findall("PubmedArticle")
    ]
    assert {a.findtext("./MedlineCitation/PMID") for a in articles} == set.union(*qs)
    terms = r"\b(vertebr\w*|spinal|spine|sacrum|sacral|iliac|ilium|skull|rib|ribs|sternum|sternal|osseous|cranial|manubrium|bone metast\w*|to bone|bones|bony|mandib\w*|pelvic bone|ischi\w*|pubic|T\d{1,2}|L\d{1,2})\b"

    def flag(s):
        return str(int(bool(re.search(terms, s, re.IGNORECASE))))

    for a in articles:
        pid = a.findtext("./MedlineCitation/PMID")
        k = a.findtext('./PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]') or ""
        title = text(a.find(".//ArticleTitle"))
        ab = text(a.find(".//Abstract"))
        mode, bodyflag = "", ""
        if k:
            if (raw / k).exists():
                b = etree.parse(str(raw / k)).find("body")
                mode = "XML"
            else:
                b = html.parse(str(raw / (k + "html"))).xpath("//article")[0]
                mode = "HTML"
            bodyflag = str(
                int(any(flag(text(p)) == "1" for p in b.xpath(".//p|.//tr")))
            )
        yield [
            pid,
            " ".join(str(i) for i, q in enumerate(qs) if pid in q),
            k,
            str(int(bool(ab))),
            flag(title + " " + ab),
            mode,
            bodyflag,
            title,
        ]


def origins(raw, rows):
    from lxml import etree, html

    for key, info in json.loads((base / "sources.json").read_text()).items():
        if "sha256" in info:
            assert sha256((raw / key).read_bytes()).hexdigest() == info["sha256"], key

    def table(k):
        d = html.parse(str(raw / k))
        return [[text(z) for z in r.xpath("th|td")] for r in d.xpath("//tr")]

    one = table("t1_1")
    assert one[0][1:] == ["1", "2", "3", "4"]
    assert html.parse(str(raw / "t1_1")).xpath("//tr[1]/*[2]/@colspan") == ["2"]
    assert one[1][3] == "Male/65"
    two = table("t1_2")
    for i, r in enumerate(rows, 1):
        columns = [1, 2] if i == 1 else [i + 1]
        values = lambda j, columns=columns: [
            v.lower() for c in columns for v in one[j][c].split(", ") if v
        ]
        assert values(2) == [r["origin"]]
        assert values(3) == r["bone_months"].split(";")
        assert values(4) == r["sites_t1"].split(";")
        assert values(5) == [r["lung_month"]]
        assert values(6) == [r["outcome"]]
        assert [
            v.lower()
            for key, v in zip(two[0], two[1], strict=True)
            if key.split("-")[0] == str(i)
        ] == r["sites_t2"].split(";")

    def main(k):
        return text(html.parse(str(raw / k)).xpath("//main")[0])

    assert "adjacent femur 21 months" in main("f1_2")
    assert "patient 2, man, aged 63" in main("f1_3") and "thoracic vertebra" in main(
        "f1_3"
    )
    assert "adjacent femur (patient 4" in main("f1_4")
    assert "Skeletal metastases occurred after lung metastases in 2 cases" in main(
        "sp1"
    )
    assert "20 months later" in main("sp0")
    assert "multiple vertebral levels" in main("sp0")
    assert not json.loads((raw / "update1").read_text())["message"]["total-results"]
    assert not json.loads((raw / "updates0").read_text())["message"]["total-results"]
    for a in etree.parse(str(raw / "relatedmed")).findall("PubmedArticle"):
        assert not a.xpath(".//CommentsCorrections")
    h = text(etree.parse(str(raw / "PMC9330136")).find("body"))
    assert (
        h.index("pulmnoary")
        < h.index("1 month after the through-knee amputation")
        < h.index("ribs, vertebral body and ilium")
    )
    f = etree.parse(str(raw / "PMC3371325"))
    ff = [
        [text(c) for c in tr.xpath("./td")]
        for tr in f.xpath('//table-wrap[@id="Tab2"]//tr')
    ]
    ix = next(j for j, v in enumerate(ff) if v and v[0] == "8")
    assert ff[ix][-1] == "Bone, lung, LN" and ff.index(["MEC"]) < ix < ff.index(["EMC"])
    assert [v[0] for v in ff[ff.index(["EMC"]) + 1 :] if "lung" in v[-1]] == ["15"]
    print("Source hashes, raw patient cells, captions and controls match")


with (base / "cases.csv").open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 4
differences = []
distant = []
for i, r in enumerate(rows, 1):
    assert i == int(r["case"])
    times = list(map(int, r["bone_months"].split(";")))
    if r["adjacent_femur"] == "yes":
        times.pop(0)
    if r["lung_month"] == "none":
        assert not times
        continue
    lung = int(r["lung_month"])
    if r["sites_t1"] != r["sites_t2"]:
        differences.append(i)
    assert all(t < int(r["outcome"].split()[1]) for t in times + [lung])
    distant.append(min(times) - lung)
assert distant == [17, -46, 1] and differences == [1, 2]
print("First distant bone minus lung labels in months:", distant)
with (base / "screen.csv").open() as f:
    records = list(csv.reader(f))[1:]
assert len(records) == len({r[0] for r in records}) == 283
assert [sum(str(i) in r[1].split() for r in records) for i in range(3)] == [69, 86, 196]
assert sum(int(r[3]) for r in records) == 272
assert sum(bool(r[5]) for r in records) == 83
print(
    "Search inventory",
    len(records),
    Counter(r[5] for r in records),
    sum(r[6] == "1" for r in records),
    "full-text flags",
)
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    assert records == list(scan(raw))
    origins(raw, rows)

# A list in a cell does not map individual dates to individual distant sites.
# Test either assignment of the two reported dates to spine.
spinal_offsets = []
for r in rows[:2]:
    times = [int(t) for t in r["bone_months"].split(";")]
    if r["adjacent_femur"] == "yes":
        times.pop(0)
    spinal_offsets.append([t - int(r["lung_month"]) for t in times])
assert spinal_offsets == [[17, 20], [-46, -32]]
print("Spine minus lung label choices assuming one date per site:", spinal_offsets)
