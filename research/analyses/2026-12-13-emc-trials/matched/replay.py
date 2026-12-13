"""Matched study-level disclosure audit. Python stdlib. No network access."""

import argparse
import csv
import hashlib
import io
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGES = ("abstract", "body", "visual", "registry")
PROTOCOL = "17685e8bb93e649503996bc4ae6c83837834ebf0e193efed380c32948c3b8bf9"


def require(valid, msg):
    if not valid:
        raise ValueError(msg)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(name):
    return list(csv.DictReader((HERE / name).read_text(encoding="utf-8").splitlines()))


def cache_checks(cache, sources, cohorts):
    for k, m in sources.items():
        require(digest(cache / k) == m["sha256"], k)
    abstracts = {}
    for q in ET.parse(cache / "PM").findall(".//PubmedArticle"):
        abstracts[q.findtext(".//PMID")] = " ".join(
            " ".join(q.find(tag).itertext())
            for tag in [".//ArticleTitle", ".//Abstract"]
        )
    im = json.loads((cache / "IM2").read_bytes())["message"]
    abstracts[im["DOI"].upper()] = im["title"][0] + im["abstract"]
    named = {
        k
        for k, row in cohorts.items()
        if re.search(
            "extraskeletal myxoid chondrosarcoma",
            abstracts[row["index_id"].upper()],
            re.IGNORECASE,
        )
    }
    require(named == {"PAZ", "IM2", "JP", "CAB"}, "literal EMC names")
    for tag in ["JP", "IM1", "CAB", "SPA", "TNT", "ANL", "R15"]:
        root = ET.parse(cache / tag)
        require(
            root.findtext('.//article-id[@pub-id-type="pmid"]')
            == cohorts[tag]["index_id"],
            tag,
        )
    for k in [m for m in sources if m.startswith("US")]:
        d = json.loads((cache / k).read_bytes())
        require(
            d["protocolSection"]["identificationModule"]["nctId"] == "NCT" + k[2:], k
        )
        posted = d.get("hasResults", False)
        require(
            posted == (k[2:] in {"00642941", "00245102", "01755195", "02404441"}), k
        )
        if k != "US00642941":
            require(
                not re.search(
                    r"\bEMCS?\b|myxoid chondro|NR4A3",
                    str(d.get("resultsSection", "")),
                    re.IGNORECASE,
                ),
                k,
            )
            continue
        outcome = d["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][0]
        require("World Health Organization" in outcome["title"], "WHO")
        (group,) = [
            g["id"]
            for g in outcome["groups"]
            if "Extraskeletal Myxoid Chondrosarcoma" in g["title"]
        ]

        def select(items, group=group):
            (value,) = [int(m["value"]) for m in items if m["groupId"] == group]
            return value

        n = select(outcome["denoms"][0]["counts"])
        pct = select(outcome["classes"][0]["categories"][0]["measurements"])
        require((n, pct) == (11, 0), "R1507 posting")
    print(
        "Verified source bytes, abstract name screen, article linkage and registry checks."
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--cache", type=Path, help="Optional source directory with files named by id"
    )
    p.add_argument("--write", action="store_true", help="Regenerate comparison.csv")
    args = p.parse_args()
    require(digest(HERE / "protocol.md") == PROTOCOL, "protocol drift")
    src = {r["id"]: r for r in json.loads((HERE / "sources.json").read_bytes())}
    original = rows("cohorts.csv")
    linked = rows("versions.csv")
    records = {r["cohort"]: r for r in original}
    require(
        len(records) == len(original) == 10
        and len({r["registration"] for r in original}) == 9,
        "cohort key",
    )
    require(sum(r["group"] == "original" for r in original) == 3, "historical set")
    assessments = rows("assessment.csv")
    require(
        len(assessments) == len(records)
        and {r["cohort"] for r in assessments} == set(records),
        "clinical coverage",
    )
    for r in original + linked + assessments:
        require(set(r["sources"].split()) <= src.keys() and r["cohort"] in records, r)
    if args.cache:
        cache_checks(args.cache, src, records)

    def solve(
        case, subset, include_early=False, omit_disputed=False, allow_activity=False
    ):
        selected = [
            k for k, v in records.items() if subset == "all" or v["group"] == subset
        ]
        paths = {k: [records[k][s] for s in STAGES] for k in selected}
        if include_early:
            for r in linked:
                if r["cohort"] in paths and r["visibility"] == "E":
                    paths[r["cohort"]] = ["E"] * 4
        if omit_disputed and "R15" in paths:
            paths["R15"] = ["U", "U", "U", "C"]
        if allow_activity and "CAB" in paths:
            paths["CAB"][0] = "E"
        for k, v in paths.items():
            require(
                all(s in ("U", "C", "E") for s in v)
                and sorted(v, key="UCE".index) == v,
                k,
            )
        for j, stage in enumerate(STAGES):
            counts = [sum(v[j] == x for v in paths.values()) for x in "ECU"]
            gains = [k for k, v in paths.items() if v[j] == "E" and v[0] != "E"]
            writer.writerow(
                [case, subset, stage, len(paths), *counts, len(gains), " ".join(gains)]
            )

    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(
        [
            "reading",
            "set",
            "stage",
            "groups",
            "specific_category",
            "constraint_only",
            "unknown",
            "additional_specific_vs_abstract",
            "groups_gained",
        ]
    )
    for subset in ["all", "original", "additional"]:
        solve("index", subset)
    solve("linked_abstracts", "all", True)
    solve("quarantine_R1507", "all", omit_disputed=True)
    solve("linked_and_quarantine", "all", True, True)
    solve("generous_abstract_stress_test", "all", True, True, True)
    path = HERE / "comparison.csv"
    if args.write:
        path.write_bytes(out.getvalue().encode())
    require(out.getvalue() == path.read_text(encoding="utf-8"), "comparison drift")
    require(
        not any(round(100 * x / n) == 32 for n in range(1, 13) for x in range(n + 1)),
        "R1507 rounding",
    )
    print("Verified ten matched groups and cumulative comparisons.")


if __name__ == "__main__":
    main()
