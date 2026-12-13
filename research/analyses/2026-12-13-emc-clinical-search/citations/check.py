"""Offline replay and optional re-extraction of within-frame direct citations."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = next(
    p
    for p in [*HERE.parents, Path.cwd() / "research/analyses"]
    if (p / "2026-12-13-emc-trials/survey/frame.csv").is_file()
)
SURVEY = P / "2026-12-13-emc-trials/survey"


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


frame = {x["pmcid"]: x for x in rows(SURVEY / "frame.csv") if x["core"] == "1"}
ids = {x["pmid"]: k for k, x in frame.items()}
seed = {k for k, x in frame.items() if x["title_abstract_hit"] == "1"}
full = {k for k, x in frame.items() if x["content_hit"] == "1"} | seed
verify = {
    x["pmcid"]
    for x in rows(P / "2026-12-13-emc-validation/reread/assessments.csv")
    if x["deep"] == "E"
}


def norm(x):
    return re.sub(r"[^a-z0-9]+", " ", x.lower()).strip()


def scan(cache):
    from lxml import etree as et
    from lxml import html

    def inp(name, meta):
        raw = (cache / name).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == meta["sha256"], name
        return raw

    doi = {}
    for name, meta in json.loads((SURVEY / "queries.json").read_bytes()).items():
        if not re.fullmatch("pub[0-9]+", name):
            continue
        for row in et.fromstring(inp(name, meta)).xpath("//PubmedArticle"):
            mid = row.findtext("MedlineCitation/PMID")
            val = row.findtext('PubmedData/ArticleIdList/ArticleId[@IdType="doi"]')
            if val and mid in ids:
                doi[val.lower()] = ids[mid]
    assert len(doi) == 655
    titles = {norm(r["title"]): k for k, r in frame.items() if len(r["title"]) > 26}
    records = []
    for k, r in frame.items():
        raw = inp(r["file"], r)
        if b"<html" in raw[:500].lower() or r["file"].endswith("ht"):
            refs = html.fromstring(raw).xpath('//*[contains(@class,"ref-list")]//li')
        else:
            refs = et.fromstring(raw).xpath("//ref-list//ref")
        if not refs:
            records.append([k, "", "", "no structured references"])
            continue
        candidates = (
            titles if k in seed else {t: v for t, v in titles.items() if v in seed}
        )
        for idx, ref in enumerate(refs, 1):
            content = et.tostring(ref, encoding="unicode")
            pm = {
                ids[m]
                for m in re.findall(
                    r'(?:pubmed.ncbi.nlm.nih.gov/|pub-id-type="pmid">|pubmed/)(\d+)',
                    content,
                )
                if m in ids
            }
            dx = {
                doi[m.rstrip(".")]
                for m in re.findall(r'10\.\d{4,}/[^\s<>"]+', content.lower())
                if m.rstrip(".") in doi
            }
            txt = norm(" ".join(ref.itertext()))
            ts = {i for title, i in candidates.items() if title in txt}
            for v in sorted((pm | dx | ts) - {k}):
                if k in seed or v in seed:
                    match = " ".join(
                        tag
                        for tag, subset in [("pmid", pm), ("doi", dx), ("title", ts)]
                        if v in subset
                    )
                    records.append([k, v, str(idx), match])
    return records


def check(records):
    assert len(frame) == 659 and len(seed) == 3 and len(full) == 44 and len(verify) == 5
    assert all(
        k in frame and (v in frame if v else m == "no structured references")
        for k, v, _, m in records
    )
    assert len({k for k, v, _, _ in records if not v}) == 7
    assert all(m == "pmid doi title" for k, v, _, m in records if v)
    back = seed | {v for k, v, _, _ in records if v and k in seed}
    both = back | {k for k, v, _, _ in records if v in seed}
    assert back & verify == both & verify == {"PMC4946242", "PMC8776602", "PMC7674086"}
    assert verify - both == {"PMC11443219", "PMC2716936"}
    for name, papers in [
        ("seed", seed),
        ("backward", back),
        ("both", both),
        ("full", full),
    ]:
        print(
            name,
            len(papers),
            "reports,",
            len(papers & verify),
            "known groups,",
            len((papers & verify) - {"PMC11443219"}),
            "excluding graph",
        )
    assert (len(back), len(both)) == (12, 13)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    source = HERE / "links.csv"
    if len(sys.argv) == 3 and sys.argv[2] == "--write":
        data = scan(Path(sys.argv[1]))
        check(data)
        with source.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["citing", "cited", "reference_position", "match"])
            w.writerows(data)
    else:
        data = [list(r.values()) for r in rows(source)]
        check(data)
        if len(sys.argv) == 2:
            assert data == scan(Path(sys.argv[1]))
