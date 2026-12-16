"""Locate all explicit table mentions, retaining cell numbers, never article text."""

import csv
import hashlib
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRE = HERE.parents[1] / "2026-12-16-emc-systematic"
create = "--create" in sys.argv
raw = [Path(i) for i in sys.argv[1:] if i != "--create"]


def read(p):
    with p.open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def verify(name, rows):
    dest = HERE / (name + ".csv")
    if create:
        with dest.open("w") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert read(dest) == rows, name


# Frozen search expression and zone logic from the preceding audit
def norm(s):
    return " ".join(
        re.sub(
            r"[^a-z0-9]+",
            " ",
            unicodedata.normalize("NFKC", s).lower().replace("\xad", ""),
        ).split()
    )


prefix = r"extra *(?:skelet+al|sceletal|osseous)"
myx = r"m[yi]xoid"
cs = r"chondro *sarcoma(?:s|ta)?"
pat = {
    "explicit": rf"\b(?:{prefix} +{myx} +{cs}|{myx} +{prefix} +{cs}|{prefix} +chondromyxosarcomas?|{myx} +{cs} +of +soft +(?:parts|tissues?))\b",
    "historical": rf"\b(?:{myx} +{cs}|chordoid +sarcomas?)\b",
    "pair": r"\b(?:(?:ewsr?1?|taf15|tcf12|tfg|fus) *(?:nr4a3|chn|tec|nor1)|nr4a3 *(?:ewsr?1?|taf15|tcf12|tfg|fus))\b",
    "short": r"\b(?:emcs?|esmc|emcst|nr4a3)\b",
}
patterns = {k: re.compile(v) for k, v in pat.items()}


def zones(root):
    out = defaultdict(list)

    def rec(x, z):
        t = x.tag
        if z != "R":
            if t in ("ref-list", "ref", "mixed-citation", "element-citation"):
                z = "R"
            elif z not in ("T", "F"):
                if t in ("table-wrap", "table-wrap-group", "table"):
                    z = "T"
                elif t in ("fig", "fig-group"):
                    z = "F"
                elif t in (
                    "abstract",
                    "trans-abstract",
                    "title-group",
                    "kwd-group",
                    "article-title",
                ):
                    z = "A"
                elif t in ("body", "app", "app-group"):
                    z = "B"
        a = out[z]
        if x.text:
            a.append(x.text)
        for y in x:
            rec(y, z)
            if y.tail:
                a.append(y.tail)
        if t in (
            "p",
            "td",
            "th",
            "tr",
            "title",
            "ref",
            "article-title",
            "kwd",
            "sec",
            "label",
            "table-wrap",
            "fig",
            "abstract",
            "sub-article",
        ):
            a.append(" ")

    rec(root, "X")
    return {k: norm(" ".join(v)) for k, v in out.items()}


def locate(z):
    return {
        k: "".join(i for i in "BTFARX" if p.search(z.get(i, "")))
        for k, p in patterns.items()
    }


def matches(x):
    return list(patterns["explicit"].finditer(norm(" ".join(x.itertext()))))


def extract(r, s, path):
    data = (path / r["key"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == s["sha256"]
    assert str(len(data)) == s["bytes"]
    t = ET.fromstring(data)
    ids = {
        x.get("pub-id-type"): x.text for x in t.findall("front/article-meta/article-id")
    }
    assert ids["pmcid"] == s["pmcid"]
    z = zones(t)
    assert locate(z)["explicit"] != "T" and "T" in locate(z)["explicit"]
    tables = []

    def find(e):
        if e.tag in ("table-wrap", "table"):
            tables.append(e)
        else:
            for child in e:
                find(child)

    find(t)
    rows = []
    for j, x in enumerate(tables, 1):
        if not matches(x):
            continue
        label = (
            norm(" ".join(x.find("label").itertext()))
            if x.find("label") is not None
            else ""
        )
        before = len(rows)

        def append(zone, element, tr="", cell="", *, j=j, x=x, label=label):
            for k, _ in enumerate(matches(element), 1):
                rows.append(
                    {
                        "rank": r["rank"],
                        "key": r["key"],
                        "table": str(j),
                        "xml_id": x.get("id", ""),
                        "label": label,
                        "zone": zone,
                        "tr": str(tr),
                        "cell": str(cell),
                        "occurrence": str(k),
                    }
                )

        for child in x:
            if child.tag in ("table-wrap-foot", "caption", "label"):
                append(child.tag, child)
        for k, tr in enumerate(x.iter("tr"), 1):
            for c, td in enumerate([e for e in tr if e.tag in ("th", "td")], 1):
                append(td.tag, td, k, c)
        if len(matches(x)) != len(rows) - before:
            raise ValueError((r["rank"], j, len(matches(x)), len(rows) - before))
    assert len(rows) == len(list(patterns["explicit"].finditer(z["T"]))) > 0, r["rank"]
    return rows


def run():
    if PRE.exists():
        frame = [
            r
            for r in read(PRE / "bodies/locations.csv")
            if r["explicit"] != "T" and "T" in r["explicit"]
        ]
        full = {
            r["key"]: r
            for r in read(PRE / "bodies/sources.csv")
            if r["status"] == "200"
        }
        info = {r["record"]: r for r in read(PRE / "inventory.csv")}
        verify("sources", [full[s["key"]] for s in frame])
        verify(
            "roster",
            [
                {
                    "rank": str(i),
                    "key": s["key"],
                    "record": s["record"],
                    "doi": info[s["record"]]["doi"],
                    "title": info[s["record"]]["title"],
                }
                for i, s in enumerate(frame, 1)
            ],
        )
    sources = read(HERE / "sources.csv")
    roster = read(HERE / "roster.csv")
    assert len(roster) == len(sources) == len({r["record"] for r in roster}) == 150
    out = []
    for i, (r, s) in enumerate(zip(roster, sources), 1):
        assert (
            str(i) == r["rank"]
            and r["key"] == s["key"]
            and s["status"] == "200"
            and len(s["sha256"]) == 64
        )
        if raw:
            out.extend(extract(r, s, raw[0]))
    if raw:
        verify("locations", out)
    hits = read(HERE / "locations.csv")
    assert {(r["rank"], r["key"]) for r in hits} == {
        (r["rank"], r["key"]) for r in roster
    }
    assert len({tuple(r.values()) for r in hits}) == len(hits)
    print(
        len(hits),
        Counter(x["zone"] for x in hits),
        len({(r["key"], r["table"]) for r in hits}),
        "tables",
    )


if __name__ == "__main__":
    run()
