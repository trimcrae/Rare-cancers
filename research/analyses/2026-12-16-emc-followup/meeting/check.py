"""Check interview indexing, text identity and distinct denominators."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())
assert round(100 * (24 - 13) / 24) == 46
assert round(100 * 6 / 23) == 26
assert round(100 * 6 / 24) == 25
assert "21794" in sources
if len(sys.argv) > 1:
    from lxml import html

    raw = Path(sys.argv[1])
    for key, v in sources.items():
        if "sha256" in v:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == v["sha256"]
            ), key

    def j(k):
        return json.loads((raw / k).read_bytes())

    def norm(x):
        return " ".join(x.split())

    def doc(k):
        return html.fromstring(
            (raw / k).read_bytes(), parser=html.HTMLParser(encoding="utf-8")
        )

    assert [len(j(k)) for k in ("subject", "speaker", "trial")] == [12, 2, 6]
    videos = {v["id"]: v for k in ("subject", "speaker", "trial") for v in j(k)}
    assert len(videos) == 16
    assert [v["id"] for v in j("speaker")] == [21794, 21225]
    assert [
        k
        for k, v in videos.items()
        if "extraskeletal" in v["content"]["rendered"].lower()
    ] == [21225]
    assert 21794 not in [v["id"] for v in j("trial") + j("media") + j("mdc")]
    v = videos[21794]
    assert v["date"].startswith("2025-07-29") and v["link"] == sources["21794"]["url"]
    assert {"event-asco-2025", "speaker-nadia-hindi", "format-interview"} <= set(
        v["class_list"]
    )
    assert (
        "differences in patient populations and treatment histories"
        in v["content"]["rendered"]
    )
    words = norm(" ".join(p.text_content() for p in doc("21794").xpath("//p")))
    for phrase in (
        "AI-generated",
        "46%",
        "six patients",
        "progressed",
        "Pazopanib",
        "hemangioma",
    ):
        assert phrase in words, phrase
    assert "extraskeletal" not in words.lower() and "11513" not in words
    assert "Wi3xIOs9B4Q" in " ".join(doc("21794").xpath("//iframe/@src"))
    abstract = j("jco2025")["message"]["abstract"]
    for phrase in (
        "Twenty-four pts",
        "Thirteen (54%) pts were treatment naïve",
        "6/23) previously treated with antiangiogenic",
    ):
        assert phrase in abstract
    pages = (
        subprocess.check_output(["pdftotext", raw / "a.pdf", "-"]).decode().split("\f")
    )
    assert "Patients who have received previous antiangiogenic agents" in norm(pages[2])
    entries = [
        p
        for k in ("ie", "ie10", "ie20", "ie30", "ie40")
        for p in doc(k).xpath('//li[contains(@class,"item-default")]')
    ]
    assert len(entries) == 50
    assert not any("sarcoma" in p.text_content().lower() for p in entries)
    print(
        "Verified video identifiers, descriptions, unverified transcript text, enrollment and eligibility, source hashes."
    )
print("11 of 24 rounds to 46%. Six of 23 rounds to 26%. These categories differ.")
