"""Recheck reported aggregate counts and optionally replay against cached public documents."""

import csv
import hashlib
import json
import sys
from math import comb
from pathlib import Path
from statistics import mean, median
from xml.etree import ElementTree as ET


def p(a, b, c, d):
    n = a + b + c + d
    k = a + c
    g = a + b
    masses = {x: comb(k, x) * comb(n - k, g - x) for x in range(g + 1)}
    return sum(v for v in masses.values() if v <= masses[a]) / comb(n, g)


def analyze(data):
    out = {}
    for name, rs in [
        ("Total", data),
        ("EWSR1", data[:16]),
        ("Other", data[16:]),
        ("TAF15", data[16:23]),
        ("Named variants", data[16:24]),
        ("TCF12", data[23:24]),
        ("No partner", data[24:]),
    ]:
        m = [int(r[6]) for r in rs]
        age = [int(r[1].split("/")[0]) for r in rs]
        sz = [float(r[3]) for r in rs]
        fu = [int(r[-1]) for r in rs]
        surv = [int(r[-1]) for r in rs if r[-2] in ("NED", "AWD")]
        e = [int(r[-1]) for r in rs if r[-2] == "AWD"]
        out[name] = dict(
            group=name,
            n=len(rs),
            male=sum(r[1][-1] == "M" for r in rs),
            median_age=median(age),
            thigh=sum(r[2] == "thigh" for r in rs),
            mean_size=round(mean(sz), 3),
            median_size=median(sz),
            low=sum(r[4] == "low" for r in rs),
            minimal=sum(r[5] == "minimal" for r in rs),
            rhabdoid=sum("⊕" in r[5] for r in rs),
            necrosis=sum("*" in r[0] for r in rs),
            ini1=sum("#" in r[0] for r in rs),
            mitosis_mean=round(mean(m), 3),
            maximum=max(m),
            above4=sum(x > 4 for x in m),
            ge4=sum(x >= 4 for x in m),
            lr=sum("LR" in r[-3] for r in rs),
            dr=sum("DR" in r[-3] for r in rs),
            **{k: sum(r[-2] == k for r in rs) for k in ["NED", "AWD", "DOD", "DUK"]},
            mean_followup=round(mean(fu), 3),
            median_followup=median(fu),
            survivor_mean=round(mean(surv), 3),
            awd_mean=round(mean(e), 3) if e else "NA",
        )
    return out


here = Path(__file__).resolve().parent


