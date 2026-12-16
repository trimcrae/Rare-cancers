"""Check rounded table, interval, safety and citation reconstructions."""

import csv
import hashlib
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist, median

here = Path(__file__).resolve().parent


def read(key):
    with (here / key).open() as f:
        return list(csv.DictReader(f))


def km(data, endpoint="pfs"):
    # Times are unique at the reported precision within each arm.
    times = sorted(
        (float(r[endpoint].rstrip("*")), not r[endpoint].endswith("*")) for r in data
    )
    n = len(times)
    assert len({t for t, _ in times}) == n
    s = 1.0
    g = 0.0
    curve = []
    for t, event in times:
        if event:
            s *= 1 - 1 / n
            if n > 1:
                g += 1 / (n * (n - 1))
        lo = hi = s
        if 0 < s < 1:
            z = NormalDist().inv_cdf(0.975)
            a = math.log(-math.log(s))
            delta = z * math.sqrt(g) / abs(math.log(s))
            lo, hi = [math.exp(-math.exp(a + b)) for b in (delta, -delta)]
        curve.append((t, n, s, lo, hi))
        n -= 1
    return curve


def crossing(data, col=2, endpoint="pfs"):
    return next((row[0] for row in km(data, endpoint) if row[col] <= 0.5 + 1e-12), None)


def risk(data):
    return [
        sum(float(r["pfs"].rstrip("*")) >= m for r in data) for m in range(0, 22, 3)
    ]


def bounds(count):
    return (max(0, count - 3), min(2, count))


def validate():
    data = read("rows.csv")
    arm, control = data[:5], data[5:]
    emc, mcs = arm[:2], arm[2:]
    assert [r["disease"] for r in data] == ["EMCS"] * 2 + ["MCS"] * 6
    assert [r["response"] for r in data] == [
        "SD",
        "SD",
        "PR",
        "SD",
        "SD",
        "NE",
        "PD",
        "PD",
    ]
    assert [round(row[2], 4) for row in km(arm)] == [0.8, 0.6, 0.4, 0.2, 0.2]
    assert [round(row[2], 4) for row in km(control)] == [0.6667, 0.6667, 0.0]
    assert risk(arm) == [5, 5, 5, 3, 3, 1, 1, 1]
    assert risk(control) == [3] + [0] * 7
    assert [crossing(arm, c) for c in [3, 2, 4]] == [7.4, 12.5, None]
    assert [crossing(mcs, c) for c in [3, 2, 4]] == [7.5, 12.5, None]
    assert [crossing(s) for s in (control, emc)] == [1.0, 7.4]
    assert [crossing(s, endpoint="os") for s in (arm, control)] == [26.4, 6.4]
    assert median(float(r["treatment_months"]) for r in arm) == 11.7
    assert median(float(r["pfs"]) for r in emc) == 10.2
    safety = read("safety.csv")
    assert len(safety) == 17
    for r in safety:
        assert 0 <= int(r["at_least_grade3"]) <= int(r["any_grade"]) <= 5
    severe = {r["term"]: bounds(int(r["at_least_grade3"])) for r in safety}
    assert severe["Neutrophil count decreased"] == (2, 2)
    assert severe["White blood cell count decreased"] == (1, 2)
    assert severe["Platelet count decreased"] == (0, 1)
    assert 39 + 37 == 76 and 37 + 36 == 73 and 56 - 9 == 47
    assert 13 + 5 + 2 == 20 and 5 / 20 == 0.25
    assert 1 + 10 + 6 + 3 == 20 and (1 + 10) / 20 == 0.55 and round(1100 / 17) == 65
    assert 0.8 * 20 == 16 > 1 + 10 + 3
    cites = read("citations.csv")
    assert len({x["pmid"] for x in cites}) == len(cites) == 24
    assert sum(bool(x["ref_id"]) for x in cites) == 22
    assert sum(int(x["direct_xrefs"] or 0) > 0 for x in cites) == 20
    rows = read("checks.csv")
    assert len(rows) == 24 and all(len(r) == 10 and all(r.values()) for r in rows)
    return data, safety, cites


def archived(raw, data, safety, cites):
    import fitz
    from lxml import etree, html
    from PIL import Image

    def plain(x):
        return " ".join("".join(x.itertext()).split())

    def xml(key):
        return etree.parse(str(raw / key))

    def site(key):
        return " ".join(html.parse(str(raw / key)).getroot().text_content().split())

    manifest = json.loads((here / "sources.json").read_text())
    for name, v in manifest["items"].items():
        if "sha256" in v:
            assert (
                hashlib.sha256((raw / name).read_bytes()).hexdigest() == v["sha256"]
            ), name
    tabs = xml("PMC4946242").findall(".//table-wrap")
    assert [
        [plain(x) for x in r] for r in tabs[1].findall(".//tr") if plain(r[0]).isdigit()
    ] == [list(r.values()) for r in data]
    assert [
        [plain(x) for x in r[-3:]]
        for r in tabs[2].findall(".//tr")
        if plain(r[-1])[:1].isdigit()
    ] == [
        [r["term"], *[f"{v} ({int(v) * 20}.0)" for v in list(r.values())[1:]]]
        for r in safety
    ]
    im = Image.open(raw / "mfig1").convert("L")
    assert im.size == (567, 351)
    for x, y in [(200, 4), (314, 108), (356, 160), (445, 213), (140, 90)]:
        assert im.crop((x - 3, y - 3, x + 4, y + 4)).getextrema()[0] < 130, (x, y)
    assert "73 patients (37 in the trabectedin group and 36" in plain(
        xml("pm").getroot()
    )
    assert [
        p.findtext(".//PMID") for p in xml("efetch").findall(".//PubmedArticle")
    ] == [r["pmid"] for r in cites]
    for r in cites:
        if r["pmcid"]:
            d = xml(r["pmcid"])
            ref = plain(d.find(f".//ref[@id='{r['ref_id']}']"))
            assert any(
                s in ref.lower()
                for s in (
                    "2511-y",
                    "27418251",
                    "results of sub-analysis of a phase 2 study",
                )
            )
            assert sum(
                x.get("rid") == r["ref_id"] for x in d.findall(".//body//xref")
            ) == int(r["direct_xrefs"])
    assert "phase III study of mesenchymal" in site("povohtml")
    assert "affiliation 3" in site("noticehtml")
    assert "% of CBR 34 19" in site("demhtml")
    assert "Febrile neutropenia - - ANC" in " ".join(
        fitz.open(raw / "ctcae4", filetype="pdf")[3].get_text().split()
    )
    d = xml("PMC10527018")
    assert "GDC-0449" in plain(d.find(".//ref[@id='B55-cancers-15-04581']"))
    assert "95% CI 7.5 to not reached" in plain(d.find(".//body"))
    ver = xml("PMC8460345")
    assert "febrile neutropenia" in plain(ver.find(".//body"))
    assert "5 (0)" in plain(ver.find(".//table-wrap"))
    print(
        "Source digests, primary tables, figure anchors, citation links and comparator text passed."
    )


if __name__ == "__main__":
    result = validate()
    print("Eight rows, 17 safety categories, 24 linked citations and 24 checks passed.")
    if len(sys.argv) > 1:
        archived(Path(sys.argv[1]), *result)
