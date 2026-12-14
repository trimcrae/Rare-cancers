import csv
import hashlib
import json
import re
import sys
from pathlib import Path


def tx(x):
    return " ".join(" ".join(x.itertext()).split()) if x is not None else ""


def parse(root, k):
    from lxml import etree, html

    if (root / k).exists():
        a = etree.fromstring((root / k).read_bytes())
        refs = tx(a.find("back/ref-list"))
        title = tx(a.find("front/article-meta/title-group/article-title"))
        fmt = "xml"
        for x in a.xpath("//ref-list"):
            x.getparent().remove(x)
        p = " ".join(tx(x) for x in a.xpath("//body|//abstract|//floats-group"))

    else:
        fmt = "html"
        d = html.fromstring((root / (k + "h")).read_bytes())
        if not d.xpath("//article"):
            ax = etree.parse(str(root / "additional"))
            b = next(
                z for z in ax.xpath("//article") if z.findtext(".//article-id") == k
            )
            return (
                "abstract",
                tx(b.find(".//article-title")),
                tx(b.find(".//abstract")),
                "",
            )
        a = d.xpath("//article")[0]
        title = tx(a.find(".//h1"))
        rs = a.xpath('.//section[contains(@class,"ref-list")]')
        refs = " ".join(tx(x) for x in rs)
        for x in rs:
            x.getparent().remove(x)
        p = tx(a)
    return fmt, title, p, refs


here = Path(__file__).resolve().parent


def records(root):
    def read(k):
        return json.loads((root / k).read_bytes())

    def ids(i):
        q = read("test" + str(i))["esearchresult"]
        assert len(q["idlist"]) == int(q["count"])
        return set(q["idlist"])

    keys = ids(2) - ids(1) - ids(3)
    for k in sorted(keys):
        pm = "PMC" + k
        fmt, _title, p, r = parse(root, pm)
        near = r"(?:(?:extra.?osseous|extra.?skeletal|soft.?tissue|myxoid).{0,45}chondrosarcoma|chondrosarcoma.{0,45}(?:myxoid|extra.?osseous|extra.?skeletal|soft.?tissue))"
        alias = r"\b(?:e[sx]?mc|esmx?c|emcs|NR4A3|CHN|TEC)\b|TAF15.{0,10}TEC|EWS(R1)?.{0,7}TEC|myxo.?chondro.?sarcoma|chordoid sarcoma|NOR1|NR4A[- ]?3"
        drug = r"(?:(?:myxoid|chondrosarcoma).{0,55}(?:votrient|pazopanib)|(?:votrient|pazopanib).{0,55}(?:myxoid|chondrosarcoma))"
        label = r"extra.?skeletal myxoid (?:chondrosarcomas?|CS\b)|chondrosarcoma extraskeletal myxoid|chordoid type"
        flags = "".join(
            str(int(any(re.search(pattern, t, re.IGNORECASE) for t in [p, r])))
            for pattern in [near, alias, drug, label]
        )
        if pm in ["PMC10046205", "PMC10772240"]:
            assert "PMC7674086" in r
        if pm == "PMC7409290":
            assert "NCT00112463" in p
        yield [
            pm,
            fmt,
            flags,
            notes.get(
                pm,
                "abstract only"
                if fmt == "abstract"
                else "no specific label identified",
            ),
        ]
    t = read("study")
    a = t["protocolSection"]
    assert a["designModule"]["enrollmentInfo"] == {"count": 40, "type": "ACTUAL"}
    assert (
        "Extraskeletal (myxoid) chondrosarcoma"
        in a["eligibilityModule"]["eligibilityCriteria"]
    )
    assert a["statusModule"]["resultsFirstPostDateStruct"]["date"] == "2017-05-12"
    b = t["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][0]
    assert (
        b["denoms"][0]["counts"][0]["value"] == "35"
        and b["classes"][0]["categories"][0]["measurements"][0]["value"] == "2"
    )
    assert not re.search(
        "chondrosarcoma|myxoid|histolog", str(t["resultsSection"]), re.IGNORECASE
    )
    assert read("alt")["esearchresult"]["count"] == "22"


notes = {
    "PMC10046205": "IMMUNOSARC summary",
    "PMC10772240": "IMMUNOSARC summary",
    "PMC11534274": "ARST0332 diagnosis footnote",
    "PMC12558941": "guidance table",
    "PMC8107546": "lung surgery discussion",
    "PMC6792219": "diagnostic comparison",
    "PMC5098123": "molecular background",
    "PMC7059546": "molecular background",
    "PMC7409290": "romidepsin trial citation",
    "PMC8390845": "breast differential",
    "PMC11640243": "extraskeletal exclusions",
    "PMC11171855": "myxoid variant under bone tumors",
    "PMC8685273": "myxoid variant under bone tumors",
    "PMC13653467": "unspecified myxoid soft tissue sarcoma",
    "PMC9235431": "abstract plus publisher article on dedifferentiated disease",
}
src = here / "sources.json"
ledger = here / "screen.csv"
if len(sys.argv) > 1:
    root = Path(sys.argv[1])
    rows = list(records(root))
    if "--build" in sys.argv:
        src.write_text(
            json.dumps(
                {
                    p.stem: json.loads(p.read_bytes())
                    for p in sorted(root.glob("*.meta"))
                },
                indent=2,
            )
            + "\n"
        )
        with ledger.open("w") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["pmcid", "pmc_format", "screen_flags", "assessment"])
            w.writerows(rows)
    assert rows == list(csv.reader(ledger.open()))[1:]
    for k, item in json.loads(src.read_text()).items():
        if "sha256" in item:
            assert (
                hashlib.sha256((root / k).read_bytes()).hexdigest() == item["sha256"]
            ), k
rows = list(csv.reader(ledger.open()))[1:]
assert len(rows) == len({r[0] for r in rows}) == 161
print([sum(r[1] == fmt for r in rows) for fmt in ["xml", "html", "abstract"]])
print([sum(r[2][j] == "1" for r in rows) for j in range(4)])
print([r[0] for r in rows if r[2][3] == "1"])
assert [sum(r[1] == fmt for r in rows) for fmt in ["xml", "html", "abstract"]] == [
    140,
    14,
    7,
]
assert [sum(r[2][j] == "1" for r in rows) for j in range(4)] == [33, 3, 10, 8]
assert {r[0] for r in rows if r[2][3] == "1"} == set(list(notes)[:8])
assert all(r[0] in json.loads(src.read_text()) for r in rows)
