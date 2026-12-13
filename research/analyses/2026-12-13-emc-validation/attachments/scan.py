"""Screen local copies of supplementary files. Never unpack archives to disk or run macros."""

import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
pat = re.compile(
    r"\b(?:EMC[S]?|E[ -]?SMC[S]?|EMCHS)\b|NR4A[ -]?3|\bEWS(?:R1)?[-: ]+(?:CHN|TEC)\b|chondr[oa][\W_]*sarco|myxoid[\W_]*chondr|extra[\W_]*skel\w*[\W_]*myxo",
    re.IGNORECASE,
)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def text(b, ext, level=0):
    if b.startswith(b"%PDF"):
        import fitz

        with fitz.open(stream=b, filetype="pdf") as pdf:
            return "\n".join(p.get_text() for p in pdf)
    if b.startswith(b"PK") and level < 2:
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            if sum(x.file_size for x in z.infolist()) > 100 * 1024**2:
                raise ValueError("expanded size")
            if ext == "zip":
                return "\n".join(
                    text(z.read(n), n.split(".")[-1].lower(), level + 1)
                    for n in z.namelist()
                    if not n.endswith("/") and not n.startswith("__MACOSX/")
                )
            parts = []
            for n in z.namelist():
                if n.startswith(("word/", "ppt/", "xl/")) and n.endswith(".xml"):
                    xml = ElementTree.fromstring(z.read(n))
                    parts.extend(
                        x.text
                        for x in xml.iter()
                        if x.text
                        and x.tag.rsplit("}", 1)[-1] in {"t", "v", "f", "instrText"}
                    )
            return " ".join(parts)
    if ext == "doc":
        return (
            " ".join(r.decode("latin1") for r in re.findall(rb"[ -~]{4,}", b))
            + " "
            + " ".join(
                r.decode("utf-16le") for r in re.findall(rb"(?:[ -~]\x00){4,}", b)
            )
        )
    if ext in ("csv", "txt", "tsv", "rtf", "html"):
        return b.decode("utf-8", errors="ignore")
    return ""


def examine(b, name):
    try:
        s = " ".join(text(b, name.split(".")[-1].lower()).split())
    except (
        ValueError,
        RuntimeError,
        KeyError,
        TypeError,
        zipfile.BadZipFile,
        ElementTree.ParseError,
        NotImplementedError,
        IndexError,
    ):
        return "read error", ""
    return "hit" if pat.search(s) else "no hit" if len(s) >= 50 else "no usable text", s


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


def main():
    rows = read("files.csv")
    meta = json.loads((HERE / "requests.json").read_text())
    assert len({r["key"] for r in rows}) == len(rows) == 722
    assert len({r["pmcid"] for r in rows}) == len(read("articles.csv"))
    assert {r["pmcid"] for r in rows} == {r["pmcid"] for r in read("articles.csv")}
    assert all((r["status"] == "hit") == bool(r["review"]) for r in rows)
    if len(sys.argv) > 1:
        cache = Path(sys.argv[1])
        for k, m in meta.items():
            if "sha256" in m:
                assert digest((cache / k).read_bytes()) == m["sha256"]
        for r in rows:
            if not r["saved_as"]:
                continue
            b = (cache / r["saved_as"]).read_bytes()
            if r["member"]:
                with zipfile.ZipFile(io.BytesIO(b)) as z:
                    b = z.read(r["member"])
            assert digest(b) == r["sha256"]
            outcome, _ = examine(b, r["name"])
            assert outcome == r["status"], r["key"]
    sizes = Counter(r["status"] for r in rows)
    assert sizes == {
        "no hit": 365,
        "unavailable": 249,
        "no usable text": 58,
        "hit": 45,
        "video excluded": 5,
    }
    articles = read("articles.csv")
    assert len(articles) == 291
    assert sum(int(r["searchable"]) > 0 for r in articles) == 193
    assert (
        sum(int(r["searchable"]) > 0 and r["flagged"] == "0" for r in articles) == 178
    )
    assert sum(int(r["hits"]) > 0 for r in articles) == 36
    optical = read("optical.csv")
    assert len(optical) == 54 and all(r["hit"] == "0" for r in optical)
    if len(sys.argv) > 2:
        for r in optical:
            b = (Path(sys.argv[2]) / r["key"]).read_bytes()
            assert digest(b) == r["sha256"] and pat.search(b.decode()) is None
    print(sizes)


if __name__ == "__main__":
    main()
