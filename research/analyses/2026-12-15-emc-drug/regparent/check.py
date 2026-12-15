"""Recalculate published aggregates. Optional directory holds original downloads."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
import zipfile
from pathlib import Path

base = Path(__file__).resolve().parent
sources = json.loads((base / "sources.json").read_text())
obs = json.loads((base / "observations.json").read_text())
rows = list(
    csv.reader((base / "subtypes.tsv").read_text().splitlines(), delimiter="\t")
)[1:]
started = obs["EU_started_A_to_E"]
response = obs["EU_CR_PR_SD_PD_unreviewed"]
tests = obs["E_adjusted_HR_low_high_p_abstract_p_registry"]


def arithmetic():
    assert len(rows) == 16 and rows[2] == ["Soft tissue chondrosarcoma", "1", "0"]
    assert [sum(int(r[i]) for r in rows) for i in [1, 2]] == [31, 24]
    assert obs["Mir_D_header"] == [29, 27]
    assert [sum(r) for r in started] == [43, 56, 27, 55, 37]
    assert sum(map(sum, started)) == 218 and sum(map(sum, started[1:])) == 175
    assert sum(map(sum, started[:3])) + sum(obs["Mir_D_header"]) + 37 == 219
    for n, cohort in enumerate("DE", 3):
        assert [sum(c) for c in zip(*response[cohort])] == started[n]
    assert response["D"][1] == [1, 0] and response["E"][1] == [0, 0]
    for key, (h, l, u, p, q) in tests.items():
        # Rounding each printed number independently gives conservative bounds.
        def w(d, h=h, l=l, u=u):
            return math.erfc(
                abs(math.log(h + d))
                * 2
                * 1.959964
                / math.log((u + d) / (l - d))
                / math.sqrt(2)
            )

        assert p < w(-0.005) < q < w(0.005) and math.isclose(10 * p, q)
        print(
            key,
            "Wald p and rounding bounds",
            *[round(w(d), 6) for d in (0, -0.005, 0.005)],
        )


def replay(root):
    from lxml import etree, html

    def text(x):
        return " ".join(" ".join(x.itertext()).split())

    def doc(name):
        with zipfile.ZipFile(root / name) as z:
            return text(etree.fromstring(z.read("word/document.xml")))

    def pdf(name):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(root / name), "-"],
            stderr=subprocess.PIPE,
            text=True,
        )

    for name in sources["required"]:
        data = (root / name).read_bytes()
        assert (
            hashlib.sha256(data).hexdigest() == sources["retrieval"][name]["sha256"]
        ), name
    mir = pdf("appendix").split("\f")[5].split("Other Sarcomas")[1]
    assert re.findall(r"n=(\d+)", mir) == ["29", "27"]
    assert re.findall(r" *([^\n]+?) +(\d+) +(\d+) *$", mir, re.MULTILINE) == list(
        map(tuple, rows)
    )
    protocol = pdf("app2").split("\f")
    assert "one sided logrank" in protocol[42]
    eligible = " ".join(
        " ".join(line[26:65] for line in protocol[53].splitlines()).split()
    )
    assert (
        "Extraskelettal myxoid chondrosarcoma" in eligible
        and "Mesenchymal chondrosarcoma (soft tissue)" in eligible
    )
    assert "day 30, 60, 90, and 120" in doc("app2extrax")
    assert "post-cross-over (N=55)" in doc("appx3")
    reg = json.loads((root / "reg").read_text())["protocolSection"]
    assert reg["designModule"]["enrollmentInfo"] == {"count": 219, "type": "ACTUAL"}
    assert (
        "Cohort E must have received pazopanib"
        in reg["eligibilityModule"]["eligibilityCriteria"]
    )
    articles = etree.parse(str(root / "puba")).xpath("//PubmedArticle")
    assert len(articles) == 8
    for a in articles:
        info = sources["pubmed"][a.findtext(".//PMID")]
        assert a.findtext('.//ArticleId[@IdType="doi"]') == info["doi"]
    abstract = text(
        next(
            a.find(".//Abstract")
            for a in articles
            if a.findtext(".//PMID") == "31918233"
        )
    )
    eu = "\n".join(
        text(x) for x in html.parse(str(root / "EUresults")).xpath("//tr[not(.//tr)]")
    )
    assert "Started " + " ".join(str(x) for r in started for x in r[::-1]) in eu
    for k, v in response.items():
        block = eu.split(
            "End point title Best tumor response, according to full central review -Cohort "
            + k
        )[1].split("No statistical analyses")[0]
        for label, (r, p) in zip(
            [
                "Complete response",
                "Partial response",
                "Stable disease",
                "Progressive disease",
            ],
            v[:4],
        ):
            assert f"{label} {p} {r}" in block
    assert "2 patients had no central review due to issue in quality control" in eu
    for k, (h, l, u, p, q) in tests.items():
        assert f"adjusted HR = {h}; 95% CI: {l}-{u}; p = {p}" in abstract
        label = "Progression-free survival" if k == "PFS" else "Overall Survival"
        block = eu.split("End point title " + label + " - cohort E")[1].split(
            "Notes [13]" if k == "PFS" else "Notes [33]"
        )[0]
        assert all(
            x in block
            for x in [
                f"P-value = {q}",
                f"Point estimate {h}",
                f"lower limit {l}",
                f"upper limit {u}",
                "Method Regression, Cox",
                "analysis 37",
            ]
        )
    assert (
        "12 other sarcoma"
        in json.loads((root / "asco2019").read_text())["message"]["abstract"]
    )
    assert (
        "56, 27, 55, 37"
        in json.loads((root / "asco2022").read_text())["message"]["abstract"]
    )
    assert json.loads((root / "mark").read_text())["message"]["total-results"] == 0
    assert json.loads((root / "check0").read_text())["message"]["total-results"] == 0
    assert json.loads((root / "datacite").read_text())["meta"]["total"] == 0
    assert all(json.loads((root / k).read_text()) == [] for k in ["fig", "figmir"])
    assert json.loads((root / "bio").read_text())["totalHits"] == 14
    conference = json.loads((root / "asco2019").read_text())["message"]["abstract"]
    assert all(
        s in conference
        for s in ["11 vs 13", "1 synovial sarcoma (REG)", "7 vs 5", "18 REG vs 19 PB"]
    )
    assert [11 + 1 + 7, 13 + 5] == started[4][::-1]
    print("Original sources matched.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    arithmetic()
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]))

meetings = json.loads((base / "meetings.json").read_text())
assert len(meetings) == 3
for key, article in meetings.items():
    assert article["DOI"] in (base / "README.md").read_text()
    assert "regorafenib" in article["title"].lower()
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / key).read_bytes()
        assert hashlib.sha256(data).hexdigest() == article["receipt"]["sha256"]
        record = json.loads(data)["message"]
        assert (record["DOI"], record["title"][0]) == (article["DOI"], article["title"])
