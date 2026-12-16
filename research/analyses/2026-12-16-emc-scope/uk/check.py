"""Cross-reference the UK expansion record and the three recruitment end dates."""

import hashlib
import json
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

here = Path(__file__).resolve().parent
data = json.loads((here / "sources.json").read_text())
trial = "NCT03277924"
eud = "2016-004040-10"
iras = "276789"
dates = {"Italy": "2024-02-07", "Spain": "2024-06-30", "UK listing": "2024-06-28"}
assert max(date.fromisoformat(x) for x in dates.values()) < date(2024, 7, 1)
assert data["im"]["url"].endswith("/" + trial)
for k in data:
    assert data[k].get("error") or len(data[k]["sha256"]) == 64
assert data["hrapr"]["url"].startswith("https://www.hra.nhs.uk/")
assert data["ukcan"]["url"].startswith("https://www.cancerresearchuk.org/")
print("Three listed end dates precede July 2024. No person-level date inferred.")


def check(raw):
    import pymupdf
    from lxml import etree, html

    for k, meta in data.items():
        if meta.get("sha256"):
            assert (
                hashlib.sha256((raw / k).read_bytes()).hexdigest() == meta["sha256"]
            ), k

    def j(k):
        return json.loads((raw / k).read_bytes())

    def page(k):
        d = html.fromstring((raw / k).read_bytes())
        for tag in d.xpath("//header|//footer|//script|//style|//nav"):
            tag.drop_tree()
        return " ".join(" ".join(d.itertext()).split())

    def locs(k):
        return etree.parse(str(raw / k)).xpath('//*[local-name()="loc"]/text()')

    def paper(k):
        return " ".join(
            " ".join(etree.parse(str(raw / k)).xpath("//abstract//text()")).split()
        )

    for k in ("h0", "h1", "h4", "uhr", "f10"):
        assert "1 record for" in page(k)
        links = html.fromstring((raw / k).read_bytes()).xpath("//a/@href")
        assert urlsplit(data["hrapr"]["url"]).path in links

    h = page("hrapr")
    for f in [
        trial,
        eud,
        "IRAS ID " + iras,
        "20/LO/0978",
        "10 Dec 2020",
        "Protocol V11.0",
        "50% of patients free of progression at 6 months",
        "recruitment period until January 2025",
        "Cohort 7 and Cohort 8 will not open or recruit in the UK",
        "Cohort 1-6",
        "Spain, Italy and UK",
    ]:
        assert f in h, f

    urls = locs("cr1") + locs("cr2")
    assert [s for s in urls if "immunosarc" in s] == [data["ukcan"]["url"]]
    u = page("ukcan")
    for f in [
        "ImmunoSarc2",
        "Status: Closed",
        "Recruitment start: 6 October 2021 Recruitment end: 28 June 2024",
        "03 Jun 2026",
        "17861",
        "University College London Hospitals",
        "Jon Moulton Charity Trust",
        "hope to add results",
    ]:
        assert f in u, f
    metadata = (raw / "ukcan").read_text().replace(chr(92), "")
    for f in [
        '"trialSearchKeywords":"' + eud + ", IRAS: " + iras,
        "extra skeletal myxoid chondrosarcoma",
        '"recruitmentEnd":"' + dates["UK listing"] + '"',
    ]:
        assert f in metadata, f
    with pymupdf.open(raw / "contract_11.pdf") as d:
        assert "University College London Hospitals" in " ".join(
            d[0].get_text().split()
        )
        assert "2.- Extraskeletal myxoid chondrosarcoma (EMC)" in " ".join(
            d[7].get_text().split()
        )
    current = j("im")["protocolSection"]
    assert current["identificationModule"]["nctId"] == trial
    assert (
        len(
            [
                x
                for x in current["contactsLocationsModule"]["locations"]
                if x["country"] == "United Kingdom"
            ]
        )
        == 1
    )
    assert current["statusModule"]["completionDateStruct"]["date"] == dates["Spain"]
    eu = j("ctis")
    assert '"shortTitle": "GEIS-52"' in json.dumps(eu)
    events = eu["events"]["trialEvents"]
    assert {
        x["mscName"]: item["date"]
        for x in events
        for item in x["events"]
        if item["notificationType"] == "END_OF_RECRUITMENT"
    } == {k: dates[k] for k in ["Spain", "Italy"]}
    assert (
        "accrued from May 2020 to July 2024 in 9 centres from Spain, Italy and UK"
        in j("source")["message"]["abstract"]
    )
    assert "6-month progression-free survival rate was 48%" in paper("article")
    for k in [
        "ucl1874",
        "ucl1875",
        "ucl2163",
        "ucl2165",
        "uclposter",
        "f11",
        "f12",
        "f13",
    ]:
        assert data[k]["url"] in locs("uclh")
        assert not any(
            q.lower() in page(k).lower()
            for q in [trial, eud, "Immunosarc", "GEIS-52", "extraskeletal"]
        )
    assert "StrateGIST" in page("ucl1875")
    assert not any(
        "immunosarc" in s.lower() for k in ["s0", "s1", "s2", "s3"] for s in locs(k)
    )
    assert all("The Trial requested was not found" in page(k) for k in ("eug", "euk"))
    assert (
        len(j("moulsarc")["results"]) == 1
        and "focused ultrasound" in j("moulsarc")["results"][0]["title"]
    )
    print("IRAS, EudraCT, trial record, protocol, UK dates and site checks passed.")


if __name__ == "__main__" and len(sys.argv) > 1:
    check(Path(sys.argv[1]))
