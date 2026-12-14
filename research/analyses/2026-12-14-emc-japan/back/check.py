import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
p = argparse.ArgumentParser()
p.add_argument("--raw", type=Path)
p.add_argument("--frame", type=Path)
p.add_argument("--control", type=Path)
p.add_argument("--follow-up", type=Path)
args = p.parse_args()
src = json.loads((HERE / "sources.json").read_text())

rx = re.compile(
    r"myxoid[\W_]*chondr(?:o|ω)[\W_]*sarc|myxoid[\W_]*chondr(?!oma)|\bNR4A[ -]?3|(?<![a-z])(?:E[ -]?MCS?|E[ -]?SMCS?|EMCHS)(?![a-z])|extraskeletal[\W_]+myxo|extra[ -]?skel\w*\s+mx\b",
    re.IGNORECASE,
)


pt = re.compile(
    r"\b(cis[ -]?platin|CDDP|carboplatin|oxaliplatin|platinum|cis[ -]?dichloro|paraplatin|CBDCA)",
    re.IGNORECASE,
)
extra = re.compile(
    r"\b(?:EWS(?:R1)?[ -]*(?:CHN|NR4A3)|TAF15[ -]*NR4A3|extraskeletal chondrosarcoma|extraosseous myxoid|NR4A[ -]?3|chondrosarcoma.{0,6}myxoid)\b",
    re.IGNORECASE,
)


def remove(d, query):
    for x in d.xpath(query):
        if x.getparent() is not None:
            x.getparent().remove(x)


def text(s):
    return " ".join(
        " ".join(
            " ".join(n.itertext()) + " " + "".join(n.itertext()) for n in s
        ).split()
    )


def inspect(r):
    from lxml import etree, html

    pm = r["pmcid"]
    data = (args.raw / r["file"] if r["core"] != "2" else args.control).read_bytes()
    assert hashlib.sha256(data).hexdigest() == r["sha256"]
    web = r.get("file", "").endswith(("ht", "alt"))
    d = html.fromstring(data) if web else etree.fromstring(data)
    if web:
        remove(
            d,
            '//script|//style|//section[starts-with(@id,"ref-list") or @id="references"]|//div[@class="ref-list"]|//section[@class="ref-list"]',
        )
        baseline = text(d.xpath("//article"))
        root = d.xpath("//article")
        attrs = " ".join(
            " ".join(n.xpath(".//@alt|.//@aria-label|.//@title")) for n in root
        )
        areas = d.xpath("//article//aside")
        table = d.xpath("//article//aside//table")
    else:
        baseline = text(d.xpath("//article-meta/abstract|//body|//floats-group"))
        remove(
            d,
            "//ref-list|//article-meta/title-group|//article-meta/abstract|//body|//floats-group|//contrib-group|//aff|//journal-meta|//permissions|//article-id",
        )
        attrs = " ".join(d.xpath("//@alt|//@aria-label|//@title"))
        areas = [d]
        table = d.xpath("//table-wrap")
    row = [
        pm,
        r["core"],
        int("1" in [r["content_hit"], r["title_abstract_hit"]]),
        int(web),
        len(table),
        int(bool(pt.search(baseline))),
    ]
    for name, t in (("out", text(areas)), ("table", text(table)), ("alt", attrs)):
        for tag, reg in [("emc", rx), ("pt", pt), ("extra", extra)]:
            m = reg.search(t)
            row.append(int(bool(m)))

    return row


header = [
    "pmcid",
    "core",
    "hit",
    "web",
    "tables",
    "base_p",
    "out_e",
    "out_p",
    "out_x",
    "tab_e",
    "tab_p",
    "tab_x",
    "alt_e",
    "alt_p",
    "alt_x",
]
if args.raw:
    assert args.frame and args.control
    assert hashlib.sha256(args.frame.read_bytes()).hexdigest() == src["frame_sha256"]
    records = [r for r in csv.DictReader(args.frame.open()) if r["access"] == "article"]
    records.append(
        {
            "pmcid": "PMC2779719",
            "core": "2",
            "content_hit": "1",
            "title_abstract_hit": "1",
            "sha256": src["control"]["sha256"],
        }
    )
    computed = [list(map(str, inspect(r))) for r in records]
    if not (HERE / "scan.csv").exists():
        with (HERE / "scan.csv").open("w") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(computed)
    assert list(csv.reader((HERE / "scan.csv").open())) == [header, *computed]
data = list(csv.DictReader((HERE / "scan.csv").open()))
control = data.pop()
assert control["pmcid"] == "PMC2779719" and control["tab_p"] == control["tab_e"] == "1"
assert len(data) == 944


def ids(k):
    return {r["pmcid"] for r in data if r[k] == "1"}


