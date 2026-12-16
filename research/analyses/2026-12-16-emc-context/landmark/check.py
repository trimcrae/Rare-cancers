"""Exact conditional bounds for a landmark count with a possible on-treatment requirement."""

import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def compatible(n, minimum):
    for r in range(minimum, n + 1):
        for order in product("EC", repeat=n - r):
            estimate = prod(
                Fraction(n - i - 1, n - i) for i, t in enumerate(order) if t == "E"
            )
            if Fraction(765, 1000) <= estimate < Fraction(775, 1000):
                yield (r, order.count("E"), order.count("C"), "".join(order), estimate)


def main():
    for n, counts in [(22, [4, 1]), (23, [13, 2]), (24, [23, 2])]:
        # Allow up to two of a reported 16 to have exited follow-up by the exact landmark.
        assert {(r, e) for r, e, *_ in compatible(n, 14)} == {
            (r, 5) for r in range(14, 18)
        }
        outcomes = list(compatible(n, 16))
        assert Counter((r, e, c) for r, e, c, *_ in outcomes) == Counter(
            {(r, 5, n - r - 5): k for r, k in zip((16, 17), counts)}
        )
        print(n, Counter((r, e, c) for r, e, c, *_ in outcomes))
        if n == 23:
            assert [(seq, p) for r, _, _, seq, p in outcomes if r == 17] == [
                ("ECEEEE", Fraction(374, 483)),
                ("CEEEEE", Fraction(17, 22)),
            ]
    # Independent extrema from placing all censored exits first or last.
    assert Fraction(14, 14 + 4) > Fraction(775, 1000)
    assert Fraction(24 - 6, 24) < Fraction(765, 1000)
    assert Fraction(18, 18 + 5) > Fraction(775, 1000)
    # No lower bound of 16 remaining if the count and KM landmark do not match.
    assert (13, 4, 6, "CCECCCCEEE", Fraction(65, 84)) in set(compatible(23, 13))
    assert [x for x in range(38) if round(100 * x / 37, 1) == 45.9] == [17]
    assert 17 + 42 - 37 < 31 and round(100 * 31 / 42) == 74


def original(raw):
    from snapshot import compare

    compare(raw)
    from zipfile import ZipFile

    import pymupdf
    from lxml import etree

    def js(k):
        return json.loads((raw / k).read_text())

    def page(k, i):
        with pymupdf.open(raw / k, filetype="pdf") as d:
            return " ".join(d[i - 1].get_text().split())

    for k, m in json.loads((HERE / "sources.json").read_text()).items():
        if "sha256" in m:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"], k
    assert (
        "77% with 16/23 pts free of progression" in js("source")["message"]["abstract"]
    )
    assert "Patients who have not progressed but discontinued treatment" in page(
        "contract_8.pdf", 66
    )
    assert "censoring will occur at last tumor assessment" in page("contract_8.pdf", 66)
    records = etree.parse(str(raw / "linkedpub"))

    def abstract(pmid):
        return " ".join(
            " ".join(
                records.xpath(
                    f'//MedlineCitation[PMID="{pmid}"]/Article/Abstract//text()'
                )
            ).split()
        )

    assert len(records.xpath("//MedlineCitation")) == 7
    assert [
        "https://pubmed.ncbi.nlm.nih.gov/" + x + "/"
        for x in records.xpath("//MedlineCitation/PMID/text()")
    ] == json.loads((HERE / "sources.json").read_text())["linkedpub"]["pubmed_urls"]
    for key in [
        "NCT04200443",
        "31 (74%) of 42",
        "not requiring patients to be receiving treatment at 12 weeks (79·4%",
        "due to censoring",
    ]:
        assert key in abstract(41554272), key
    assert "randomized controlled trials" in abstract(38551185)
    assert js("reviewfig")[0]["id"] == js("dataset")["id"] == 25516390
    assert js("dataset")["resource_doi"] == "10.1080/14737140.2024.2337266"
    assert js("reviewdata")["data"][0]["id"] == js("reviewfig")[0]["doi"]
    with ZipFile(raw / "attachment0") as z:
        strategy = " ".join(
            etree.fromstring(z.read("word/document.xml")).xpath(
                '//*[local-name()="t"]/text()'
            )
        ).lower()
        assert (
            "picos" in strategy
            and "cabozantinib" in strategy
            and "hypertension" not in strategy
        )
    assert js("trial42search")["esearchresult"]["idlist"] == ["41554272"]
    assert not js("update42")["message"]["total-results"]
    assert (
        len(js("trial42oa")["results"]) == 4
        and len(js("trial42cr")["message"]["items"]) == 40
    )
    old = js("asco42")["message"]["abstract"]
    assert all(
        x in old
        for x in ("NCT04200443", "42 patients", "45.9%", "37 evaluable", "50% (for 28")
    )
    t = js("trial42")
    assert t["protocolSection"]["identificationModule"]["nctId"] == "NCT04200443"
    assert all(
        x not in json.dumps(t).lower()
        for x in ["extraskeletal", "myxoid", "chondrosarcoma", "nr4a3"]
    )
    a = t["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][0]
    assert "who had a PFS event" in a["description"]
    assert a["timeFrame"] == "After the first 12 weeks of therapy"
    assert [i["value"] for i in a["denoms"][0]["counts"]] == ["42", "30"]
    assert [i["value"] for i in a["classes"][0]["categories"][0]["measurements"]] == [
        "33",
        "29",
    ]
    assert "13 or more" in page("trial42prot", 85) and "Kaplan-Meier" in page(
        "trial42prot", 85
    )
    assert "prior to their 12 week assessment" in page("trial42prot", 70)
    print("Source checks verified")


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        original(Path(sys.argv[1]))
