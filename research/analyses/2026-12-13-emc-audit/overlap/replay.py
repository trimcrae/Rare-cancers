"""Recalculate aggregate overlap bounds. Optional --fetch verifies archive files and structured rows."""

import argparse
import csv
import hashlib
import io
import json
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--fetch", action="store_true")
parser.add_argument("--write", action="store_true")
parser.add_argument("--cache", type=Path)
opt = parser.parse_args()
if not __debug__:
    raise RuntimeError("Run without -O to enable integrity checks.")
sources = json.loads((here / "sources.json").read_text())
with (here / "evidence.csv").open() as handle:
    rows = list(csv.DictReader(handle))
assert len({s["id"] for s in sources}) == len(sources)
assert all(row["source"] in {s["id"] for s in sources} for row in rows)
by_group = {row["cohort_or_table"]: row for row in rows}


def n(group, field="emc_reported"):
    return int(by_group[group][field])


def verify(s):
    if s["location"] == "Search snapshot":
        return
    f = opt.cache / s["file"] if opt.cache else None
    if f and f.exists():
        data = f.read_bytes()
    else:
        with urlopen(s["url"], timeout=120) as r:
            data = r.read()
    if hashlib.sha256(data).hexdigest() != s["sha256"]:
        raise ValueError("Source bytes changed. Inspect " + s["id"])
    if f and not f.exists():
        f.write_bytes(data)
    if s["file"] == "trials.json":
        study = json.loads(data)["protocolSection"]
        assert study["identificationModule"]["nctId"] == s["id"]
        assert any(
            x["city"] == "Padova" and x["facility"] == "Istituto Oncologico Veneto"
            for x in study["contactsLocationsModule"]["locations"]
        )
    if not s["file"].endswith(".xml"):
        return
    tree = ET.fromstring(data)
    ids = [x.text for x in tree.iter("article-id")]
    assert s["id"] in ids
    table = [
        [" ".join("".join(cell.itertext()).split()) for cell in row]
        for row in tree.iter("tr")
    ]
    # Shared parent trial citations corroborate the cohort lineage. Citation
    # alone is not evidence of reuse. See the Methods and arm counts.
    if s["id"] in {"PMC4828789", "PMC4946242", "PMC5553952", "PMC7286446"}:
        literature = {
            i.text for i in tree.iter("pub-id") if i.attrib.get("pub-id-type") == "pmid"
        }
        assert "25795406" in literature
        if s["id"] in {"PMC5553952", "PMC7286446"}:
            assert "26845175" in literature
    if s["id"] == "PMC7308468":
        assert ["Trabectedin", str(n("second_line")), "66%"] in table
        assert (
            "three patients received trabectedin, with two patients experiencing stable disease"
            in " ".join(tree.itertext())
        )
    if s["id"] == "PMC9780071":
        r = next(r for r in table if r[0] == "EMC")
        assert [int(r[i].split()[0]) for i in [2, 4, 5]] == [
            n("post_hoc", "stable"),
            n("post_hoc", "progressive"),
            n("post_hoc"),
        ]
        assert ["Patients (n)", "Enrolled patients; n=36"] in table
        assert ["Metastatic", "35 (97.2%)"] in table
        assert ["No. of lines of prior chemotherapy", "1 line", "23 (63.9%)"] in table
    if s["id"] == "PMC4828789":
        assert [
            "Extraskeletal myxoid chondrosarcoma",
            "2",
            str(n("pathology")),
            "1",
            "1",
            "0",
        ] in table
    if s["id"] == "PMC4946242":
        assert sum(len(r) > 4 and r[1] == "EMCS" and r[4] == "SD" for r in table) == n(
            "treated_subgroup", "stable"
        )
    if s["id"] == "PMC7286446":
        r = next(
            r for r in table if r[0].startswith("Extraskeletal myxoid chondrosarcoma,")
        )
        assert [int(x.split()[0]) for x in r[1:]] == [
            n("pooled_2020"),
            n("treated_subgroup"),
            0,
        ]
    if s["id"] == "PMC12398172":
        assert "two received trabectedin" in " ".join(tree.itertext())


def save(name, seq):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=seq[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(seq)
    if opt.write:
        (here / name).write_text(out.getvalue())
    elif (here / name).read_text() != out.getvalue():
        raise ValueError("Replay differs from " + name)


if opt.fetch:
    if opt.cache:
        opt.cache.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(verify, sources))


# TrObs margins from Table 1. Determine how many of three EMC cases can
# simultaneously have one prior line and metastatic disease, with no linkage.
def bounds(a, b, total):
    return max(0, a + b - total), min(a, b)


a = n("post_hoc")
b = n("second_line")
c = n("parent_explicit_label")
joint_min, joint_max = bounds(23, 35, 36)
eligible = set()
for joint in range(joint_min, joint_max + 1):
    low, high = bounds(joint, a, 36)
    eligible.update(range(low, high + 1))
assert sorted(eligible) == [0, 1, 2, 3]
out = []
for definition, left, right in [
    ("TrObs_post_hoc_vs_second_line", a, b),
    ("TrObs_parent_label_vs_second_line", c, b),
    ("Japan_trial_vs_registry", n("treated_subgroup"), n("synchronous_trabectedin")),
]:
    for overlap in range(min(left, right) + 1):
        unique = left + right - overlap
        out.append(
            {
                "scenario": definition,
                "shared_people": overlap,
                "distinct_people": unique,
                "excess_if_added": overlap,
            }
        )
save("bounds.csv", out)
# Sensitivity only. Assume an identical course and preserve classifications.
sd1 = n("post_hoc", "stable")
sd2 = n("second_line", "stable")
matches = []
for same_sd in range(min(sd1, sd2) + 1):
    for same_other in range(min(a - sd1, b - sd2) + 1):
        matches.append(
            {
                "shared_courses": same_sd + same_other,
                "shared_stable": same_sd,
                "shared_other": same_other,
                "distinct_courses": a + b - same_sd - same_other,
                "distinct_stable_records": sd1 + sd2 - same_sd,
            }
        )
save(
    "conditional.csv",
    sorted(matches, key=lambda m: (m["shared_courses"], m["shared_stable"])),
)
jp = [int(r["emc_reported"]) for r in rows if r["family"] == "Japan_trial"]
assert len(jp) == 4 and len(set(jp)) == 1
print("Japan trial reports", sum(jp), "entries for", jp[0], "participants")
print("EMC cases compatible with both prior-line and stage margins", sorted(eligible))
print("Verified aggregate overlap scenarios")
