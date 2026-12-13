"""Check frozen counts. --cache DIR also verifies linked retrievals and key text."""

import argparse
import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name, key):
    with (HERE / name).open() as f:
        data = list(csv.DictReader(f))
    result = {row[key]: row for row in data}
    assert len(result) == len(data)
    return result


def selected(data, key):
    return {k for k, r in data.items() if r[key] in ("1", "True")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path)
    path = ap.parse_args().cache
    sources = json.loads((HERE / "sources.json").read_text())
    article = rows("studies.csv", "pmid")
    trial = rows("registry.csv", "trial")
    more = set(rows("additional.csv", "pmid"))
    a, b = selected(article, "europe_pmc"), selected(article, "pubmed")
    assert (len(a), len(b), len(a & b), len(a | b)) == (47, 17, 5, 59)
    assert set(article) == a | b
    assert len(more) == 7 and more <= a and len(more & b) == 1
    assert all(r["read_from"] in sources for r in article.values())
    abstracts = {k for k, r in article.items() if r["read_from"] == "extra"}
    assert len(abstracts) == 8
    assert (
        len(selected(trial, "narrow")),
        len(selected(trial, "broad")),
        len(selected(trial, "posted")),
    ) == (25, 30, 10)
    assert set(trial) == selected(trial, "broad")
    assert selected(trial, "result_term_hit") == {"NCT00642941"}
    print(
        "59 publications (51 bodies available), 30 trials, 10 results, one explicit registry hit"
    )
    if not path:
        return
    for key, meta in sources.items():
        assert Path(key).name == key
        assert (
            hashlib.sha256((path / key).read_bytes()).hexdigest() == meta["sha256"]
        ), key

    def load(k):
        return json.loads((path / k).read_text())

    def by_id(k):
        return {r["id"]: r for r in load(k)["resultList"]["result"]}

    assert a == set(by_id("series")) and b == set(by_id("pubfull")) == set(
        load("pubnames")["esearchresult"]["idlist"]
    )
    assert abstracts <= {k for k, r in by_id("extra").items() if r.get("abstractText")}
    for k, r in {**by_id("pubfull"), **by_id("series")}.items():
        assert article[k]["title"] == " ".join(r["title"].split())
        assert article[k]["pmcid"] == r.get("pmcid", "")
    for f, col in [("clinical", "narrow"), ("clinical2", "broad")]:
        studies = {
            r["protocolSection"]["identificationModule"]["nctId"]: r
            for r in load(f)["studies"]
        }
        assert set(studies) == selected(trial, col)
        for i, r in studies.items():
            assert ("resultsSection" in r) == (trial[i]["posted"] == "True")
            hit = bool(
                re.search(
                    r"myxoid chondrosarcoma|\bEMC\b",
                    json.dumps(r.get("resultsSection", {})),
                    re.IGNORECASE,
                )
            )
            assert hit == (trial[i]["result_term_hit"] == "1")

    def table(root):
        return [
            ["".join(x.itertext()).strip() for x in tr] for tr in root.findall(".//tr")
        ]

    root = ET.parse(path / "PMC8776602.2.xml")
    assert ["Extraskeletal myxoid chondrosarcoma", "3"] in table(root)
    body = " ".join("".join(root.find(".//body").itertext()).split())
    assert (
        "1 patient with extraskeletal myxoid chondrosarcoma (EMC)"
        in body.split("Confirmed partial responses to cabozantinib")[1][:400]
    )
    assert (
        "Multiple pulmonary nodules" in body
        and "PR after 10 cycles of therapy and remains on study after 99 cycles" in body
    )
    assert "54 patients evaluable" in body and "55 patients were enrolled" in body
    print("Cabozantinib, possible numbers evaluable:", [3 - i for i in range(2)])
    rows8 = table(ET.parse(path / "PMC10520347"))
    assert ["Extraskeletal myxoid chondrosarcoma", "1 (2)"] in rows8
    assert any(
        r[0].startswith("Other subtypes")
        and r[1:7] == ["7 (14)", "0", "1 (14)", "6 (86)", "0", "0"]
        for r in rows8
        if r
    )
    print("All archived inputs matched, including the anlotinib maintenance group.")


if __name__ == "__main__":
    main()
