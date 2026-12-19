"""Recheck the Japanese report linkages. Pass the scratch root for source checks."""

from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def clinical():
    from fractions import Fraction
    from math import prod

    # 1077. NDL I1571698601870010624 and JJSCC 37 Supplement 1, pp203–205.
    catalog = ("骨外性粘液型軟骨肉腫の一例", 1998, 37, 204)
    printed = ("骨外性粘液型軟骨肉腫の一例", 1998, 37, 204)
    names = "松原美幸 横山宗伯 浅川一恵 川本雅司 杉崎祐一 田村浩一 村瀬幸宏".split()
    byline = "松原美幸 横山宗伯 川本雅司 田村浩一 村瀬幸宏 浅川一恵 杉崎祐一".split()
    assert catalog == printed and sorted(names) == sorted(byline)
    assert names[0] == byline[0] and len(set(names)) == 7
    first, last = 71, 303
    pdf_page = catalog[-1] - first + 1
    assert (pdf_page, last - first + 1) == (134, 233)
    columns = {133: (227, 228), 134: (229, 230), 135: (231, 232)}
    assert [n for pair in columns.values() for n in pair] == list(range(227, 233))
    ages = {229: 66, 230: 50}
    deaths = {229}  # explicitly reported
    item = columns[pdf_page][1]
    assert item == 230 and ages[item] == 50 and item not in deaths

    def month(year, number):
        return 12 * year + number - 1

    # 230 症例, aspiration and wide excision.
    assert month(1997, 6) - month(1997, 5) == 1

    # 1063 and 1078. CiNii 1390282763051394176 and 1572261550173561856.
    paper = "肺転移巣により確定診断がついた右前腕部骨外性粘液型軟骨肉腫の1例"
    meeting = "肺転移巣により確定診断がついた右前腕部骨外性粘液型軟骨肉腫の1例"
    later = set("安田剛敏 金森昌彦 野上重治 堀岳史 大森一生 松井寿夫".split())
    early = set("安田剛敏 松井寿夫 金森昌彦 遊道和雄 大森一生".split())
    assert meeting == paper and (len(early), len(later), len(early & later)) == (5, 6, 4)
    assert early - later == {"遊道和雄"} and later - early == {"野上重治", "堀岳史"}
    # p1569 現病歴 and 医書.jp 文献概要. Earliest possible surgery month only.
    assert month(1996, 4) - month(1992, 4) == 48
    admission, s1151 = month(1996, 5), month(1997, 6)
    lung, death = 4, 3 * 12 + 1  # months from initial operation
    assert (death, death - lung) == (37, 33)
    assert admission + lung < s1151 < admission + death == month(1999, 6)

    # 1073. Okada p565 初診時現症 and 治療経過. Approximate external sizes (mm).
    before, after = (30, 30, 20), (25, 25, 10)
    assert all(x > y for x, y in zip(before, after))
    # Longest dimension and products of two or three dimensions only.
    reductions = [1 - Fraction(prod(after[:k]), prod(before[:k])) for k in (1, 2, 3)]
    assert reductions == [Fraction(1, 6), Fraction(11, 36), Fraction(47, 72)]
    assert [round(float(100 * r), 1) for r in reductions] == [16.7, 30.6, 65.3]


def checks():
    reports = {d["record"]: d for d in rows("decisions")}
    assert len(reports) == len(rows("decisions")) == 13
    assert all(d["decision"] in {"Complete", "Access exhausted"} and d["tier"] == "Tier 1"
               and d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               for d in reports.values())
    assert sum(int(d["prior_checks"]) for d in reports.values()) == 13
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 19
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in reports.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for check in rows("challenge"):
        assert check["record"] == evidence[check["id"]]["record"]
        assert check["reader"] == reports[check["record"]]["challenger"]
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in reports for area in areas
    )

    full = "NDL:R100000136-I1571698601870010624"
    assert {k for k, d in reports.items() if d["decision"] == "Complete"} == {full}
    assert reports[full]["eligibility"] == "Eligible"
    assert {d["votes"] for d in reports.values()} == {"PP"}
    assert {x["grade"] for x in rows("challenge")} == {"Not major"}
    assert sum(x["routed"] == "Yes" for x in rows("challenge")) == 12
    for r in rows("coverage"):
        expected = "Unresolved"
        if r["record"] == full:
            expected = "Checked" if r["area"] in {"text", "results"} else "Not applicable"
        assert r["outcome"] == expected
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == len(reports)
    assert int(run["net_full"]) == 1 and int(run["access_exhausted"]) == 12
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == 101 and sum(bool(x["sha256"]) for x in sources.values()) == 94
    assert {x["record"] for x in sources.values()} == reports.keys()
    assert len({unquote(x["url"]).lower().rstrip("/") for x in sources.values()}) == len(sources)
    return sources


def versions(scratch, sources):
    prior = {}
    for v in rows("versions"):
        data = (scratch / v["file"]).read_bytes()
        assert sha256(data).hexdigest() == v["sha256"] and len(data) == int(v["bytes"])
        prior[v["item"]] = data
    assert prior["i21"].startswith(b"\x89PNG")
    objects = scratch / "emc-source-pool" / "priority1635" / "objects"
    bodies = {}
    for key, item in sources.items():
        if item["sha256"]:
            b = (objects / item["sha256"]).read_bytes()
            assert sha256(b).hexdigest() == item["sha256"] and len(b) == item["size"]
            bodies[key] = b

    assert bodies["S094"].startswith(b"%PDF")
    assert bodies["S069"].startswith(b"\x89PNG")
    assert sources["S094"]["sha256"] == "267927b03f9b91980cef3d7cdaa2cf78fa6536dee6c90844b9f2b1c1e3d1e394"
    for k, t in [("S037", 3), ("S042", 2)]:
        assert len(json.loads(bodies[k])["items"]) == t
    for k in ["S066", "S067", "S068", "S101"]:
        assert bodies[k].lstrip()[:4] != b"%PDF"


if __name__ == "__main__":
    clinical()
    source_rows = checks()
    if len(sys.argv) > 1:
        versions(Path(sys.argv[1]), source_rows)
    print("13 Tier 1 decisions, 19 checks, 1 full meeting contribution and 12 access closures")
