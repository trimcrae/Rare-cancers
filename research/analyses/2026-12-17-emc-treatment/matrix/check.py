"""Replay the Aigner evidence record, optionally against a local receipt directory."""

import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent


def rows(name):
    with (BASE / (name + ".csv")).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def text(node):
    return " ".join("".join(node.itertext()).split())


def audit_scores(regions):
    # Order follows Table 2. Index zero is the HE column.
    assert len(regions) == 15
    lesions = set(map(str, range(1, 15)))
    assert set(regions) == (lesions - {"5"}) | {"5m", "5c"}

    def find(column, test):
        return {k for k, r in regions.items() if test(r[column])}

    def positive(column):
        return {
            k[:1] if k in ("5m", "5c") else k for k in find(column, lambda v: v != "0")
        }

    assert find(0, lambda v: v == "3") == {"5c"}
    assert find(1, lambda v: v == "2") == set("12367")
    assert find(1, lambda v: v == "F2") == {"4"}
    assert find(1, lambda v: v == "2–3") == {"10"}
    assert find(1, lambda v: v == "3") == {"5c"}
    assert find(1, lambda v: v == "1–2") == {"14"}
    assert find(2, lambda v: v.startswith("f")) == set("1467")
    assert find(2, lambda v: v == "3") == {"5c"}
    assert positive(2) == set("14567")
    assert find(3, lambda v: "2" in v) == {"3", "5c"}
    assert all(positive(i) == lesions for i in (4, 6, 7))
    assert [regions[k][4:8] for k in ("5m", "5c")] == [
        ["1–3", "0", "2", "it"],
        ["1", "3", "1–2", "pc"],
    ]
    assert regions["2"][7] == "F2" and regions["11"][7] == "0–2"
    assert positive(5) == {"5", "11"} and positive(8) == set()
    assert lesions - positive(9) == {"4", "9", "10", "12"}
    assert len(find(9, lambda v: v.startswith("ff"))) == 3
    assert regions["5c"][9] == "3" and regions["5m"][9] == "f2"


def replay(root, sources, passages):
    from lxml import etree, html

    def page(name):
        return html.fromstring(
            (root / name).read_bytes(), parser=html.HTMLParser(encoding="utf-8")
        )

    def obj(name):
        return json.loads((root / name).read_text())

    def pdf(name):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(root / name), "-"], text=True
        )

    for key, meta in sources.items():
        if "sha256" in meta:
            assert (
                hashlib.sha256((root / key).read_bytes()).hexdigest() == meta["sha256"]
            ), key
    assert len(page("t1").xpath("//tr")) == 9
    display = [[text(q) for q in r] for r in page("t2").xpath("//tr")]
    assert display[0][1:] == [
        "HE-chondroid",
        "GAGs",
        "Agg",
        "Col",
        "Col I",
        "Col II",
        "Col III",
        "Col VI",
        "Col X",
        "S-100",
    ]
    assert display[5][1:] == ["—"] * 10
    regions = {
        {"Nonchondroid areas": "5m", "Chondroid areas": "5c"}.get(k, k): v
        for k, *v in display[1:]
        if k != "5a"
    }
    audit_scores(regions)
    page1 = page("font").xpath("//article")[0]
    assert "supplement" not in text(page1).lower()
    for q in (
        "10/14",
        "4/14",
        "9/14",
        "5/14",
        "specimen 12",
        "Figure 1e",
        "mesenchymal cells45",
    ):
        assert q in text(page1), q
    for s in (pdf("fonp"), text(page("fig1")), text(page1)):
        assert "(b, Masson" in s and "(b, toluidine" in s
    assert "(e, Masson" in text(page("fig2"))
    assert len(page1.xpath('.//p[starts-with(@id,"ref")]')) == 47
    assert obj("corr")["esearchresult"]["idlist"] == ["14657948"]
    assert obj("noticeA")["message"]["total-results"] == 0
    pm = etree.parse(root / "lens").xpath(
        '//PubmedArticle[MedlineCitation/PMID="14657948"]'
    )
    assert len(pm) == 1 and not pm[0].xpath(".//CommentsCorrections")
    assert len(obj("elens")["message"]["reference"]) == 47
    assert "fibronectin" in obj("elens")["message"]["reference"][44]["article-title"]
    abstract = etree.parse(root / "refp").xpath(
        '//PubmedArticle[MedlineCitation/PMID="11817586"]//Abstract'
    )
    assert "bovine" in text(abstract[0])
    refs = obj("elens")["message"]["reference"]
    assert int(refs[1]["year"]) == 1972
    assert "extraskeletal myxoid" in refs[1]["article-title"].lower()
    assert min(int(v["year"]) for v in refs[8:16]) == 1976
    assert max(int(v["year"]) for v in refs[8:16]) == 2000
    for pmid in ("11737310", "11679947"):
        node = etree.parse(root / "refp").xpath(
            "//PubmedArticle[MedlineCitation/PMID=$p]//Abstract", p=pmid
        )
        assert "S100 (50%)" in text(node[0]).replace("S-100 protein", "S100")
    prior = pdf("olivp")
    assert (
        "Fifteen cases from" in prior and "Vimentin was expressed in 16 cases" in prior
    )
    for marker, positives in (("Vimentin", 16), ("S-100", 3)):
        line = next(
            line
            for line in prior.splitlines()
            if line.strip().startswith(marker) and "⫹" in line
        )
        assert line.count("⫹") == positives
        assert line.count("⫺") == 18 - positives
    assert len(obj("fallcr")["message"]["reference"]) == 32
    for s in [
        text(page("fall").xpath("//article")[0]),
        pdf("fallpdf"),
        json.dumps(obj("fallcr")["message"]["reference"]),
    ]:
        assert "aigner" not in s.lower() and "3800036" not in s
    assert len(obj("aC")["linksets"][0]["linksetdbs"][0]["links"]) == 23
    assert (
        len(obj("oac2")["results"]) == 65
        and len(obj("oc")) == len(obj("sem")["data"]) == 61
    )
    for row in passages:
        if " blocks " not in row["locator"]:
            continue
        f = row["file"]
        key, num = row["locator"].split(" blocks ")
        if f.startswith("PMC"):
            doc = etree.parse(root / f)
            blocks = doc.xpath("//body//p|//body//tr")
            path = ".//xref[@rid=$k]"
        else:
            doc = page(f)
            blocks = doc.xpath(
                "//article//p|//article//tr"
                if f.startswith("ht")
                else "//article//p[not(@id)]|//article//tr"
            )
            path = './/a[substring-after(@href, "#")=$k]'
        assert "aigner" in text(doc.xpath("//*[@id=$k]", k=key)[0]).lower()
        hits = [str(i) for i, v in enumerate(blocks, 1) if v.xpath(path, k=key)]
        assert ",".join(hits) == num, f
        if f == "htPMC2949372":
            assert "most do not express S-100" in text(blocks[26])
    assert "illustrative specimens [26]" in pdf("body45")
    assert "cartilaginous matrix, as observed in human" in pdf("body52")


