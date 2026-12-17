import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


def build(p):
    return E.parse(p)


def check_pairs(r, v, d, count):
    a = read(r + ".csv")
    votes = read(v + ".csv")
    assert len(a) == count and len(votes) == 2 * count
    diff = 0
    for row, x in zip(a, read(d + ".csv"), strict=True):
        assert row["record"] == x["record"] and row["rank"] == x["rank"]
        pair = [m for m in votes if m["rank"] == row["rank"]]
        who = {m["reader"] for m in pair}
        assert len(who) == 2 and row["origin"] not in who
        for k in ("code", "material"):
            assert x[k + "_pair"] == "".join(m[k] for m in pair)
        assert x["route"] and x["rationale"]
        diff += len({(m["code"], m["material"]) for m in pair}) > 1
    return a, diff


a, i = check_pairs("roster", "votes", "decisions", 294)
b, j = check_pairs("reread", "additional_votes", "updates", 16)
assert (i, j) == (35, 4) and sum(x["abstract"] == "yes" for x in a) == 239
s = sorted(a + b, key=lambda x: int(x["rank"]))
assert [int(t["rank"]) for t in s] == list(range(1, 311)) and len(
    {t["record"] for t in s}
) == 310
book = json.loads((here / "sources.json").read_text())
assert (
    hashlib.sha256("".join(t["digest"] for t in s).encode()).hexdigest()
    == book["ordered_row_digests_sha256"]
)
if len(sys.argv) > 1:
    from lxml import etree as et

    raw = Path(sys.argv[1])
    verify(raw)
    root = raw.parent.parent
    trans = {}
    for f in ("abstracts.csv", "extra-abstracts.csv"):
        with (root / "forearm" / f).open() as stream:
            trans.update({r["record"]: r["abstract"] for r in csv.DictReader(stream)})
    cache = {}
    blocks = []
    for r in s:
        n, k = r["file"].split("/")
        f = root / n / "raw" / k
        if f not in cache:
            source = json.loads((here.parent / n / "sources.json").read_text())[
                "items"
            ][k]
            assert hashlib.sha256(f.read_bytes()).hexdigest() == source["sha256"]
            cache[f] = f.read_bytes()
        rec = r["record"]
        ab = ""
        if rec.startswith("PMID:") and (n == "screen" or k == "errpm"):
            item = next(
                v
                for v in et.fromstring(cache[f]).iter("PubmedArticle")
                if "PMID:" + v.findtext(".//PMID") == rec
            )
            ab = norm(item.find(".//Abstract"))
        elif rec in trans:
            ab = trans[rec]
        elif r["abstract"] == "yes":
            z = json.loads(cache[f])
            if "protocolSection" in z:
                ab = z["protocolSection"]["descriptionModule"]["briefSummary"]
            else:
                m = z.get("message", z)
                v = next(
                    x
                    for x in m.get("items", m.get("results", [m]))
                    if (x.get("DOI") or x.get("doi") or "")
                    .lower()
                    .removeprefix("https://doi.org/")
                    == rec[4:]
                )
                if v.get("abstract"):
                    ab = norm(et.HTML(v["abstract"]))
                if v.get("abstract_inverted_index"):
                    ab = " ".join(
                        w
                        for _, w in sorted(
                            (i, w)
                            for w, t in v["abstract_inverted_index"].items()
                            for i in t
                        )
                    )
        block = r["rank"] + ". " + r["title"] + "\n" + ab + "\n"
        assert (r["abstract"] == "yes") == bool(ab) and hashlib.sha256(
            block.encode()
        ).hexdigest() == r["digest"], r["rank"]
        blocks.append(block)
    assert (
        hashlib.sha256("".join(blocks[:305]).encode()).hexdigest()
        == book["initial_reader_input_sha256"]
    )
print("294 new pairs and 16 additional pairs, 39 differences preserved")
