"""Reconcile two stages of coding, with optional verification of cached inputs."""

import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SURVEY = HERE.parents[1] / "2026-12-13-emc-trials" / "survey"


def digest(b):
    return hashlib.sha256(b).hexdigest()


def read(file):
    with file.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def repeat(archive=None):
    rows = read(HERE / "assessments.csv")
    assert len(rows) == len({r["pmcid"] for r in rows}) == 44
    assert [int(r["order"]) for r in rows] == list(range(1, 45))
    # Recreate the records saved before the deeper pass and before comparison.
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    first = list(rows[0])[:5]
    w.writerow(first)
    w.writerows([r[k] for k in first] for r in rows)
    assert (
        digest(out.getvalue().encode())
        == "60e2f97a403d9c61cd62ac1f33312f79511b4e0b843008ee54469f40dbc3ef85"
    )
    deeper = "".join(
        "|".join(r[k] for k in ("deep", "location", "reason")) + "\n" for r in rows
    )
    assert (
        digest(deeper.encode())
        == "ecfcd9de927cbcd69ef0919a2d5f3b24590109202e86b3d1b125a7173a26f59d"
    )
    assert all(r["abstract"] == r["earlier_abstract"] for r in rows)
    assert [r["pmcid"] for r in rows if r["deep"] != r["earlier_deep"]] == [
        "PMC9187109"
    ]
    assert Counter(r["deep"] for r in rows) == {"E": 5, "C": 6, "Q": 1, "-": 32}

    def exact(col):
        return {int(r["order"]) for r in rows if r[col] == "E"}

    assert exact("abstract") == {20}
    assert exact("deep") == {3, 18, 20, 23, 27}
    assert exact("earlier_deep") == {3, 18, 20, 23, 27, 33}
    assert len(exact("deep") - {3}) == 4
    # Li Fig. 3A, from top to bottom. The fifth bar is the unique EMC color.
    li = [
        "SD",
        "SD",
        "SD",
        "PR",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "SD",
        "NE",
        "SD",
        "PD",
        "SD",
        "SD",
        "PD",
        "PD",
        "SD",
        "PD",
        "NE",
        "PD",
        "PD",
        "PD",
        "NE",
        "PD",
        "NE",
        "NE",
    ]
    assert Counter(li) == {"SD": 26, "PR": 1, "PD": 8, "NE": 5}
    assert li[4] == "SD"
    print(
        "44 paired rereads. Original 1 to 6, stricter 1 to 5, explicit text and tables 0 to 4."
    )
    if not SURVEY.exists() and archive is None:
        return
    frame = {r["pmcid"]: r for r in read(SURVEY / "frame.csv")}
    assert {r["pmcid"] for r in rows} == {
        k
        for k, v in frame.items()
        if v["core"] == "1" and "1" in [v["content_hit"], v["title_abstract_hit"]]
    }
    for r in rows:
        orig = frame[r["pmcid"]]
        assert orig["pmid"] == r["pmid"] and orig["file"] == r["body_file"]
        if r["deep"] == "E":
            assert orig["prior59"] == "1"
    if archive is None:
        return
    from lxml import etree as et
    from lxml import html

    def fetch(p, meta):
        raw = p.read_bytes()
        assert digest(raw) == meta["sha256"], p
        return raw

    def text(nodes):
        return " ".join("".join(x.itertext()) for x in nodes)

    raw = archive / "core" / "raw"
    pub = {}
    for key, meta in json.loads((SURVEY / "queries.json").read_text()).items():
        if not re.fullmatch(r"pub[0-9]+", key):
            continue
        for art in et.fromstring(fetch(raw / key, meta)).xpath("//PubmedArticle"):
            pub[art.findtext("MedlineCitation/PMID")] = text(
                art.xpath(".//ArticleTitle|.//AbstractText")
            )
    broad = re.compile(
        r"chondr|extra[- ]?ske|\b(?:e[ -]?s?m[ -]?cs?|emc[h]?s|NR4A[ -]?3|CHN|NOR[- ]?1|TEC)\b",
        re.IGNORECASE,
    )
    assert {int(r["order"]) for r in rows if broad.search(pub[r["pmid"]])} == {
        11,
        20,
        21,
        24,
        27,
        29,
        31,
        35,
    }
    assert "others in the trabectedin group showed stable disease" in pub["27418251"]
    excerpts = {
        3: "SD, n (%) 26 (65.0)",
        18: "extraskeletal myxoid chondrosarcoma (n=1)",
        20: "EMCS 15.6 13.0 SD",
        23: "Extraskeletal myxoid chondrosarcoma SD 1",
        27: "He experienced a PR after 10 cycles",
        33: "best response of target lesion by RECIST 1.1",
    }
    for r in rows:
        body = fetch(raw / r["body_file"], frame[r["pmcid"]])
        i = int(r["order"])
        if i in excerpts:
            root = (
                html.fromstring(body)
                if r["body_file"].endswith("ht")
                else et.fromstring(body)
            )
            assert excerpts[i] in " ".join(" ".join(root.itertext()).split()), i
    for name, meta in json.loads((HERE / "sources.json").read_text()).items():
        data = fetch(archive / name, meta)
        if name.endswith("NCT01154452"):
            m = json.loads(data)["resultsSection"]["outcomeMeasuresModule"][
                "outcomeMeasures"
            ][2]
            assert "target lesions" in m["description"]
            assert [r["value"] for r in m["denoms"][0]["counts"][:2]] == ["3", "3"]
    print(
        "Verified 44 body hashes, indexed screening terms, targeted passages, images and registry."
    )


if __name__ == "__main__":
    repeat(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