def main():
    checks = rows("checks")
    assert [r["id"] for r in checks] == [f"MATRIX-{i:02d}" for i in range(1, 22)]
    assert all(
        all(r.values()) and r["report"] == "10.1038/modpathol.3800036" for r in checks
    )
    assert {q["id"] for q in checks if q["status"] == "conflict_as_printed"} == {
        "MATRIX-11",
        "MATRIX-18",
    }
    coverage = rows("coverage")
    assert {q["record"] for q in coverage} == {"PMID:14657948"}
    assert {q["area"] for q in coverage} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert [int(r["number"]) for r in rows("references")] == list(range(1, 48))
    assert [r["record"] for r in rows("exclusions")] == ["PMID:19543244"]
    passages = rows("passages")
    assert len(passages) == len({r["record"] for r in passages}) == 70
    assert Counter(k for q in passages for k in q["indexes"].split()) == {
        "OpenAlex": 65,
        "SemanticScholar": 61,
        "OpenCitations": 61,
        "PubMed": 23,
    }
    assert sum(" blocks " in r["locator"] for r in passages) == 18
    sources = json.loads((BASE / "sources.json").read_text())["items"]
    assert all(q.get("checked") and q.get("url") for q in sources.values())
    assert all(sources[r["file"]]["sha256"] for r in passages if r["file"])
    # Derived marker classifications. The split region changes one denominator.
    focal = {1, 4, 6, 7}
    any_signal = focal | {5}
    series = set(range(1, 15))
    assert (len(series - focal), len(series - any_signal)) == (10, 9)
    assert [round(100 * n / 14) for n in (10, 4, 9, 1)] == [71, 29, 64, 7]
    assert max(4, 5) < len(series) / 2 < min(9, 10)
    assert round(100 * 16 / 18) == 89
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]), sources, passages)
        print("Source hashes, scores, citation calls and captions checked")
    print(
        "21 checks, 47 references, 70 index records. Aggrecan absent in 10/14 outside cartilage or 9/14 across regions."
    )


if __name__ == "__main__":
    main()
