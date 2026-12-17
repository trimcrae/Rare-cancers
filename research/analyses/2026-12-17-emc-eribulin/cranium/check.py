"""Check the comparisons offline and optionally compare with dated source files."""

import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from datetime import date
from math import comb
from pathlib import Path
from xml.etree import ElementTree as ET

D = Path(__file__).resolve().parent


def table(name):
    with (D / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def norm(s):
    return " ".join(s.split())


def txt(node):
    return norm("".join(node.itertext()))


def fisher(na, nb, xa, xb):
    # Two-sided conditional test using integer table weights.
    events = xa + xb
    weights = [
        comb(na, x) * comb(nb, events - x)
        for x in range(max(0, events - nb), min(events, na) + 1)
    ]
    obs = comb(na, xa) * comb(nb, xb)
    assert sum(weights) == comb(na + nb, events)
    return sum(w for w in weights if w <= obs) / sum(weights)


def verify():
    checks = table("checks")
    assert [c["id"] for c in checks] == [f"cranium-{i:02d}" for i in range(1, 41)]
    assert Counter(r["report"] for r in checks) == {
        "10.12998/wjcc.v10.i13.4301": 38,
        "10.3390/cancers12092703": 1,
        "10.1002/path.5737": 1,
    }
    assert [c["root"] for c in checks[31:33]] == ["drilon-local-rt"] * 2
    assert checks[-1]["root"] == "brenca-data"
    assert all(all(r.values()) for r in checks)
    coverage = table("coverage")
    for k in ["35665108", "34216030"]:
        assert {r["area"] for r in coverage if r["record"] == "PMID:" + k} == {
            "text",
            "figures",
            "tables",
            "supplements",
            "results",
            "linked sources",
        }
    assert len(table("passages")) == 4
    references = table("references")
    assert [r["ref"] for r in references] == list(map(str, range(1, 66)))
    assert Counter(r["evidence"] for r in references) == {
        "abstract": 44,
        "full text": 17,
        "index only": 3,
        "citation only": 1,
    }
    pairs = table("pairs")
    assert len(pairs) == 16 and {r["ref"] for r in pairs} == {
        "self",
        *map(str, range(6, 21)),
    }
    assert len({r["pmid"] for r in pairs}) == 16
    assert sorted(
        Counter(
            r["region"].replace("4th ", "").replace("lateral ", "") for r in pairs
        ).values()
    ) == [1, 1, 2, 2, 2, 2, 6]
    assert round(100 * 3 / 16, 1) == 18.8 and (6 + 2 + 2) / 16 == 0.625
    for key, keycounts in [
        (
            "t1",
            {
                "-": 8,
                "low": 4,
                "homogeneous low": 1,
                "high": 1,
                "mixed high": 1,
                "iso": 1,
            },
        ),
        ("t2", {"-": 8, "high": 4, "homogeneous high": 1, "heterogeneous high": 3}),
        ("enhancement", {"-": 6, "heterogeneous": 8, "homogeneous": 2}),
    ]:
        assert Counter(r[key] for r in pairs) == keycounts
    assert 45 / 15 == 3 and 5940 / 100 == 59.4
    assert 51 + 22 == 73 and round(100 * 22 / 73) == 30 and 18 + 9 == 27
    assert [round(100 * x / n, 1) for x, n in [(9, 22), (18, 51)]] == [40.9, 35.3]
    assert round((9 / 22 - 18 / 51) * 100, 1) == 5.6
    p = fisher(22, 51, 9, 18)
    assert round(p, 3) == 0.792
    assert 23 + 10 == 33 and 33 + 8 == 41
    print(
        f"Zhu paired profiles, all 65 citations and 40 checks verified. Drilon local recurrence Fisher P = {p:.6f}."
    )


def verify_raw(raw):
    receipts = json.loads((D / "sources.json").read_text())["items"]
    files = [(raw / key, r["sha256"]) for key, r in receipts.items() if "sha256" in r]
    for path, sha in files:
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sha, path

    def pdf(k):
        return norm(
            subprocess.check_output(
                ["pdftotext", "-layout", str(raw / k), "-"], text=True
            )
        )

    def xml(k):
        return ET.parse(raw / k)

    def js(k):
        return json.loads((raw / k).read_text())

    def cells(x, num):
        return [
            [txt(v) for v in r] for r in x.findall(f'.//table-wrap[@id="T{num}"]//tr')
        ]

    def issued(x, tag):
        dt = x.find(tag)
        return date(*(int(dt.findtext(k)) for k in ["year", "month", "day"]))

    z = xml("PMC9131214")
    assert (
        len(z.findall(".//fig")) == 3
        and len(z.findall(".//table-wrap")) == 2
        and not z.findall(".//supplementary-material")
    )
    pairs = table("pairs")
    first, second = cells(z, 1)[1:], cells(z, 2)[1:]
    assert len(first) == len(second) == 16
    for a, b, r in zip(first, second, pairs, strict=True):
        assert a[0] == b[0]
        assert (
            "[" + r["ref"] + "]" in b[0]
            if r["ref"] != "self"
            else b[0] == "Present case"
        )
        for value, code in zip(b[1:], ("t1", "t2", "enhancement"), strict=True):
            if value == "NA":
                assert r[code] == "-"
                continue
            v = (
                value.lower()
                .replace("hypointensity", "low")
                .replace("hyperintensity", "high")
            )
            assert all(word in v for word in r[code].split())
    records = {a.findtext(".//PMID"): a for a in xml("refs").findall("PubmedArticle")}
    for row, ref in zip(table("references"), z.findall(".//ref"), strict=True):
        assert row["ref"] == ref.get("id")[1:]
        pmid = ref.findtext('.//pub-id[@pub-id-type="pmid"]', "")
        assert row["pmid"] == pmid
        if not pmid:
            assert row["ref"] == "22"
            continue
        if row["evidence"] != "full text":
            assert (records[pmid].find(".//AbstractText") is not None) == (
                row["evidence"] == "abstract"
            )
    for pmid in ("35665108", "18951519", "32967265"):
        assert not records[pmid].findall(".//CommentsCorrections")
    for k in ("xup", "staccorr", "dricorr"):
        assert js(k)["message"]["total-results"] == 0
    submitted = issued(z, './/date[@date-type="received"]')
    assert submitted == date(2021, 12, 29)
    for key, age in [("PMC8426030", "27-year-old"), ("PMC8561226", "36-year-old")]:
        x = xml(key)
        assert issued(x, './/pub-date[@pub-type="epub"]') < submitted
        assert age in txt(x.find(".//abstract"))
    assert "disruption of the EWS gene locus" in txt(
        records["15581026"]
    ) and "NR4A3" not in txt(records["15581026"].find(".//Abstract"))
    assert "EWSR1-CREB1" in txt(xml("context").getroot())
    assert "5,940" in pdf("impdf")
    zp = pdf("zhupdf")
    for mark in [
        "87 patients",
        "anthracyclines such as doxorubicin, ifosfamide and gemcitabine",
        "postoperative radiotherapy should",
        "ESWR1",
        "Qin et al",
        "3.4",
    ]:
        assert mark in zp, mark
    esmo = pdf("helspdf1")
    assert "deep, > 5 cm lesions" in esmo and "Exceptions may be made" in esmo
    assert "corrections have been made under authorship" in pdf("helspdf0")
    assert "without all these high-risk features" in txt(xml("seom").getroot())
    for k, drug in [
        ("pubchemI", "alkylating agent"),
        ("pubchemG", "antimetabolite"),
        ("pubchemD", "anthracycline"),
    ]:
        assert drug in (raw / k).read_text()
    st = xml("PMC7563993")
    for parent, j in [(st, 52), (z, 55)]:
        assert (
            parent.findall(".//ref")[j - 1].findtext('.//pub-id[@pub-id-type="pmid"]')
            == "18951519"
        )
        assert "87 patients" in txt(
            parent.find(".//body")
        ) and "better local control" in txt(parent.find(".//body"))
    dr = xml("PMC2779719")
    assert "87 patients" in txt(dr.find(".//abstract"))
    assert "86 evaluable" in txt(dr.find(".//body"))
    drrows = cells(dr, 2)
    assert drrows[2][1:3] == ["Surgery Alone (n=51)", "Surgery + RT (n=22)"]
    assert drrows[3][:4] == ["Local", "35% (18)", "41% (9)", "37% (27)"]
    assert "73 unless otherwise specified" in txt(dr.find('.//fig[@id="F2"]'))
    assert "63% vs. 100%" in txt(xml("PMC7771031").getroot())
    cited = {r["report"] for r in table("passages")}
    assert {
        ("PMID:" + r["ids"]["pmid"].split("/")[-1])
        if "pmid" in r["ids"]
        else r["doi"].split("org/")[-1]
        for r in js("escites")["results"]
    } == cited
    assert "хряща [19]" in pdf("ru")
    assert "PRJNA692081" in (raw / "corr63html").read_text()
    assert "item/9167" in txt(xml("PMC6766969").find(".//body"))
    proj = xml("proj")
    assert proj.findtext(".//SECONDARY_ID") == "SRP301712"
    assert proj.findtext('.//XREF_LINK[DB="PUBMED"]/ID') == "31020999"
    with (raw / "ena").open() as f:
        run = list(csv.DictReader(f, delimiter="\t"))
    assert (
        len(run)
        == len({r["run_accession"] for r in run})
        == len({r["sample_accession"] for r in run})
        == 23
    )
    assert all(
        r["study_accession"] == "PRJNA692081" and r["library_strategy"] == "RNA-Seq"
        for r in run
    )
    print(len(files), "receipts checked, linked profiles and archive verified.")


if __name__ == "__main__":
    verify()
    if len(sys.argv) > 1:
        verify_raw(Path(sys.argv[1]))
