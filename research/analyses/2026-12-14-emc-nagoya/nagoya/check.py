"""Run offline, or pass a directory of captured responses for source replay."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile

from lxml import etree, html

base = Path(__file__).resolve().parent
raw = Path(sys.argv[1]) if len(sys.argv) > 1 else None


def text(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(k):
    return json.loads((raw / k).read_text())


def xml(k):
    return etree.parse(raw / k)


def write(k, v):
    (base / k).write_text(json.dumps(v, indent=1, sort_keys=True) + "\n")


def generate():
    aiba = xml("PMC8284672")
    authors = {
        (text(e.find("surname")), text(e.find("given-names")))
        for e in aiba.xpath('//front//contrib[@contrib-type="author"]/name')
    }
    assert len(authors) == 12
    queries = {f"q{i}": read(f"q{i}")["esearchresult"]["idlist"] for i in range(10)}
    for i in range(4):
        v = read("ep" + str(i))
        assert len(v["resultList"]["result"]) == v["hitCount"]
        queries[f"ep{i}"] = [
            r["id"] for r in v["resultList"]["result"] if r["id"].isdigit()
        ]
    queries["refs"] = ["24630810", "26970174", "28559816"]
    articles = {
        a.findtext("./MedlineCitation/PMID"): a
        for k in ("a0", "a85", "ext0", "ext1")
        for a in xml(k).findall("PubmedArticle")
    }
    assert set(articles) == set().union(*queries.values())
    pattern = r"(?i)myxoid chondrosarcoma|extra[ -]?(?:skeletal|osseous) chondrosarcoma|NR4A3|\bexCS\b|\bEMC\b"
    rows = []
    for p, a in sorted(articles.items()):
        title = text(a.find(".//ArticleTitle"))
        aff = " ".join(text(e) for e in a.findall(".//Affiliation"))
        names = {
            (text(e.find("LastName")), text(e.find("ForeName")))
            for e in a.findall(".//Author")
        }
        k = a.findtext('./PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]', "")
        b = ""
        if k:
            if (raw / k).exists():
                el = xml(k).xpath("//body//*[self::p or self::table-wrap]")
            else:
                k += "html"
                el = html.parse(raw / k).xpath("//article//*[self::p or self::table]")
            b = " ".join(text(e) for e in el)
            assert b, p
        rows.append(
            {
                "pmid": p,
                "via": " ".join(q for q, v in queries.items() if p in v),
                "shared_names": str(len(names & authors)),
                "nagoya_city": str(int("nagoya city" in aff.lower())),
                "title_abstract_match": str(
                    int(
                        bool(
                            re.search(
                                pattern, title + " " + text(a.find(".//Abstract"))
                            )
                        )
                    )
                ),
                "pmc_source": k,
                "text_match": str(int(bool(re.search(pattern, b)))) if k else "",
                "title": title,
            }
        )
    return rows


def check_tables():
    a = xml("PMC8590959")
    assert all(
        x in text(a.find(".//body"))
        for x in [
            "2008–2018",
            "nine hospitals",
            "All patients underwent metastasectomy and/or RFA",
            "4 extra-skeletal chondrosarcoma",
            "65 men and 27 women",
        ]
    )
    with ZipFile(raw / "ccat1") as z:
        strings = etree.fromstring(z.read("xl/sharedStrings.xml"))
        cells = etree.fromstring(z.read("xl/worksheets/sheet1.xml"))
        rows = {
            r.get("r"): [
                text(strings[int(text(c))]) if c.get("t") == "s" else text(c) for c in r
            ]
            for r in cells.xpath('//*[local-name()="row"]')
        }
        subtypes = [r for r in rows.values() if len(r) >= 2 and r[1].isdigit()]
        assert len(subtypes) == 54 and sum(int(r[1]) for r in subtypes) == 1761
        assert [r[:2] for r in subtypes if "Ewing" in r[0]] == [
            ["Ewing sarcoma of soft tissue", "38"]
        ]
        assert rows["37"][:2] == ["Myxoid/Round-cell liposarcoma", "58"]
        assert rows["20"][:2] == ["Extraskeletal myxoid chondrosarcoma", "4"]
    tables = xml("PMC10859616").xpath("//table-wrap")
    for t, drug, n in zip(
        tables[:3], ["trabectedin", "eribulin", "pazopanib"], [19, 47, 48], strict=True
    ):
        assert "Response to " + drug in text(t)
        assert (
            "Other sarcoma" + str(n) in text(t)
            and "chondrosarcoma" not in text(t).lower()
        )
    with ZipFile(raw / "ccat7") as z:
        t = text(etree.fromstring(z.read("word/document.xml")))
        assert "Other sarcoma99" in t and "chondrosarcoma" not in t.lower()
    f = [
        [text(c) for c in r]
        for r in xml("PMC5893521").xpath("//table//tr")
        if "myxoid" in text(r)
    ]
    assert len(f) == 1 and f[0][7:] == [
        "6",
        "Same as pre-radiation biopsy",
        "Yes",
        "",
        "36",
        "36",
        "Alive",
    ]


def extract():
    rows = []
    xml_data = xml("PMC10859616")
    prose = text(xml_data.find(".//body"))
    assert (
        "Two patients with a desmoplastic, small‐round‐cell tumor and one patient with sarcoma not otherwise specified achieved CR"
        in prose
    )
    assert "TRS was defined" in prose and "extraskeletal myxoid chondrosarcoma" in prose
    for t, drug in zip(
        xml_data.xpath("//table-wrap")[:3],
        ["trabectedin", "eribulin", "pazopanib"],
        strict=True,
    ):
        for row in t.xpath(".//tbody/tr"):
            histology = text(row[0]).replace("‐", "-")
            rows.append(
                dict(
                    zip(
                        COLS,
                        [drug, histology, *[text(c) for c in list(row)[1:7]]],
                        strict=True,
                    )
                )
            )
    return rows


COLS = ["drug", "histology", "n", "cr", "pr", "long_sd", "sd", "pd"]


def bounds(data):
    asps = "Alveolar soft part sarcoma"
    myx = "Myxoid/Round-cell liposarcoma"
    ewing = "Ewing sarcoma"
    sft = "Solitary fibrous tumor"
    syn = "Synovial sarcoma"
    trs = "Translocation-related sarcoma (TRS)"
    for drug, expected in zip(
        ["trabectedin", "eribulin", "pazopanib"],
        [[3, 0, 0, 0, 0, 3], [6, 0, 1, 1, 2, 2], [20, 2, 2, 3, 5, 8]],
        strict=True,
    ):
        tab = {
            r["histology"]: [int(r[c]) for c in COLS[2:]]
            for r in data
            if r["drug"] == drug
        }
        assert {h: v[0] - sum(v[1:]) for h, v in tab.items() if v[0] != sum(v[1:])} == (
            {"Non-liposarcoma": 1} if drug == "pazopanib" else {}
        )
        keys = list(tab)
        for group in [keys[: keys.index(trs)], [trs, "Non-TRS"]]:
            assert [sum(tab[h][i] for h in group) for i in range(6)] == tab["Total"]
        for names in ([asps, ewing, myx, sft, syn], [asps, sft, syn]):
            remain = [tab[trs][i] - sum(tab[h][i] for h in names) for i in range(6)]
            assert min(remain) >= 0
            if len(names) == 5:
                assert remain == expected
            other = tab["Other sarcoma"]
            caps = [min(x, y, 4) for x, y in zip(remain, other, strict=True)]
            if drug == "pazopanib":
                caps[1] = 0  # Results account for all complete responses.
            assert (
                min(4, sum(caps[1:3]))
                == {"trabectedin": (0, 1), "eribulin": (1, 4), "pazopanib": (2, 3)}[
                    drug
                ][len(names) == 3]
            )
            print(
                drug,
                len(names),
                "rows subtracted",
                remain,
                "EMC upper limits for CR + PR, disease control:",
                min(4, sum(caps[1:3])),
                min(4, sum(caps[1:4])),
            )


def main():
    if "--build" in sys.argv:
        write("sources.json", {f.stem: read(f.name) for f in raw.glob("*.meta")})
        with (base / "ccat.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(extract())
        rows = generate()
        with (base / "screen.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    with (base / "ccat.csv").open() as f:
        data = list(csv.DictReader(f))
    bounds(data)
    if raw:
        assert data == extract()
    rec = json.loads((base / "sources.json").read_text())
    with (base / "screen.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({r["pmid"] for r in rows}) == 180
    assert {r["pmid"] for r in rows if r["text_match"] == "1"} == {
        "34270626",
        "34785953",
        "35163019",
        "36636023",
        "38115234",
        "42204032",
        "29657999",
        "30621654",
        "40514656",
    }
    for i, n in enumerate([6, 8, 19, 35, 74, 17, 21, 0, 13, 23]):
        assert sum(f"q{i}" in r["via"].split() for r in rows) == n
    for r in rows:
        if r["pmc_source"]:
            assert rec[r["pmc_source"]]["status"] == 200
    for k, v in rec.items():
        assert v["url"].startswith("https://") and v["checked"][:10] == "2026-12-14"
        if "error" in v:
            continue
        assert v["status"] == 200 and len(v["sha256"]) == 64
        if raw:
            b = (raw / k).read_bytes()
            assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"]
    if raw:
        check_tables()
        assert rows == generate()
    print(
        "Nagoya OK",
        len(rows),
        "PubMed records,",
        sum(bool(r["pmc_source"]) for r in rows),
        "PMC texts,",
        len(rec),
        "receipts.",
        "Raw replay" if raw else "Offline",
    )


if __name__ == "__main__":
    main()