def read(name):
    with (here / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def norm(e):
    return " ".join("".join(e.itertext()).split())


def table(e, n=0):
    return [[norm(t) for t in row] for row in list(e.iter("table-wrap"))[n].iter("tr")]


def run(raw):
    checks = read("checks")
    assert [r["id"] for r in checks] == [f"reviewfig-{i:02d}" for i in range(1, 73)]
    assert all(
        len(r) == 10 and all(r.values()) and r["root"].startswith("reviewfig-")
        for r in checks
    )
    assert {r["record"] for r in read("coverage")} == {
        r["report"].upper() for r in checks
    }
    assert len(read("coverage")) == 40
    assert len(read("passages")) == 51
    assert len(read("references")) == 108 and len(read("more_edges")) == 52
    links = read("citations")
    assert len(links) == 261 and len({r["record"] for r in links}) == 102
    groups = {r["group"]: r for r in read("groups")}
    for k in [
        "n",
        "male",
        "thigh",
        "low",
        "minimal",
        "rhabdoid",
        "necrosis",
        "ini1",
        "above4",
        "ge4",
        "lr",
        "dr",
        "NED",
        "AWD",
        "DOD",
        "DUK",
    ]:
        assert int(groups["Total"][k]) == sum(
            int(groups[v][k]) for v in ["EWSR1", "Other"]
        )
        assert int(groups["Other"][k]) == sum(
            int(groups[v][k]) for v in ["TAF15", "TCF12", "No partner"]
        )
    assert sum([36, 21, 53, 75, 36, 15, 15, 17, 71, 76]) == 415
    assert sum([4.5, 5, 3.5, 3.5, 10, 4, 5, 12, 15, 4.5]) == 67
    assert mean([8.1, 10, 15, 1]) == 8.525 and median([12, 6, 6, 220]) == 9
    assert round(14 / 15 * 100, 1) == 93.3 and 14 / 16 == 0.875
    assert 45 / 5 == 9 and 30 * (1 + 15 / 4) == 142.5 and 50 * 100 / 200 == 25
    assert round(p(3, 4, 1, 15), 4) == 0.0672
    assert round(p(3, 4, 2, 14), 4) == 0.1421
    print(
        "72 checks, 40 coverage rows, 51 passage assessments and aggregate arithmetic verified"
    )
    if not raw:
        return
    book = json.loads((here / "sources.json").read_text())["items"]
    for key, v in book.items():
        if "sha256" in v:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == v["sha256"]
            ), key

    def xml(k):
        return ET.parse(raw / k)

    for k in ["up34", "agup", "updates", "updPMC4587080", "vupd"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
    for k, f, t, n in [
        ("PMC3371325", 6, 4, 43),
        ("PMC4587080", 2, 0, 22),
        ("PMC8387072", 2, 0, 16),
        ("PMC4015728", 3, 1, 27),
        ("PMC12504171", 4, 4, 142),
    ]:
        e = xml(k)
        assert [len(list(e.iter(z))) for z in ["fig", "table-wrap", "ref"]] == [f, t, n]
        if f == 2:
            assert not list(e.iter("supplementary-material"))
    for k in ["pdfPMC3371325", "pdfPMC4587080", "pdf", "vpdf"]:
        assert (raw / k).read_bytes().startswith(b"%PDF")
    v = norm(xml("PMC8387072").find(".//body"))
    assert "fifth report" in v and "each had two cases of vulvar EMC" in v
    assert "at the inked surgical resection surface" in v and "ESWR1-NR4A3" in v
    fl = xml("PMC3371325")
    rows = [r for r in table(fl, 1) if r[0].isdigit()]
    assert len(rows) == 15
    assert [i for i, r in enumerate(rows) if "Vulva" in r[2]] == [2, 3]
    assert [r[2].split("/")[0] for r in rows[10:]] == [
        "Thigh",
        "Thigh",
        "Shoulder",
        "Paravertebral",
        "Ankle",
    ]
    assert sum(float(r[3]) for r in rows[:10]) == 67
    assert sum(int(r[1].split("/")[1].split()[0]) for r in rows[:10]) == 415
    for r in table(fl, 3):
        if r[0] in ["3", "4"]:
            assert r[2] == "−"
    assert "TCF12 and TGF" in norm(fl.find(".//body"))
    assert "TFG is a novel fusion partner" in norm(list(fl.iter("ref"))[21])
    assert "does not respond to chemotherapy" in norm(xml("PMC4587080").find(".//body"))

    def abstract(k, pm):
        return next(
            norm(r.find(".//Abstract"))
            for r in xml(k).iter("PubmedArticle")
            if r.findtext(".//PMID") == pm
        )

    assert "one partial, one complete" in abstract("pmrefPMC4587080", "11153986")
    assert "88% at 10 years" in abstract("agpmrefs", "12599237")
    ag = xml("PMC4015728")
    assert "69% at 10 years" in norm(ag.find(".//body"))
    data = table(ag)[2:]
    assert len(data) == 26 and all(len(row) == 16 for row in data)
    for k, z in analyze(data).items():
        assert {a: str(b) for a, b in z.items()} == groups[k], k
    assert sum("#" in r[0] and "⊕" in r[5] for r in data) == 3
    assert (
        sum(
            r[4] == "low" and r[5] in ["minimal", "mild"] and int(r[6]) <= 1
            for r in data[:16]
        )
        == 11
    )
    assert sum(bool(r[11]) for r in data) == 3 and sum(bool(r[12]) for r in data) == 2
    assert len([r for r in data if r[-3]]) == 12
    assert [r[-1] for r in data[:16] if r[4] != "low" and r[-2] == "AWD"] == ["66"]
    assert mean([float(r[3]) for r in data if r[2] != "lung"]) == 11.144
    rv = xml("PMC12504171")
    sec = rv.find('.//sec[@id="Sec7"]')
    copies = [
        norm(t)
        .split("describes the patient,")[1]
        .split(" Moreover,")[0]
        .replace("–", "-")
        for t in sec.findall("p")[3:5]
    ]
    assert len(set(copies)) == 1 and len(copies[0]) == 2783
    assert "requires fresh or frozen tissue" in norm(rv.find(".//body"))
    assert "right ankle joint" in abstract("refs100", "35494187")
    assert "15 (83%) of the 18 cases" in abstract("pmrefPMC4587080", "11679947")
    for r in read("passages"):
        e = xml(r["citing"])
        t = r["reference"]
        assert e.find(f'.//ref[@id="{t}"]') is not None
        assert sum(t in v.get("rid", "").split() for v in e.iter("xref")) == int(
            r["explicit_xrefs"]
        )
    print(
        "Public receipts, article structures, case allocations, survival comparator, Agaram table, duplicated text and citation pointers verified"
    )


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
