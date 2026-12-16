"""Check the public study IDs offline and compare the downloaded trial pages if supplied."""

import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(__file__).parent
sources = json.loads((root / "sources.json").read_text())
first = "NCT03277924"
second = "NCT05804045"
for file, number in [("im", first), ("man", second)]:
    assert sources[file]["url"] == "https://clinicaltrials.gov/api/v2/studies/" + number
target = sources["saril199"]["url"]
assert target == "https://www.sarcoma-patients.org/immunosarc/"
assert sources["sari"]["url"].endswith("?s=immunosarc")
assert sources["copy18"]["url"].endswith("/maneuver-pimicotinib-absk021-tgct/")
assert all(
    r.get("error") or (r["bytes"] > 0 and len(r["sha256"]) == 64)
    for r in sources.values()
)
print("Verified distinct registry URLs and page manifest.")
if len(sys.argv) == 1:
    sys.exit(0)
from lxml import html

raw = Path(sys.argv[1])
for k, rec in sources.items():
    if "sha256" in rec:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == rec["sha256"], k


def record(k):
    return json.loads((raw / k).read_bytes())


def page(k):
    a = html.fromstring((raw / k).read_bytes())
    for tag in a.xpath("//script|//style|//footer|//nav|//header"):
        tag.drop_tree()
    text = " ".join(" ".join(a.xpath("//body//text()")).split()).replace("\u200b", "")
    return (
        text,
        a.xpath("//a/@href"),
        a.xpath("//title/text()")[0].replace("\u200b", ""),
    )


for query, expected in [("imlist", first), ("title", first), ("manlist", second)]:
    data = record(query)
    assert (
        data["totalCount"] == 1
        and data["studies"][0]["protocolSection"]["identificationModule"]["nctId"]
        == expected
    )

im, man = [record(k)["protocolSection"] for k in ("im", "man")]
for trial, ID, tag, phases, sponsor, status, date in [
    (
        im,
        first,
        "GEIS-52",
        ["PHASE1", "PHASE2"],
        "Grupo Espanol de Investigacion en Sarcomas",
        "COMPLETED",
        "2024-08-13",
    ),
    (
        man,
        second,
        "ABSK021-301",
        ["PHASE3"],
        "Abbisko Therapeutics Co, Ltd",
        "ACTIVE_NOT_RECRUITING",
        "2026-05-04",
    ),
]:
    assert trial["identificationModule"]["nctId"] == ID
    assert trial["identificationModule"]["orgStudyIdInfo"]["id"] == tag
    assert trial["designModule"]["phases"] == phases
    assert trial["sponsorCollaboratorsModule"]["leadSponsor"]["name"] == sponsor
    assert trial["statusModule"]["overallStatus"] == status
    assert trial["statusModule"]["lastUpdatePostDateStruct"]["date"] == date
assert (
    "extraskeletal myxoid chondrosarcoma"
    in im["eligibilityModule"]["eligibilityCriteria"].lower()
)
assert "Tenosynovial Giant Cell Tumor" in man["conditionsModule"]["conditions"]
assert "MANEUVER" in man["identificationModule"]["briefTitle"]
assert im["identificationModule"]["acronym"] == "ImmunoSarc"
for trial, drug in [(im, "Sunitinib"), (im, "Nivolumab"), (man, "Pimicotinib")]:
    assert any(
        med["name"].startswith(drug)
        for med in trial["armsInterventionsModule"]["interventions"]
    )
stem = im["identificationModule"]["briefTitle"].removeprefix("Trial of ")
body, links, title = page("saril199")
assert stem in title and title.startswith("ImmunoSarc:") and stem in body
assert (
    "Agents: Sunitinib Phase III Status Recruiting Sponsor Abbisko Therapeutics Co, Ltd"
    in body
)
assert (
    "Pimicotinib (ABSK021)" in body
    and "Confirmed Tenosynovial Giant Cell Tumor" in body
)
assert not re.search(r"extraskeletal|chondrosarcoma|\bEMC\b", body, re.IGNORECASE)
assert first not in body and all(first not in link for link in links)
assert any(
    second in unquote(link) and "MANEUVER" in unquote(link)
    for link in links
    if link.startswith("mailto:")
)


def registry(links):
    return [
        urlsplit(u).path
        for u in links
        if urlsplit(u).hostname in ("www.clinicaltrials.gov", "clinicaltrials.gov")
    ]


assert registry(links) == ["/study/" + second] * 3
other, refs, name = page("copy18")
assert (
    registry(refs) == registry(links)
    and "MANEUVER" in name
    and "Active, but not recruiting" in other
)
assert "Pimicotinib" in other
assert (
    record("api")["modified_gmt"].startswith("2023-12-06")
    and record("api")["link"] == target
)
assert target in page("sari")[1] and target in (raw / "sitem").read_text()
for f in ("listing0", "listing1"):
    txt, hrefs, _ = page(f)
    assert "Trial Name" in txt and not re.search(
        r"immunosarc|sunitinib", txt, re.IGNORECASE
    )
    assert not any("/immunosarc" in url for url in hrefs)
assert "especialmente en líneas de tratamiento tempranas" in page("dd2l1")[0]
print(
    "Verified conflicting title, phase, sponsor, disease, study contact and three registry links. No EMC-specific result."
)
