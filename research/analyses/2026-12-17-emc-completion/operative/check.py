"""Aggregate consistency checks for two unlinked classifications. No row assignments exported."""

import csv
import hashlib
import itertools
import json
import math
import subprocess
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
times = (86, 27, 19, 42, 14, 32, 37, 46, 42, 47, 51, 39, 74)
deaths = (0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1)
indices = set(range(13))
targets = {
    "Sex": (5, 61, 100, 75, 56, 87.5, 56.3, 0.911),
    "Side": (6, 52, 83.3, 31.3, 61, 100, 64.3, 0.653),
}


def rows(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def arm(g, order, shift, extend):
    seq = [i for i in order if i in g]
    s = 1.0
    med = 0
    three = five = 1.0
    preceding = 0.0
    for j, i in enumerate(seq):
        if deaths[i]:
            earlier = s
            s *= 1 - 1 / (len(seq) - j)
            if s <= 0.5 + 1e-12 and not med:
                med = times[i] + shift
                preceding = earlier
            if times[i] + shift <= 36:
                three = s
            if times[i] + shift <= 60:
                five = s
    if times[seq[-1]] + shift < 60 and five > 0 and not extend:
        five = -1
    return (med, 100 * three, 100 * five), 100 * preceding


def logrank(g, order):
    u = v = 0.0
    for j, i in enumerate(order):
        if deaths[i]:
            p = len(g.intersection(order[j:])) / (len(order) - j)
            u += (i in g) - p
            v += p * (1 - p)
    return math.erfc(abs(u) / math.sqrt(2 * v)) if v else -1


def enumerate_partition(name, shift, deathfirst, extend):
    n, *target = targets[name]
    count = Counter()
    order = sorted(
        indices, key=lambda i: (times[i], -deaths[i] if deathfirst else deaths[i])
    )
    for subset in itertools.combinations(range(13), n):
        g = set(subset)
        a, _ = arm(g, order, shift, extend)
        b, before = arm(indices - g, order, shift, extend)
        result = (*a, *b, logrank(g, order))
        miss = tuple(
            i
            for i, (v, t) in enumerate(zip(result, target, strict=True))
            if abs(v - t) > (0.0005 if i == 6 else 0.05) + 1e-10
        )
        count["total"] += 1
        count["p"] += 6 not in miss
        count["all"] += not miss
        count["one_off"] += len(miss) == 1
        if name == "Sex" and miss == (5,):
            assert math.isclose(b[-1], 37.5) and math.isclose(before, 56.25)
            count["male60_only"] += 1
    return [
        name,
        shift,
        "event" if deathfirst else "withdrawal",
        "carry" if extend else "supported",
        *(count[k] for k in ("total", "p", "all", "one_off", "male60_only")),
    ]


def replay():
    table = [
        enumerate_partition(*args)
        for args in itertools.product(targets, (0, 10), (True, False), (False, True))
    ]
    assert sum(r[6] for r in table if r[0] == "Sex") == 0
    assert [r[1:4] for r in table if r[8]] == [
        [10, "event", "supported"],
        [10, "event", "carry"],
    ]
    assert [r[6] for r in table if r[6]] == [2, 2]
    assert [r[7] for r in table if r[0] == "Sex" and r[7]] == [1, 1]
    assert [[str(k) for k in r] for r in table] == [
        list(r.values()) for r in rows("partition.csv")
    ]
    checks = rows("checks.csv")
    assert len(checks) == len({r["id"] for r in checks})
    assert all(len(r) == 10 and all(r.values()) for r in checks)
    assert {
        r["area"] for r in rows("coverage.csv") if r["record"] == "PMID:36326382"
    } == {"text", "tables", "figures", "supplements", "linked sources", "results"}
    assert len(rows("aliases.csv")) == 1
    assert len(checks) == 33
    assert all(
        r["report"]
        == ("10.55730/1300-0144.5422" if i <= 28 else rows("aliases.csv")[0]["record"])
        for i, r in enumerate(checks, 1)
    )
    assert len(rows("references.csv")) == 15
    assert len(rows("passages.csv")) == 7
    assert math.isclose((5 / 7) / (1 / 6), 30 / 7)
    assert math.isclose((2 / 7) / (5 / 6), 12 / 35)
    assert round(7 / 22 * 100, 1) == 31.8 and round(11 / 23 * 100, 1) == 47.8
    print(
        len(checks), "comparisons and all 16 aggregate sensitivity scenarios verified"
    )


def norm(t):
    return " ".join("".join(t.itertext()).split())


def archive(raw):
    from lxml import html

    j = json.loads((here / "sources.json").read_text())
    for key, v in j["items"].items():
        if v.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == v["sha256"]
            ), key

    def read(k):
        return json.loads((raw / k).read_text())

    def pdf(k):
        s = subprocess.check_output(
            ["pdftotext", "-layout", str(raw / k), "-"]
        ).decode()
        return " ".join(s.split())

    doc = ET.parse(raw / "xml")
    assert len(doc.findall(".//fig")) == 4 and not doc.findall(
        ".//supplementary-material"
    )
    assert len(ET.parse(raw / "list").findall(".//{*}Key")) == 8
    a, b, c = (
        [[norm(e) for e in row] for row in table.findall(".//tr")]
        for table in doc.findall(".//table-wrap")
    )
    assert tuple(int(r[-2]) for r in a[1:]) == times
    assert tuple(int(r[-1] == "Ex") for r in a[1:]) == deaths
    assert not any(x in a[0] for x in ("Side", "Sex"))
    for name, i in [("Sex", 2), ("Side", 8)]:
        g = next(x for x in b if x[0] == c[i + 1][0])
        assert c[i][0] == name
        assert (
            int(g[1].split()[0]),
            *(
                v
                for r in c[i + 1 : i + 3]
                for v in (int(r[2].split()[0]), float(r[3]), float(r[4]))
            ),
            float(c[i][1]),
        ) == targets[name]
    assert sum("CT" in r[5] for r in a[1:]) == 5
    assert sum("RT" in r[5] for r in a[1:]) == 6
    assert sum("RT" in r[5] and "CT" in r[5] for r in a[1:]) == 1
    assert sum(r[7] == "+" for r in a[1:]) == 6
    assert sum(r[7] == "+" and "CT" in r[5] and r[-1] == "Ex" for r in a[1:]) == 5
    assert len([r for r in c if "(" in r[2] and r[0] not in ("TotalN = 13",)]) == 19
    # Check arithmetic and linkage without exporting rows or inferred assignment.
    assert Counter((r[6] == "+", r[7] == "+") for r in a[1:]) == {
        (True, True): 2,
        (True, False): 3,
        (False, True): 4,
        (False, False): 4,
    }
    assert sum(r[7] == "+" and r[-1] == "Ex" for r in a[1:]) == 6
    assert Counter((int(r[3]) >= 11, r[-1] == "Ex") for r in a[1:]) == {
        (True, True): 5,
        (True, False): 1,
        (False, True): 2,
        (False, False): 5,
    }
    for r in c[1:]:
        if r[2]:
            point, limits = r[2].split()
            lo, hi = map(float, limits.strip("()").split("–"))
            assert lo <= int(point) <= hi
    for r in b:
        if "(" in r[1] and "±" not in r[1] and "–" not in r[1]:
            n, pct = r[1].split()
            assert abs(100 * int(n) / 13 - float(pct.strip("()"))) < 0.05
    order = sorted(indices, key=lambda i: (times[i], -deaths[i]))
    groups = {
        5: lambda r: int(r[1]) < 53,
        11: lambda r: r[2] in ("Wrist", "Shoulder", "Elbow"),
        14: lambda r: int(r[3]) < 11,
        17: lambda r: "RT" in r[5],
        20: lambda r: "CT" in r[5],
        23: lambda r: r[6] == "+",
        26: lambda r: r[7] == "+",
    }
    sets = {1: indices}
    for i, test in groups.items():
        g = {j for j, r in enumerate(a[1:]) if test(r)}
        sets[i + 1], sets[i + 2] = g, indices - g
        assert abs(logrank(g, order) - float(c[i + 2 if i == 14 else i][1])) < 0.0005
    no_median = []
    diff60 = []
    for i, g in sets.items():
        (median, three, five), _ = arm(g, order, 10, False)
        if median:
            assert int(c[i][2].split()[0]) == median
        else:
            no_median.append(i)
        assert abs(three - float(c[i][3])) < 0.05001
        if abs(five - float(c[i][4])) > 0.05001:
            diff60.append(i)
    assert no_median == [18, 28] and diff60 == [24, 25]
    assert max(times[i] for i in sets[24]) == 47
    assert math.isclose(arm(sets[24], order, 10, True)[0][2], 30)
    assert math.isclose(arm(sets[25], order, 10, False)[0][2], 65.625)
    assert math.isclose(arm(sets[25], order, 9, False)[0][2], 43.75)
    for f in ["pdf", "jo"]:
        s = pdf(f)
        for t in [
            "0.911",
            "56.3",
            "0.653",
            "0.024",
            "(2020/103)",
            "stage 2/3 tumor",
            "31% recurrence and 50% lung metastasis",
            "likelihood ratios",
        ]:
            assert t in s, (f, t)
    body = norm(doc.find(".//body"))
    assert "2020/103" in body and "Kaplan–Meier" in body
    assert not any(
        t in body.lower()
        for t in (
            "multivariate",
            "multivariable",
            "cox regression",
            "metastasectomy",
            "doxorubicin",
            "ifosfamide",
            "pazopanib",
            "sunitinib",
            "anthracycline",
            "trabectedin",
        )
    )
    ref = doc.findall(".//ref")
    pm = {
        r.findtext(".//PMID"): norm(r.find(".//Abstract"))
        if r.find(".//Abstract") is not None
        else ""
        for r in ET.parse(raw / "refs").findall("PubmedArticle")
    }
    assert len(ref) == 15 and len(pm) == 14
    for i, r in enumerate(ref, 1):
        if i != 10:
            k = r.findtext('.//pub-id[@pub-id-type="pmid"]')
            assert k in pm and k == rows("references.csv")[i - 1]["pmid"]
    assert "grading systems" in pm["8996162"] and "410" in norm(
        ET.parse(raw / "refs").getroot()
    )
    assert "t(9;22)(q22;q12)" in pm["15998372"]
    assert (
        next(
            r
            for r in ET.parse(raw / "refs").findall("PubmedArticle")
            if r.findtext(".//PMID") == "15998372"
        ).findtext(".//Author/LastName")
        == "Hisaoka"
    )
    ogura = pm["22678528"]
    assert (
        all(
            t in ogura
            for t in (
                "23 consecutive patients",
                "22 patients",
                "7 cases recurred locally",
                "Eleven patients had metastatic disease",
            )
        )
        and "lung" not in ogura.lower()
    )
    assert "Lung metastases developed in all patients but one" in pm["1451062"]
    assert "FNCLCC histological grade" in " ".join(
        html.fromstring((raw / "ref11c").read_bytes()).text_content().split()
    )
    dr = ET.parse(raw / "PMC2779719")
    assert "grade 2/3 tumor" in norm(dr.find(".//body")) and "Guillou" in norm(
        dr.findall(".//ref")[28]
    )
    assert "82%, 65%, and 58%" in norm(dr.find(".//body"))
    assert "91%, 78%, and 78%" in pdf("olipdf")
    assert "localized disease was 87" in " ".join(
        html.fromstring((raw / "13.html").read_bytes()).text_content().split()
    )
    assert "NR4A3" in norm(ET.parse(raw / "PMC5105269").find(".//body"))
    assert "35% to 50% at 5 years" in norm(ET.parse(raw / "PMC7563993").find(".//body"))
    assert read("notice")["hitCount"] == 0
    for k in ["cr2", "cr-meeting", "bonup"]:
        assert read(k)["message"]["total-results"] == 0
    assert not read("cr")["message"].get("update-to")
    assert (
        len(read("citing")["results"]) == 7
        and len(read("se")["data"]) == 6
        and len(read("oc")) == 4
    )
    assert read("bonzup")["id"].endswith("W4412102348")
    assert read("bonzup")["doi"].endswith("10.30574/gscarr.2025.24.1.0194")
    assert read("boncite")["results"] == read("bonoc") == read("bonse")["data"] == []
    assert (
        read("z16")["data"]["attributes"]["titles"]
        == read("z17")["data"]["attributes"]["titles"]
    )
    assert any(
        r["relationType"] == "IsVersionOf"
        and r["relatedIdentifier"] == "10.5281/zenodo.17205216"
        for r in read("z17")["data"]["attributes"]["relatedIdentifiers"]
    )
    assert any(
        r["relationType"] == "HasVersion"
        and r["relatedIdentifier"] == "10.5281/zenodo.17205217"
        for r in read("z16")["data"]["attributes"]["relatedIdentifiers"]
    )
    assert (raw / "bonpdf").read_bytes() == (raw / "bonz").read_bytes()
    bon = pdf("bonz")
    for s in [
        "[16] Zhang L, Hashimoto H",
        "[17] Ulucaköy",
        "lone resectable lung metastasis or limited systemic spread",
        "Nineteen months postoperatively",
        "chemotherapy can achieve independent long survival and durable control. [17]",
        "29 months before he was lost",
        "At 26 months following",
        "declined chemotherapy and elected for observation",
        "three pulmonary nodules",
    ]:
        assert s in bon, s
    print(
        "Receipt hashes, primary tables, references, report versions and citing passages verified"
    )


if __name__ == "__main__":
    replay()
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]))
