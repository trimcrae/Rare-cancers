"""Validate paired AI title/abstract votes. The archive never supplies vote labels."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
SCREEN = HERE.parent / "screen"
PREVIOUS = HERE.parents[1] / "2026-12-16-emc-systematic"
READERS = (
    ("ultrasound", "diffusion"),
    ("reconstruction", "margins"),
    ("exposure", "brachy"),
)
MISSING = "34700853"


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fetch_index(raw):
    """Recover the set even offline, then check the XML and availability when supplied."""
    sources = json.loads((HERE / "sources.json").read_bytes())
    if PREVIOUS.exists():
        assert sources == json.loads((PREVIOUS / "metadata/sources.json").read_bytes())
    requests = []
    abstracts = {}
    assert sorted(sources) == [f"pm{i:04}.xml" for i in range(0, 1850, 100)]
    for name, info in sorted(sources.items()):
        url = urlsplit(info["url"])
        query = parse_qs(url.query)
        assert (url.netloc, url.path) == (
            "eutils.ncbi.nlm.nih.gov",
            "/entrez/eutils/efetch.fcgi",
        )
        assert query["db"] == ["pubmed"] and query["retmode"] == ["xml"]
        ids = query["id"][0].split(",")
        assert len(ids) == min(100, 1850 - len(requests)) and len(info["sha256"]) == 64
        requests.extend(ids)
        if raw:
            data = (raw / name).read_bytes()
            assert hashlib.sha256(data).hexdigest() == info["sha256"], name
            returned = ET.fromstring(data)
            assert [x.findtext(".//PMID") for x in returned] == [
                i for i in ids if i != MISSING
            ]
            for item in returned:
                a = item.find(".//Abstract")
                available = a is not None and bool("".join(a.itertext()).strip())
                abstracts[item.findtext(".//PMID")] = "yes" if available else "no"
    assert len(requests) == len(set(requests)) == 1850 and MISSING in requests
    received = [i for i in requests if i != MISSING]
    if raw:
        assert list(abstracts) == received
        assert Counter(abstracts.values()) == {"yes": 1768, "no": 81}
    if PREVIOUS.exists():
        linked = read(PREVIOUS / "metadata/linked.csv")
        assert [x["pmid"] for x in linked] == received
        if raw:
            assert abstracts == {row["pmid"]: row["abstract"] for row in linked}
    return set(received), abstracts


def ingest(rows, path):
    """Merge pre-existing manual codes without changing disagreements."""
    entries = {}
    for pair in READERS:
        for reader in pair:
            items = read(path / reader / "abstract.csv")
            assert len(items) == len({x["rank"] for x in items})
            for item in items:
                entries[reader, item["rank"], item["pmid"]] = item["code"]
    merged = []
    for row in rows:
        rank = row["rank"]
        pmid = row["record"].removeprefix("PMID:")
        pair = READERS[(int(rank) - 1) // 50]
        first, second = (entries.pop((reader, rank, pmid)) for reader in pair)
        merged.append(
            {
                "rank": rank,
                "pmid": pmid,
                "abstract": row["abstract"],
                "first_reader": pair[0],
                "first": first,
                "second_reader": pair[1],
                "second": second,
            }
        )
    assert not entries and len(merged) == 117
    with (HERE / "votes.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(merged[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(merged)


def main():
    args = sys.argv[1:]
    create = args[:1] == ["--create"]
    assert (create and len(args) == 2) or (not create and len(args) <= 1)
    raw = Path(args[0]) if args and not create else None
    received, abstracts = fetch_index(raw)
    walk = read(SCREEN / "crosswalk.csv")
    assigned = [w for w in walk if w["linked_signal"]]
    assert len(walk) == 150 and len(assigned) == 117
    assert assigned == [
        w for w in walk if w["record"].removeprefix("PMID:") in received
    ]
    assert assigned == [w for w in walk if w["prior_stage"] == "pending"]
    if create:
        ingest(assigned, Path(args[1]))
    votes = read(HERE / "votes.csv")
    decisions = {x["rank"]: x for x in read(SCREEN / "decisions.csv")}
    pairs = Counter()
    clinical = Counter()
    flagged = []
    differences = {}
    assert len({x["pmid"] for x in votes}) == 117
    for row, v in zip(assigned, votes, strict=True):
        rank = v["rank"]
        assert rank == row["rank"] and row["record"] == "PMID:" + v["pmid"]
        assert v["abstract"] == row["abstract"]
        if raw:
            assert v["abstract"] == abstracts[v["pmid"]]
        assert (v["first_reader"], v["second_reader"]) == READERS[(int(rank) - 1) // 50]
        assert {v["first"], v["second"]} <= set("PSHLUDC")
        pair = v["first"] + v["second"]
        pairs[pair] += 1
        if v["first"] != v["second"]:
            differences[rank] = pair
        full = decisions[rank]
        assert full["record"] == row["record"]
        if full["code"] == "P":
            clinical[pair] += 1
            if pair == "LL":
                flagged.append(rank)
            assert row["linked_signal"] == "check_body"
    assert flagged == ["99", "114", "129"]
    assert differences == {"6": "LU", "144": "UL"}
    assert pairs == {"UU": 62, "LL": 30, "DD": 15, "SS": 8, "LU": 1, "UL": 1}
    assert clinical == {"UU": 31, "LL": 3, "UL": 1}
    assert [v["rank"] for v in votes if v["abstract"] == "no"] == ["3", "140"]
    assert Counter(w["linked_signal"] for w in assigned) == {
        "check_body": 116,
        "read": 1,
    }
    print("Paired title/abstract screens:", len(votes), pairs)
    print("Later routed to clinical review:", sum(clinical.values()), clinical)
    print("Archive checked" if raw else "Offline checks passed")


if __name__ == "__main__":
    main()