print(
    len(ids("web")),
    sum(int(r["tables"]) for r in data),
    sum(int(r["tables"]) > 0 for r in data),
)
print("New disease, platinum", ids("out_e") - ids("hit"), ids("out_p") - ids("base_p"))
print("Table hits", ids("tab_e"), ids("tab_p"))
assert ids("out_e") - ids("hit") == {"PMC2987713"}
assert ids("out_p") - ids("base_p") == {"PMC2777645"}
assert ids("out_x") <= ids("out_e")
assert not (ids("alt_e") | ids("alt_p") | ids("alt_x"))
assert ids("tab_e") == {"PMC2987713", "PMC7757586"}
assert ids("tab_p") == {"PMC2777645", "PMC2852396"}
assert sum([15, 9, 8, 4, 3, 1, 1, 1, 1, 1]) == 44
assert 4 + 38 + 90 == 12 + 75 + 45 == 132
assert 42 + 44 + 44 == 130
assert 90 - 45 != 44
assert len(ids("web")) == 220 and len(ids("out_e")) == 19 and len(ids("out_p")) == 10
assert (
    sum(int(r["tables"]) for r in data) == 74
    and sum(int(r["tables"]) > 0 for r in data) == 25
)
if args.raw:
    from lxml import etree

    def tbl(pm, key):
        tree = etree.parse(args.raw / src[pm]["file"])
        return [
            [" ".join("".join(c.itertext()).split()) for c in t]
            for t in tree.xpath("//back//table-wrap[@id='" + key + "']//tbody/tr")
        ]

    grade = "PMC2987713"
    hist = "Extraskeletal myxoid chondrosarcoma"
    assert [hist, "1", "0.8"] in tbl(grade, "T1")
    assert "Myxoid chondrosarcoma" in tbl(grade, "T2")[0][0]
    assert [hist, "1", "2", "3"] in tbl(grade, "T5")
    assert sum(int(v[1]) for v in tbl(grade, "T5")) == 44
    assert [v[0] for v in tbl(grade, "T4")[:3]] == ["1 (n=04)", "2 (n=38)", "3 (n=90)"]
    assert ["EMC", "5", "59.2", "33.9", "73.4", "4.1", "81.7"] in tbl(
        "PMC7757586", "tb6"
    )
    assert [v[2] for v in tbl(grade, "T4")[:3]] == ["1 (n=12)", "2 (n=75)", "3 (n=45)"]
    assert [v[0][-6:] for v in tbl(grade, "T6")[:3]] == ["(n=42)", "(n=44)", "(n=44)"]
    appendix = tbl("PMC7757586", "tb6")
    assert sum(int(row[1]) for row in appendix) == 455
    assert any(v[:3] == ["Synovial sarcoma", "68", "17.5"] for v in appendix)
    assert any(
        v[:3] == ["Phyllodes tumor", "2", "117.8"] and v[-1] == "19.7" for v in appendix
    )
    younger = etree.parse(args.raw / src["PMC7757586"]["file"])
    main = younger.xpath("//table-wrap[@id='tb2']//tr")
    assert "SS" in "".join(main[0][3].itertext()) and "68" in "".join(
        main[0][3].itertext()
    )
    assert any(
        "Median OS" in "".join(v[0].itertext())
        and "".join(v[3].itertext()).startswith("19.5")
        for v in main
        if len(v) > 3
    )
    assert ["Systemic*", "7"] in tbl("PMC2777645", "T2")
    prior = etree.parse(args.raw / src["PMC2777645"]["file"])
    assert "carboplatin, cisplatin" in text(
        prior.xpath("//table-wrap[@id='T2']/table-wrap-foot")
    )
    pooled = etree.parse(args.raw / src[grade]["file"])
    for report in src[grade]["component_reports"]:
        ref = pooled.xpath("//ref[label=$ref]", ref=report["reference"])
        assert report["pmid"] in text(ref)
    print("POG, Younger and previous platinum therapy table checks matched.")

if args.follow_up:
    from xml.etree import ElementTree

    receipts = list(src["PMC7757586"]["follow_up"])
    for report in src["PMC2987713"]["component_reports"]:
        receipts.extend(report["sources"])
    for rec in receipts:
        if rec["status"] == 200:
            b = (args.follow_up / rec["id"]).read_bytes()
            assert (
                len(b) == rec["bytes"]
                and hashlib.sha256(b).hexdigest() == rec["sha256"]
            )
    for report in src["PMC2987713"]["component_reports"]:
        record = ElementTree.parse(args.follow_up / ("pm" + report["reference"]))
        assert record.findtext(".//PMID") == report["pmid"]
        abstract = text(record.findall(".//AbstractText"))
        assert abstract and not rx.search(abstract)
    print("Follow-up source hashes and all three POG abstracts matched.")
