"""Test the alternate PMC XML route against every previously missing body."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parents[1] / "2026-12-16-emc-systematic/bodies/locations.csv"
PILOT = {
    "PMC10646632": "no",
    "PMC10064283": "no",
    "PMC10797984": "yes",
    "PMC7489365": "yes",
}
N = 358
BATCH = 30


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def requests(items):
    """Map requested IDs by batch. The service can reorder the results."""
    result = {}
    labels = [f"batch{i}" for i in range(0, N, BATCH)]
    assert set(items) == {"pilot", *labels}
    for name in [*labels, "pilot"]:
        source = items[name]
        assert source["status"] == 200 and source["mime"] == "text/xml"
        assert len(source["sha256"]) == 64 and source["bytes"] > 0
        url = urlsplit(source["url"])
        assert (url.netloc, url.path) == (
            "eutils.ncbi.nlm.nih.gov",
            "/entrez/eutils/efetch.fcgi",
        )
        query = parse_qs(url.query)
        assert (
            query["db"] == ["pmc"]
            and query["retmode"] == ["xml"]
            and "rettype" not in query
        )
        ids = ["PMC" + x for x in query["id"][0].split(",")]
        assert len(set(ids)) == len(ids)
        if name == "pilot":
            assert set(ids) == set(PILOT)
            continue
        assert len(ids) == min(BATCH, N - len(result))
        for pmcid in ids:
            assert pmcid not in result
            result[pmcid] = name
    assert len(result) == N and set(PILOT).intersection(result) == {"PMC10646632"}
    return result


def extract(raw, name, source):
    data = (raw / name).read_bytes()
    assert (
        len(data) == source["bytes"]
        and hashlib.sha256(data).hexdigest() == source["sha256"]
    ), name
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    root = ET.fromstring(data, parser=parser)
    assert root.tag == "pmc-articleset"
    rows = {}
    for node in root:
        assert node.tag == "article"
        ids = {
            x.get("pub-id-type"): x.text
            for x in node.findall("front/article-meta/article-id")
        }
        pmc = ids["pmcid"]
        assert pmc not in rows
        available = any(
            "".join(x.itertext()).strip()
            for x in node.findall("front/article-meta/abstract")
        )
        restricted = any(
            x.tag is ET.Comment
            and "does not allow downloading of the full text in XML" in (x.text or "")
            for x in node
        )
        rows[pmc] = {
            "batch": name,
            "pmcid": pmc,
            "record": "PMID:" + ids["pmid"] if ids.get("pmid") else pmc,
            "version": ids["pmcid-ver"],
            "type": node.get("article-type", ""),
            "xml_restriction": "yes" if restricted else "no",
            "abstract": "yes" if available else "no",
            "body": "yes" if node.find(".//body") is not None else "no",
            "tables": str(len(node.findall(".//table-wrap"))),
            "link": f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/",
        }
    return rows


def replay(raw, items, requested, prior):
    control = extract(raw, "pilot", items["pilot"])
    assert {key: r["body"] for key, r in control.items()} == PILOT
    found = {}
    for name in dict.fromkeys(requested.values()):
        batch = extract(raw, name, items[name])
        assert set(batch) == {key for key, b in requested.items() if b == name}
        found.update(batch)
    key = "PMC10646632"
    assert {**control[key], "batch": requested[key]} == found[key]
    return [{"prior_access": prior[key], **found[key]} for key in requested]


def prior_requests(prior):
    """Distinguish the changed request parameter from a genuinely new source."""
    batches = json.loads(PREVIOUS.with_name("sources.json").read_bytes())["batches"]
    earlier = []
    for info in batches.values():
        url = urlsplit(info["url"])
        if url.path != "/entrez/eutils/efetch.fcgi":
            continue
        query = parse_qs(url.query)
        assert query["db"] == ["pmc"] and query["rettype"] == ["full"]
        earlier.extend("PMC" + key for key in query["id"][0].split(","))
    assert len(earlier) == len(set(earlier)) == 346
    assert set(earlier).intersection(prior) == {
        k for k, access in prior.items() if access == "unavailable"
    }


def main():
    args = sys.argv[1:]
    create = args[:1] == ["--create"]
    assert (create and len(args) == 2 and PREVIOUS.exists()) or (
        not create and len(args) <= 1
    )
    items = json.loads((HERE / "sources.json").read_bytes())["items"]
    requested = requests(items)
    dest = HERE / "coverage.csv"
    if PREVIOUS.exists():
        previous = [r for r in read(PREVIOUS) if r["access"] != "body"]
        assert [r["pmcid"] for r in previous] == list(requested)
        prior = {r["pmcid"]: r["access"] for r in previous}
        prior_requests(prior)
    else:
        prior = {r["pmcid"]: r["prior_access"] for r in read(dest)}
    if args:
        rebuilt = replay(Path(args[-1]), items, requested, prior)
        if create:
            with dest.open("w", encoding="utf-8", newline="") as out:
                writer = csv.DictWriter(
                    out, fieldnames=list(rebuilt[0]), lineterminator="\n"
                )
                writer.writeheader()
                writer.writerows(rebuilt)
        assert rebuilt == read(dest)
    rows = read(dest)
    assert [(r["pmcid"], r["batch"]) for r in rows] == list(requested.items())
    assert len({r["record"] for r in rows}) == N
    if PREVIOUS.exists():
        for r, p in zip(rows, previous, strict=True):
            assert r["record"] == p["record"] and r["version"] == p["current"]
            assert r["link"] == p["link"] and r["prior_access"] == p["access"]
    for r in rows:
        assert r["link"] == f"https://pmc.ncbi.nlm.nih.gov/articles/{r['pmcid']}/"
        assert r["version"].split(".")[0] == r["pmcid"]
        assert r["body"] == "no" and r["tables"] == "0"
    totals = Counter(
        (r["prior_access"], r["xml_restriction"], r["abstract"]) for r in rows
    )
    assert totals == {
        ("unavailable", "yes", "yes"): 317,
        ("unavailable", "yes", "no"): 24,
        ("incomplete", "no", "yes"): 1,
        ("incomplete", "no", "no"): 16,
    }
    assert {r["pmcid"] for r in rows if r["type"] == "correction"} == {
        "PMC3578238",
        "PMC8451045",
    }
    print(
        "PMC alternate XML route:",
        len(rows),
        "records, 318 abstracts, 0 bodies,",
        totals,
    )
    print("Archive and pilot checked" if args else "Offline checks passed")


if __name__ == "__main__":
    main()
