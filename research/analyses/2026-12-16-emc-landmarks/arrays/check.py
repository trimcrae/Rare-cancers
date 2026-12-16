"""Check the register and, with a cache path, the public files."""

import csv
import gzip
import hashlib
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent


def load(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8", newline="") as fd:
        return list(csv.DictReader(fd))


def profiles(raw):
    matrix = {}
    for base in sorted(raw.glob("mt[0-9][0-9][0-9][0-9]")):
        with gzip.open(base, "rt", encoding="latin-1") as data:
            for line in data:
                if line.startswith("!series_matrix_table_begin"):
                    break
            columns = next(data).strip().replace('"', "").split("\t")[1:]
            for c in columns:
                matrix[c] = {}
            for line in data:
                if line.startswith("!"):
                    break
                k, *values = line.strip().split("\t")
                for c, v in zip(columns, values, strict=True):
                    matrix[c][k] = v
    assert len(matrix) == 20
    ids = {}
    sets = []
    profiles = []
    fields = {}
    with gzip.open(raw / "soft", "rt", encoding="latin-1") as src:
        for line in src:
            line = line.rstrip("\r\n")
            if line.startswith("^"):
                typ, acc = line.split(" = ")
                fields = {}
                series = []
            elif line in ["!sample_table_begin", "!platform_table_begin"]:
                head = next(src).rstrip().split("\t")
                data = set()
                valid = set()
                n = missing = 0
                if typ == "^SAMPLE":
                    idx = head.index("VALUE")
                    assert head[0] == "ID_REF"
                else:
                    assert head[0] == "ID"
                for row in src:
                    if row.startswith("!"):
                        break
                    n += 1
                    if typ == "^SAMPLE":
                        values = row.rstrip("\r\n").split("\t")
                        if values[idx].lower() in ("", "null", "na", "nan"):
                            missing += 1
                        else:
                            assert math.isfinite(float(values[idx]))
                            valid.add(values[0])
                        if acc in matrix:
                            assert matrix[acc].pop(values[0]) == values[idx]
                        data.add(values[0])
                    else:
                        data.add(row.split("\t", 1)[0])
                assert n == len(data) == int(fields["data_row_count"])
                if typ == "^PLATFORM":
                    ids[acc] = data
                else:
                    p = fields["platform_id"]
                    assert data == ids[p]
                    assert fields["source_name_ch2"].startswith(("STT", "SX"))
                    assert (
                        "Log (base 2)" in fields["data_processing"]
                        and "Channel 2" in fields["data_processing"]
                    )
                    if p != "GPL3290":
                        assert not matrix[acc]
                    group = re.search(
                        r"-(SS|LEIO|DFSP|GIST|MFH|MYXOID CHONDROSARCOMA)",
                        fields["title"].upper(),
                    )[1]
                    assert "GSE4303" in series
                    if group.startswith("MYX"):
                        sets.append(valid)
                    profiles.append(
                        {
                            "gsm": acc,
                            "title_group": group,
                            "platform": p,
                            "channel1": re.split("[ -]", fields["source_name_ch1"])[0],
                            "rows": str(n),
                            "missing_value": str(missing),
                            "other_series": " ".join(sorted(set(series) - {"GSE4303"})),
                        }
                    )
            elif " = " in line and line.startswith(("!Sample_", "!Platform_")):
                field, value = line.split(" = ", 1)
                name = field.split("_", 1)[1]
                fields[name] = value
                if name == "series_id":
                    series.append(value)
    assert len(set.intersection(*sets)) == 18203 and len(set.union(*sets)) == 42856
    return profiles


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def verify(raw):
    m = json.loads((HERE / "sources.json").read_text())
    for name, r in m["items"].items():
        if digest := r.get("sha256"):
            with (raw / name).open("rb") as file:
                h = hashlib.sha256()
                for buf in iter(lambda: file.read(1024 * 1024), b""):
                    h.update(buf)
                assert h.hexdigest() == digest, name
    assert profiles(raw) == load("profiles")

    def doc(k):
        return ET.parse(raw / k)

    def js(k):
        return json.loads((raw / k).read_text())

    a = doc("PMC2517661")
    assert (
        len(a.findall(".//fig")),
        len(a.findall(".//table-wrap")),
        len(a.findall(".//ref")),
    ) == (1, 2, 67)
    assert not a.findall(".//supplementary-material")
    assert len(doc("list").findall(".//{*}Key")) == 5
    tabs = a.findall(".//table-wrap")
    assert [norm(t) for t in tabs[0].iter("td")] == [
        "<10",
        "35",
        "17",
        "50",
        "10–40",
        "40",
        "33",
        "50",
        ">40",
        "25",
        "50",
        "0",
    ]
    assert [
        float(norm(t).replace("−", "-")) for t in list(tabs[1].iter("td"))[1::2]
    ] == [3.7, 3.8, 3.2, 2.5, 2.4, 2.3, 2.3, 2.1, -2.2, -2.3, -2.4, -2.4, -2.5, -2.8]
    pub = {}
    for f in ["pub", "trail", "koyama"]:
        for x in doc(f).findall("PubmedArticle"):
            z = {
                r.get("IdType"): norm(r)
                for r in x.findall("./PubmedData/ArticleIdList/ArticleId")
            }
            pub[z["pubmed"]] = x
            assert z.get("doi", "").lower() == m["identifiers"][z["pubmed"]]["doi"]
    seen = []
    for ref in a.findall(".//ref"):
        if i := norm(ref.find('.//pub-id[@pub-id-type="pmid"]')):
            assert (
                norm(ref.find('.//pub-id[@pub-id-type="doi"]')).lower()
                == m["identifiers"][i]["doi"]
            )
            seen.append(i)
    assert len(seen) == 64
    for i in ["18725985", "15920699", "18951519", "42465974"]:
        assert not pub[i].findall('.//CommentsCorrections[@RefType="ErratumIn"]')
    for x in "abcode":
        assert js("corr" + x)["message"]["total-results"] == 0

    def terms(node, phrases):
        for word in phrases:
            assert word in norm(node), word

    terms(
        a.getroot(),
        [
            "42000",
            "Eighty-six",
            "0.25%",
            "PPARGC1A",
            "67.9%",
            "53.9%",
            "67.6%",
            "336 days",
        ],
    )
    terms(
        pub["15920699"],
        [
            "ten EMCs and 26",
            "42,000",
            "86 genes",
            "0.25%",
            "17 of 22",
            "most EMCs",
            "PPARGC1A",
        ],
    )
    terms(pub["15939925"], ["336 and 168 days", "200 to 800 mg BID"])
    terms(
        doc("source").getroot(),
        ["67.9% of tumour cells", "10 μg ml−2", "53.9 and 67.6%"],
    )
    terms(
        doc("PMC13374579").getroot(),
        ["Subramanian et al. (2005)", "are unavailable for reanalysis"],
    )
    terms(
        doc("PMC2779719").getroot(),
        ["inhibitors such as thiazolidinediones", "12729668"],
    )
    terms(pub["12729668"], ["selective PPARgamma agonists", "PPAR agonist activities"])
    terms(
        doc("PMC5400622").getroot(),
        ["agonist for PPAR-gamma", "stable metastatic EMC for 13 months"],
    )
    genes = [
        norm(row.findall("td")[3])
        for row in doc("PMC4429309").findall(".//table-wrap")[1].findall(".//tr")
        if len(row.findall("td")) >= 4
    ]
    assert len(set(genes)) == 20 and "PPARG" in genes
    assert js("elink")["linksets"][0]["linksetdbs"][0]["links"] == ["200004303"]
    g = js("gds")["result"]["200004303"]
    assert (
        g["pubmedids"] == ["15920699"]
        and g["n_samples"] == 36
        and g["accession"] == "GSE4303"
    )
    assert "Public on Mar 15 2006" in (raw / "gsemeta").read_text()
    rows = load("profiles")
    assert {r["gsm"] for r in rows} == {s["accession"] for s in g["samples"]}
    for k in ["3443", "3930", "4001", "4305"]:
        listed = set(
            re.findall("!Series_sample_id = (GSM[0-9]+)", (raw / ("g" + k)).read_text())
        )
        assert {r["gsm"] for r in rows if r["gsm"] in listed} == {
            r["gsm"] for r in rows if "GSE" + k in r["other_series"]
        }
    for name, n in [("a", 31), ("b", 11), ("e", 75)]:
        assert len(js("cite" + name)["linksets"][0]["linksetdbs"][0]["links"]) == n
    assert "linksetdbs" not in js("cited")["linksets"][0]
    linked = load("drilon")
    assert len(linked) == 68 and {r["pmid"] for r in linked} <= set(
        js("citee")["linksets"][0]["linksetdbs"][0]["links"]
    )
    hits = [
        r["pmid"]
        for r in linked
        if re.search(
            "thiazolidin|arylmandelic|pioglitazone",
            (raw / r["file"]).read_text(),
            re.IGNORECASE,
        )
    ]
    assert hits == ["28423517"]


def check():
    rows = load("profiles")
    assert len({p["gsm"] for p in rows}) == len(rows) == 36
    assert Counter(r["title_group"] for r in rows) == {
        "MYXOID CHONDROSARCOMA": 10,
        "DFSP": 8,
        "SS": 5,
        "LEIO": 4,
        "MFH": 4,
        "GIST": 5,
    }
    assert Counter(r["channel1"] for r in rows) == {"CRH": 21, "CRG": 10, "UHR": 5}
    emc = [r for r in rows if r["title_group"].startswith("MYX")]
    assert all(
        r["platform"] == "GPL3290" and r["channel1"] == "CRH" and not r["other_series"]
        for r in emc
    )
    assert sum(r["platform"] == "GPL3290" for r in rows) == 16
    assert len({r["platform"] for r in rows}) == 7
    assert sum(int(r["rows"]) for r in rows) == 1556736
    assert sum(int(r["missing_value"]) for r in rows) == 206134
    assert sum(int(r["rows"]) - int(r["missing_value"]) for r in emc) == 332779
    assert sum(bool(r["other_series"]) for r in rows) == 24
    assert Counter(x for r in rows for x in r["other_series"].split()) == {
        "GSE3443": 4,
        "GSE3930": 11,
        "GSE4001": 5,
        "GSE4305": 16,
    }
    counts = [[7, 1, 1], [8, 2, 1], [5, 3, 0]]
    total = [sum(x) for x in zip(*counts)]
    assert total == [20, 6, 2]
    assert [[round(100 * v / n) for v, n in zip(row, total)] for row in counts] == [
        [35, 17, 50],
        [40, 33, 50],
        [25, 50, 0],
    ]
    assert round(100 * (1 - sum(counts[0]) / sum(total)), 1) == 67.9
    assert round(1700 / 22, 1) == 77.3
    findings = load("checks")
    assert [r["id"] for r in findings] == [f"arrays-{n:02}" for n in range(1, 22)]
    assert [r["root"] for r in findings if r["status"] == "conflict_as_printed"] == [
        "arrays-access",
        "arrays-direction",
    ]
    assert len(load("passages")) == 13 and len(load("coverage")) == 20
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print(
        "Verified 36 profiles and 21 checks"
        + (" with source replay" if len(sys.argv) > 1 else " offline")
    )


if __name__ == "__main__":
    check()
