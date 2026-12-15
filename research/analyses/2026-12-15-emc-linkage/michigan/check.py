"""Audit the mixed-sarcoma table, citation screen and original sources."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def t(x):
    return " ".join(" ".join(x.itertext()).split())


def v_rows(x):
    out = []
    for i in [1, 2, 3]:
        rows = x.xpath(f'//table-wrap[@id="T{i}"]//tr')
        for p, row in enumerate(rows):
            if not row.xpath(".//xref"):
                continue
            ref = row.xpath(".//xref/@rid")[0][1:]
            start = t(row[2])
            n = int(start.split()[0])
            if ref == "37":
                assert start == "266 local and 71 advanced dediff CS"
                n += 71
            r = [row]
            for after in rows[p + 1 :]:
                if after.xpath(".//xref"):
                    break
                r.append(after)
            cells = [t(a) for rr in r for a in rr]
            # For subgroups take the overall count when listed in the main row.
            if i == 3 or ref in ("28", "30"):
                cs = n
            else:
                counts = re.findall(r"(\d+) CS", start) or re.findall(
                    r"(\d+) CS", " ".join(cells)
                )
                assert counts, ref
                cs = sum(map(int, counts))
            sd = [a for a in cells if re.match(r"^\d+ SD\b", a)]
            out.append(
                [
                    str(i),
                    ref,
                    t(row[0]).split()[0],
                    t(row[1]),
                    str(n),
                    str(cs),
                    str(int("at least" in start)),
                    sd[0].split()[0] if sd else "",
                ]
            )
    return out


def screen(raw):
    from lxml import etree, html

    def obj(f):
        return json.loads((raw / f).read_bytes())

    pmcs = {p["pmcid"] for p in obj("ep4")["resultList"]["result"] if p.get("pmcid")}
    for q in obj("sema2")["citations"]:
        pmcid = (q.get("externalIds") or {}).get("PubMedCentral")
        if pmcid:
            pmcs.add("PMC" + pmcid)
    for k in sorted(pmcs):
        if (raw / k).exists():
            body = etree.parse(raw / k).find(".//body")
        else:
            body = html.parse(raw / (k + "ht")).find(".//article")
        s = t(body).lower()
        yield [
            k,
            str(s.count("chondrosarc")),
            str(s.count("extraskeletal myxoid")),
            str(s.count("sirolimus")),
            str(s.count("cyclophosphamide")),
        ]


def audit(rows):
    assert len(rows) == len({r[1] for r in rows}) == 30
    assert Counter(r[0] for r in rows) == {"1": 11, "2": 11, "3": 8}
    years = Counter((r[0], r[3]) for r in rows)
    assert years == Counter(
        {
            (str(i + 1), str(2000 + j)): n
            for i, seq in enumerate(
                [
                    [0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 5, 1, 0, 0],
                    [1, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 1, 3, 2],
                    [1, 0, 0, 0, 1, 0, 1, 1, 2, 0, 0, 0, 2, 0],
                ]
            )
            for j, n in enumerate(seq)
            if n
        }
    )

    def add(col):
        return [sum(int(r[col] or 0) for r in rows if r[0] == i) for i in "123"]

    assert add(4) == [375, 865, 648]
    assert add(5) == [13, 156, 648]
    assert sum(add(4)) == 1888 and sum(add(5)) == 817
    assert add(7)[:2] == [7, 19]
    assert sum(int(r[6]) for r in rows) == 5
    assert 106 - 70 - 6 == len(rows) == 30 and 9 + 11 + 8 == 28 and 11 + 11 + 8 == 30
    assert 21 - 19 == 2 and 855 - 817 == 38 and 1927 - 1888 == 39
    assert [r[1] for r in rows if r[0] == "2" and r[-1]] == [
        "23",
        "25",
        "27",
        "28",
        "30",
        "31",
    ]


def source_audit(raw, rows, flags):
    from lxml import etree, html

    def xml(k):
        return etree.parse(raw / k)

    def htm(k):
        return html.parse(raw / k)

    def obj(k):
        return json.loads((raw / k).read_bytes())

    def pdf(k):
        return " ".join(
            subprocess.check_output(
                ["pdftotext", "-layout", str(raw / k), "-"], text=True
            ).split()
        )

    for f, receipt in json.loads((HERE / "sources.json").read_text()).items():
        if receipt.get("sha256"):
            assert (
                hashlib.sha256((raw / f).read_bytes()).hexdigest() == receipt["sha256"]
            ), f
    x = xml("PMC4131227")
    assert v_rows(x) == rows and list(screen(raw)) == flags
    for i in range(1, 4):
        assert t(x.find(f'.//table-wrap[@id="T{i}"]//table')).replace(" ", "") == t(
            htm(f"Tab{i}").find(".//table")
        ).replace(" ", "")
    assert "9 phase I trials" in t(x.find(".//abstract"))
    content = t(x.find(".//body"))
    for v in [
        "Studies on extraskeletal myxoid CS were excluded",
        "11 phase I, 11 phase II and 8 retrospective",
        "1927 patients",
        "855 are patients",
        "21 (13.4%) SD",
    ]:
        assert v in content, v
    pdftext = pdf("pdf")
    for group, ref, name, year, total, *rest in rows:
        first_count = total if ref != "37" else "266"
        label = name if group == "3" else name + " et al."
        assert f"{label} [{ref}] {year} {first_count} " in pdftext, ref
    assert "266 local and 71" in pdftext
    table = x.xpath('//table-wrap[@id="T2"]')[0]
    for ref, end in [(26, "Not mentioned"), (31, "1 SD"), (33, "Not mentioned")]:
        assert t(table.xpath(f'.//tr[.//xref[@rid="B{ref}"]]')[0][-1]) == end
    for v in [
        "145 advanced sarcoma (2 CS)",
        "49 advanced sarcoma (2 CS)",
        "4 SD (of first 17 patients)",
        "388 advanced sarcoma",
    ]:
        assert v in pdf("pdf"), v
    assert len(set(xml("pm").xpath("//MedlineCitation/PMID/text()"))) == 22
    assert set(
        x.xpath(
            '//ref[number(substring(@id,2))>=12 and number(substring(@id,2))<=33]//pub-id[@pub-id-type="pmid"]/text()'
        )
    ) == set(xml("pm").xpath("//MedlineCitation/PMID/text()"))
    assert not xml("vanpm").xpath('//CommentsCorrections[@RefType="ErratumIn"]')
    assert obj("cor")["message"]["total-results"] == 0
    assert "Extraskeletal myxoid chondrosarcoma 2 1" in t(
        xml("PMC3342254").find(".//body")
    )
    m = htm("PMC2716936ht")
    mp = pdf("epdf2716936")
    assert (
        "Chondrosarcoma 2" in mp
        and "Appendix Table A3" in mp
        and "extraskeletal myxoid" not in mp.lower()
    )
    assert "Chondrosarcoma 2" in t(m.xpath('//section[@id="T1"]')[0])
    assert "central review of pathology was not performed" in t(m.getroot())
    assert "protocol 7060" in t(m.getroot())
    ap = t(m.xpath('//section[@id="TA3"]')[0])
    assert (
        "Extraskeletal myxoid chondrosarcoma SD 1 Conventional chondrosarcoma SD 1"
        in ap
    )
    assert "25/122" in ap and "6 Months and Beyond" in ap
    assert "Other 9 3 12 Total 1 5 62 54 122" in t(m.xpath('//section[@id="T3"]')[0])
    reg = obj("trm")
    assert any(
        i.get("id") == "7060"
        for i in reg["protocolSection"]["identificationModule"]["secondaryIdInfos"]
    )
    outcome = reg["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][0]
    assert sum(int(p["value"]) for p in outcome["denoms"][0]["counts"]) == 122
    assert [
        sum(int(r["value"]) for r in c["categories"][0]["measurements"])
        for c in outcome["classes"]
    ] == [1, 5]
    assert "chondrosarcoma" not in json.dumps(reg).lower()
    assert "6 months in 2 chondrosarcoma patients" in t(
        xml("PMC3345255").find(".//body")
    )
    assert "Myxoid chondrosarcoma 1" in t(xml("PMC2941877").getroot())
    assert "chondrosarcoma ( n = 2)" in t(htm("PMC3316916ht").find(".//article"))
    it = t(htm("PMC3811907alt").find(".//article"))
    for v in [
        "45 patients were enrolled",
        "first 17 patients assessable for efficacy analysis, 4 were progression-free",
        "SD ≥ 6 months was documented in 10 patients",
        "Thirty-nine patients were assessable for final efficacy analysis",
    ]:
        assert v in it, v
    s = xml("PMC3766955")
    assert "Chondrosarcoma 38 20 (53%) 18 (47%)" in t(s.find('.//table-wrap[@id="T1"]'))
    assert "Chondrosarcoma 0 11 6" in t(s.find('.//table-wrap[@id="T2"]'))
    assert "one of 17 (6%) with chondrosarcoma" in t(s.find(".//body"))
    assert "388 patients were screened" in t(s.find(".//body"))
    assert obj("ep4")["hitCount"] == len(obj("ep4")["resultList"]["result"]) == 45
    assert len(obj("sema2")["citations"]) == 52
    assert obj("datacite")["meta"]["total"] == 0

    assert "Osteosarcoma 4 0" in t(xml("PMC3342254").find(".//body"))
    x17, x18 = xml("PMC5562076"), xml("PMC5889565")
    for y in [x17, x18]:
        assert "Schuetze 2012 Michigan University 5 ORR 0%" in t(y.getroot())
    assert "Schuetze 2012 Michigan 5 ORR 0%; (82)" in pdf("x17")
    assert "Schuetze 2012 Michigan University 5 ORR 0%" in pdf("xi2018")
    refs = {k.get("id"): t(k) for k in x17.xpath("//ref")}
    assert "imatinib mesylate" in refs["b82-or-38-02-0625"]
    assert "22525224" in refs["b71-or-38-02-0625"]
    assert "22525224" not in t(x18.getroot())
    assert obj("xcor")["message"]["total-results"] == 0
    ar = obj("itrec")["message"]
    assert ar["DOI"] == "10.1200/jco.2012.30.15_suppl.10005"
    assert "January 24 2012, 40 pts" in ar["abstract"]
    assert (
        "four patients out of the first 17 evaluable patients had stable disease"
        in ar["abstract"]
    )
    assert (
        obj("NCT01267955")["protocolSection"]["designModule"]["enrollmentInfo"]["count"]
        == 45
    )
    assert (
        obj("NCT00073983")["resultsSection"]["outcomeMeasuresModule"][
            "outcomeMeasures"
        ][0]["denoms"][0]["counts"][-1]["value"]
        == "25"
    )
    assert obj("registry")["totalCount"] == 15


if __name__ == "__main__":
    rows = list(csv.reader((HERE / "rows.csv").open()))[1:]
    flags = list(csv.reader((HERE / "citations.csv").open()))[1:]
    audit(rows)
    assert len(flags) == 27 and sum(int(a[1]) > 0 for a in flags) == 6
    if len(sys.argv) > 1:
        source_audit(Path(sys.argv[1]), rows, flags)
    print(
        "30 reports. Phase II totals 156 with 19 explicitly stable. Citation text available for 27 PMC identifiers."
    )
