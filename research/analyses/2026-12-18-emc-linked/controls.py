"""Find visible download labels missed by URL-only intake. No network or dispositions."""

import csv
import hashlib
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

LABEL = re.compile(
    r"\bPDF\b|download (?:the )?(?:article|full[ -]?text)|full[ -]?text pdf|원문 내려받기|全文下载|下载全文|ダウンロード|texte intégral|texto completo|văn bản đầy đủ|полный текст",
    re.IGNORECASE,
)


class Labels(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = None
        self.items = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in ("a", "button"):
            self.active = (tag, d.get("href") or "", [d.get("aria-label") or ""])
        elif tag == "img" and self.active:
            self.active[2].append(d.get("alt") or "")

    def handle_data(self, data):
        if self.active:
            self.active[2].append(data)

    def handle_endtag(self, tag):
        if self.active and self.active[0] == tag:
            _, href, parts = self.active
            self.active = None
            label = " ".join(" ".join(parts).split())
            if LABEL.search(label) and not re.search(
                r"Buy article|accesoRestringido|メタデータ|書誌情報|purchase pdf",
                label,
                re.IGNORECASE,
            ):
                self.items.add((label[:90], href.strip()))


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def controls(pool):
    queue = {
        r["record"] for r in read(pool / "queue.csv") if r["text_on_hand"] != "Yes"
    }
    routes = read(pool / "routes.csv")
    seen = set()
    for r in routes:
        item = (r["record"], r["object"])
        if r["record"] not in queue or r["format"] != "HTML" or item in seen:
            continue
        seen.add(item)
        if not re.fullmatch("[0-9a-f]{64}", r["object"]):
            raise ValueError("Invalid digest")
        data = (pool / "objects" / r["object"]).read_bytes()
        if hashlib.sha256(data).hexdigest() != r["object"]:
            raise ValueError("Changed file")
        p = Labels()
        p.feed(data.decode("utf-8", errors="replace"))
        p.close()
        for label, href in sorted(p.items):
            # Keep dynamic actions on the visible landing page. Never replay scripts or forms.
            link = urljoin(r["url"], href)
            kind = "static link"
            if (
                not href
                or href.startswith("#")
                or urlsplit(link).scheme not in ("http", "https")
            ):
                kind = "page control"
            yield [r["record"], r["object"], r["url"], label, kind]


if __name__ == "__main__":
    demo = Labels()
    demo.feed(
        '<a href="javascript:;"><span>KCI 원문 내려받기</span></a><a href="/example.pdf">PDF</a><button>Download article</button><a>Download references</a>'
    )
    assert len(demo.items) == 3
    pool, out = map(Path, sys.argv[1:])
    result = list(controls(pool))
    with out.open("x", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["record", "landing_hash", "page", "label", "kind"])
        w.writerows(result)
    print(
        len({a[0] for a in result}),
        "records with possible controls,",
        len({a[0] for a in result if a[-1] == "page control"}),
        "with nonstandard actions. Inspect page terms before use.",
    )
