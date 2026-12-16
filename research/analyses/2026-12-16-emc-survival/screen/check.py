"""Replay the 270 paired title and abstract decisions, optionally against archived sources."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
P = HERE.parents[1] / "2026-12-16-emc-systematic"
L = HERE.parents[1] / "2026-12-16-emc-recurrence"
WORKERS = (("young", "posthoc"), ("imaging", "radiomics"), ("apatinib", "death"))
RESCUE = "34700853"


def read(path):
    with path.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def votes(roster, decisions):
    v = read(HERE / "votes.csv")
    assert len(v) == 540 and Counter(t["reader"] for t in v) == {
        r: 90 for pair in WORKERS for r in pair
    }
    assert len(roster) == len(decisions) == len({r["record"] for r in roster}) == 270
    assert Counter(r["stratum"] for r in roster) == {
        "addition": 27,
        "recheck": 39,
        "rescue": 1,
        "language": 10,
        "signal": 22,
        "title": 171,
    }
    assert Counter(r["abstract"] for r in roster) == {"yes": 256, "no": 14}
    assert Counter(r["language"] for r in roster) == {
        "eng": 260,
        "fre": 3,
        "chi": 2,
        "ita": 2,
        "rus": 1,
        "pol": 1,
        "jpn": 1,
    }
    code_diff = set()
    mat_diff = set()
    for i, (t, d) in enumerate(zip(roster, decisions, strict=True), 1):
        assert str(i) == t["rank"] == d["rank"] and t["record"] == d["record"]
        x = [r for r in v if r["rank"] == str(i)]
        assert tuple(r["reader"] for r in x) == WORKERS[(i - 1) % 3]
        c, m = d["code_pair"], d["material_pair"]
        assert (
            c == "".join(r["code"] for r in x)
            and len(c) == 2
            and set(c) <= set("PSHCUDL")
        )
        assert (
            m == "".join(r["material"] for r in x)
            and len(m) == 2
            and set(m) <= set("MN?")
        )
        if c[0] != c[1]:
            code_diff.add(i)
        if m[0] != m[1]:
            mat_diff.add(i)
        old = d["prior_pair"]
        assert bool(old) == (t["stratum"] == "recheck")
        if old:
            assert len(old) == 2 and old[0] != old[1]
        route, _, tag = d["route"].partition("+")
        assert route in {
            "uncertain",
            "context",
            "notice",
            "comment",
            "historical",
            "historical_hybrid",
            "clinical_check",
            "secondary_check",
            "revision",
            "hybrid",
            "secondary",
            "laboratory",
        }
        assert tag == (
            "research"
            if "M" in m
            else "check_material"
            if "?" in m or "L" in old + c
            else ""
        )
        assert len(d["rationale"]) > 28
    assert (len(code_diff), len(mat_diff), len(code_diff | mat_diff)) == (19, 19, 29)
    assert len(code_diff & set(range(28, 67))) == 5
    assert Counter(r["material_pair"] for r in decisions) == {
        "MM": 16,
        "??": 63,
        "?N": 18,
        "N?": 1,
        "NN": 172,
    }
    assert Counter(r["code_pair"] for r in decisions) == {
        "UU": 130,
        "DD": 86,
        "LL": 16,
        "SS": 12,
        "UD": 9,
        "LU": 4,
        "PP": 4,
        "DU": 3,
        "HH": 2,
        "CC": 1,
        "US": 1,
        "HP": 1,
        "LD": 1,
    }
    for i, s in {
        20: "notice",
        32: "revision+research",
        33: "notice+research",
        43: "historical_hybrid+research",
        95: "uncertain+check_material",
        97: "revision",
    }.items():
        assert decisions[i - 1]["route"] == s


def membership(roster, decisions, language):
    # No prior title vote or route is inferred from a retrieval keyword.
    expected = []

    def add(row, stratum):
        pm = row["pmid"]
        expected.append(("PMID:" + pm if pm else row["key"], stratum, row["title"]))

    for r in read(L / "additions/records.csv"):
        if r["disposition"] != "existing_alias":
            add(r, "addition")
    pub = {
        r["pmid"]: r for r in read(P / "search/records.csv") if r["route"] == "PubMed"
    }
    prior = {}
    for r in read(P / "screening/decisions.csv"):
        if r["first"] != r["second"]:
            add(pub[r["pmid"]], "recheck")
            prior["PMID:" + r["pmid"]] = r["first"] + r["second"]
    assert all(d["prior_pair"] == prior.get(d["record"], "") for d in decisions)
    add(next(r for r in read(P / "inventory.csv") if r["pmid"] == RESCUE), "rescue")
    early = {r["record"] for r in read(L / "screen/crosswalk.csv")}
    linked = read(P / "metadata/linked.csv")
    pending = [r for r in linked if "PMID:" + r["pmid"] not in early]
    assert len(linked) == 1849 and len(pending) == 1732

    def tier(r):
        # The non-English stratum is independently checked for all records in archive mode.
        if language.get(r["pmid"], "eng") != "eng":
            return "language"
        if r["signal"] == "read":
            return "signal"
        if re.search(
            "sarcoma|chondroid|extraskelet|NR4A3|myxoid", r["title"], re.IGNORECASE
        ):
            return "title"
        return "other"

    for k in ["language", "signal", "title", "other"]:
        for r in pending:
            if len(expected) < 270 and tier(r) == k:
                add(r, k)
    assert expected == [(r["record"], r["stratum"], r["title"]) for r in roster]
    current = {r["record"] for r in roster}
    assert not early & current
    left = [r for r in pending if "PMID:" + r["pmid"] not in current]
    assert len(left) == 1529 and all(r["signal"] == "check_body" for r in left)
    assert sum(r["abstract"] == "yes" for r in left) == 1461
    print(
        "Prior membership and retrieval order checked. Linked titles pending", len(left)
    )


def archived(raw, roster, src):
    import pymupdf
    from lxml import html

    articles = {}
    lang = {}
    for name, receipt in src.items():
        path = raw / name
        assert digest(path) == receipt["sha256"], name
        if not name.endswith(".xml"):
            continue
        requested = set(parse_qs(urlsplit(receipt["url"]).query)["id"][0].split(","))
        got = set()
        for e in ET.parse(path).getroot():
            pm = e.findtext(".//PMID")
            assert pm not in got
            got.add(pm)
            lang[pm] = e.findtext(".//Language") or ""
            ab = e.find(".//Abstract")
            txt = " ".join(ab.itertext()) if ab is not None else ""
            title = "".join(e.find(".//ArticleTitle").itertext())
            articles[(name, "PMID:" + pm)] = (txt, lang[pm], title)
            if pm in ("34216030", "40647565"):
                target = {"34216030": "31020999", "40647565": "39941773"}[pm]
                assert (
                    e.findtext('.//CommentsCorrections[@RefType="ErratumFor"]/PMID')
                    == target
                )
        assert got == requested - ({RESCUE} if name == "linkedpm1100.xml" else set())
    item = json.loads((raw / "rescue").read_text())["resultList"]["result"][0]
    assert item["pmid"] == RESCUE and item["source"] == "MED"
    articles[("rescue", "PMID:" + RESCUE)] = (
        re.sub("<.*?>", " ", item["abstractText"]),
        "eng",
        item["title"],
    )
    for key, name in [
        ("10.5603/ocp.100872", "c2.pdf"),
        ("10.20473/joints.v15i1.2026.56-67", "c5.pdf"),
    ]:
        with pymupdf.open(raw / name) as pdf:
            ab = " ".join(
                b[4]
                for b in pdf[0].get_text("blocks")
                if (
                    b[0] > 180 and 330 < b[1] < 465
                    if name == "c2.pdf"
                    else 280 < b[1] < 302 and len(b[4]) > 200
                )
            )
        assert len(ab) > 450
        articles[(name, key)] = (ab, "eng", None)
    ab = html.parse(str(raw / "thesis.html")).xpath(
        '//meta[@name="eprints.abstract"]/@content'
    )[0]
    assert ab.startswith("Soft tissue sarcomas")
    articles[("thesis.html", "urn:nbn:de:hbz:38-804708")] = (ab, "eng", None)
    blocks = []
    for r in roster:
        txt, code, title = articles[(r["file"], r["record"])]
        if title:
            assert "".join(title.split()) == "".join(r["title"].split()), r
        txt = " ".join(txt.split())
        assert code == r["language"] and ("yes" if txt else "no") == r["abstract"]
        blocks.append(f"\n{r['rank']}. {r['title']}\n{txt}\n")
    compiled = "".join(blocks[i] for offset in range(3) for i in range(offset, 270, 3))
    assert (
        hashlib.sha256(compiled.encode()).hexdigest()
        == "da0b9b7e6db3d25df4d58e81795ea53ea9793b7abca8cccf1b1ae0826388c744"
    )
    print("32 archived receipts and reader input digest verified")
    return lang


def main():
    assert len(sys.argv) <= 2
    roster = read(HERE / "roster.csv")
    decisions = read(HERE / "decisions.csv")
    src = json.loads((HERE / "sources.json").read_text())
    assert len(src) == 32 and {r["file"] for r in roster} <= set(src)
    urls = json.loads((HERE / "pubmed.json").read_text())
    assert len(urls) == 267
    assert urls == {
        r["record"][5:]: {
            "file": r["file"],
            "pubmed_url": "https://pubmed.ncbi.nlm.nih.gov/" + r["record"][5:] + "/",
        }
        for r in roster
        if r["record"].startswith("PMID:")
    }
    votes(roster, decisions)
    language = {
        r["record"][5:]: r["language"]
        for r in roster
        if r["record"].startswith("PMID:")
    }
    if len(sys.argv) == 2:
        language = archived(Path(sys.argv[1]), roster, src)
    if P.exists() and L.exists():
        membership(roster, decisions, language)
    print(
        "270 paired decisions. 19 code differences, 19 material differences, 29 unique."
    )


if __name__ == "__main__":
    main()
