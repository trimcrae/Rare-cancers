"""Table-level reconstructions for a secondary diagnostic comparison. No network."""

import csv
import hashlib
import json
import statistics as st
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

base = Path(__file__).resolve().parent


def read(name):
    with (base / f"{name}.csv").open(encoding="utf-8", newline="") as src:
        items = list(csv.DictReader(src))
    assert all(None not in v and None not in v.values() for v in items)
    return items


def norm(node):
    return " ".join("".join(node.itertext()).split())


def tables(node):
    return [
        [[norm(c) for c in r] for r in t.iter("tr")][1:] for t in node.iter("table")
    ]


def collect(m, h):
    a, t = tables(m)
    (b,) = tables(h)
    assert [r[0] for r in a] == [r[0] for r in t] == list(map(str, range(1, 40)))
    assert len(b) == 36 and b[-1][0] == "Our case"
    assert all(
        x[-1].rstrip(")") == y[-1].rstrip(")") or x[0] == "29" for x, y in zip(a, t)
    )

    def vec(rows, col):
        return [r[col] for r in rows]

    def stain(name):
        return {
            r[0]: part.strip()
            for r in t
            for part in r[1].split(",")
            if part.strip().lower().startswith(name)
        }

    return {
        "age": vec(a, 1),
        "sex": vec(a, 2),
        "smoking": vec(a, 3),
        "ebc": vec(a, 4),
        "site": vec(a, 5),
        "size": vec(a, 6),
        "fish": vec(t, 2),
        "rt": vec(t, 3),
        "tx": vec(t, 4),
        "status": vec(t, 5),
        "ihc": {
            k: stain(k)
            for k in ("ema", "s100", "desmin", "sma", "ck", "cd10", "synaptophysin")
        },
        "hagesex": vec(b, 1),
        "hsite": vec(b, 2),
        "hsize": vec(b, 3),
        "hfish": vec(b, 4),
        "hrt": vec(b, 5),
        "htx": vec(b, 6),
        "hstatus": vec(b, 7),
    }


def verify(d):
    a = list(map(int, d["age"]))
    assert (len(a), min(a), max(a), sum(a), st.median(a), round(st.mean(a), 1)) == (
        39,
        21,
        80,
        1701,
        44,
        43.6,
    )
    assert Counter(d["sex"]) == {"M": 19, "F": 20}
    assert Counter(d["smoking"]) == {"No": 12, "Yes": 11, "NM": 16}
    assert Counter(d["ebc"]) == {"EBC +": 17, "EBC-": 4, "NM": 18}
    assert Counter(d["site"]) == {
        "RLL": 11,
        "RUL": 9,
        "R": 3,
        "LLL": 7,
        "LUL": 4,
        "L": 4,
        "NM": 1,
    }
    sizes = [float(r) for r in d["size"] if r[0].isdigit()]
    assert (len(sizes), min(sizes), max(sizes), round(st.mean(sizes), 2)) == (
        31,
        1.4,
        14,
        4.80,
    )
    assert Counter(d["fish"]) == {"EWSR1 gene rearrangement": 29, "Neg": 5, "NM": 5}
    assert Counter(d["rt"]) == {
        "EWSR1::CREB1 fusion": 19,
        "Neg": 6,
        "NM": 13,
        "EWSR1::ATF1 fusion": 1,
    }
    assert d["rt"][12:22].count("Neg") == 3 and d["rt"][19] == "Neg"
    ih = d["ihc"]
    assert len(ih["ema"]) == 21 and [i for i, v in ih["ema"].items() if "-" in v] == [
        "16",
        "17",
        "34",
        "37",
    ]
    assert {
        k: sorted(int(i) for i, s in v.items() if "+" in s)
        for k, v in ih.items()
        if k != "ema"
    } == {
        "s100": [15],
        "desmin": [27],
        "sma": [30, 37, 38],
        "ck": [37],
        "cd10": [35],
        "synaptophysin": [34],
    }
    assert d["tx"] == ["Surgery"] * 39
    ned = {
        i: float(s.split("/")[1])
        for i, s in enumerate(d["status"], 1)
        if s.startswith("NED/")
    }
    assert d["status"].count("NM") == 4 and len(ned) == 30
    assert [i for i, s in enumerate(d["status"], 1) if "metasta" in s.lower()] == [
        4,
        16,
        18,
        32,
        35,
    ]
    assert (min(ned.values()), max(ned.values()), round(sum(ned.values()), 2)) == (
        0.1,
        15,
        102.55,
    )
    assert (round(100 * 29 / 34, 1), round(100 * 5 / 34, 1)) == (85.3, 14.7)
    compatible = []
    for i in ned:
        keep = [v for k, v in ned.items() if k != i]
        if (min(keep), max(keep), round(st.mean(keep), 1)) == (0.1, 15, 3.5):
            compatible.append(i)
    assert len(compatible) == 17 and 38 in compatible and 39 not in compatible
    print(
        "Miao, NED mean and one-row omissions fitting all three NED statistics",
        round(st.mean(ned.values()), 3),
        compatible,
    )
    b = d["hagesex"]
    assert len(b) == 36 and sum(s.endswith("F") for s in b) == 19
    assert (
        sum(s.endswith("F") for s in b[:10]) == 8 and b[5] == "28/F" and b[7] == "68/F"
    )
    assert Counter(d["hfish"]) == {"EWSR1": 25, "Neg": 5, "EW/CR": 2, "NR": 4}
    assert Counter(d["hrt"]) == {"Pos": 24, "Neg": 3, "NR": 7, "Failure": 1, "ND": 1}
    assert [
        i for i, p in enumerate(zip(d["hfish"], d["hrt"]), 1) if p == ("Neg", "Neg")
    ] == [4]
    assert d["hrt"][7] == "Failure" and d["hrt"][33] == "Pos"
    assert Counter(d["htx"]) == {
        "Surgery": 33,
        "Endoscopic resection": 1,
        "CT → RT": 1,
        "ND": 1,
    }
    assert [i for i, s in enumerate(d["hstatus"], 1) if "meta." in s] == [4, 6, 15, 27]
    assert (
        d["hstatus"].count("NR") == 5
        and sum("NED" in s for s in d["hstatus"]) == 26
        and "sepsis" in d["hstatus"][33]
    )
    assert [a + "/" + s for a, s in zip(d["age"][3:9], d["sex"][3:9])] == b[
        26:32
    ] and d["site"][3:9] == d["hsite"][26:32]
    assert d["hstatus"][11] == "NED (19)" and ned[29] == 0.7
    assert d["hagesex"][25] == "37/M" and d["hagesex"][32] == "44/M"
    print(
        "Hanawa, treatments and metastasis rows",
        dict(Counter(d["htx"])),
        [4, 6, 15, 27],
    )


def check_wu(path, d):
    # Restrict HTML extraction to case rows. All field comparisons are at publication level.
    import re
    from html import unescape

    rows = [
        [
            unescape(re.sub(r"<[^>]+>", "", c)).strip()
            for c in re.findall(
                r"<td\b[^>]*>(.*?)</td>", row, flags=re.DOTALL | re.IGNORECASE
            )
        ]
        for row in re.findall(
            r"<tr\b[^>]*>(.*?)</tr>",
            path.read_text(encoding="utf-8"),
            flags=re.DOTALL | re.IGNORECASE,
        )
    ]
    rows = [r for r in rows if len(r) == 10 and r[0][0].isdigit()]
    order = [1, 2, 25, *range(13, 24), *range(26, 35), 39, 35, 36, 24, *range(3, 13)]
    assert len(rows) == len(order) == 37 and set(range(1, 40)) - set(order) == {37, 38}
    for wi, (r, mi) in enumerate(zip(rows, order, strict=True), 1):
        assert int(r[0].split()[0]) == wi
        assert r[1] == d["age"][mi - 1] + "/" + d["sex"][mi - 1]
        other = d["status"][mi - 1].replace("NM", "NR")
        if "metasta" in other.lower():
            assert "metasta" in r[-1].lower()
        else:
            assert other == r[-1]
    years = [float(r[-1].split("/")[1]) for r in rows if r[-1].startswith("NED/")]
    assert (len(years), round(sum(years), 2)) == (28, 98.45)
    assert d["status"][36:38] == ["NED/3.1", "NED/1.0"]
    print("Wu 37-row comparison passed")


def main(raw=None):
    book = json.loads((base / "sources.json").read_text())
    claims = read("checks")
    assert [v["id"] for v in claims] == [f"pulmcmp-{i:02d}" for i in range(1, 36)]
    assert all(
        v["status"]
        in ("compatible", "conditional", "conflict_as_printed", "unresolved")
        and v["stream"] == "secondary"
        and all(v.values())
        for v in claims
    )
    cov = read("coverage")
    for p, n in [("38421462", 46), ("40242429", 19)]:
        assert {v["area"] for v in cov if v["record"] == "PMID:" + p} == {
            "text",
            "figures",
            "tables",
            "supplements",
            "results",
            "linked sources",
        }
        assert [
            int(v["ordinal"]) for v in read("references") if v["record"] == "PMID:" + p
        ] == list(range(1, n + 1))
    assert {v["outcome"] for v in cov} == {"Checked", "Unresolved", "Not applicable"}
    assert [int(v["miao"]) for v in read("pairs") if v["miao"]] == list(range(1, 40))
    assert sorted(
        int(v["hanawa"]) for v in read("pairs") if v["hanawa"].isdigit()
    ) == list(range(1, 37))
    assert Counter(v["origin"] for v in read("discovery")) == {
        "afwd": 12,
        "bfwd": 2,
        "jwk": 57,
        "jwp": 2,
    }
    assert {v["key"] for v in read("passages")} == {
        v["key"] for v in read("discovery") if v["origin"].endswith("fwd")
    }
    d = json.loads((base / "counts.json").read_text())
    verify(d)
    if not raw:
        return
    raw = Path(raw)

    def xml(k):
        return ET.parse(raw / k)

    def js(k):
        return json.loads((raw / k).read_text())

    for k, x in book["items"].items():
        if x.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == x["sha256"], k
    m, h = xml("PMC10904531.2"), xml("PMC11999799")
    assert tables(m) == tables(xml("PMC10904531"))
    assert collect(m, h) == d
    check_wu(raw / "wu", d)
    for z, n in [(m, 46), (h, 19)]:
        assert len(z.findall(".//ref")) == n and not z.findall(
            ".//supplementary-material"
        )
        assert {r.get("id") for r in z.iter("ref")} <= {
            r.get("rid") for r in z.iter("xref")
        }
    assert (
        "median age of 43.6" in norm(m.getroot())
        and "29/34" in norm(m.getroot())
        and "34 of the 36" in norm(h.getroot())
    )
    assert "planned for surgical resection" in norm(xml("PMC9287777").getroot())
    assert "documented 39 cases" in norm(xml("PMC12885817").getroot())
    assert "a definite diagnosis could not be made" in norm(xml("meta").getroot())
    for k, n in [("a", 6), ("b", 7)]:
        assert len(xml(k + "list").findall(".//{*}Key")) == n
        assert js(k + "update")["message"]["total-results"] == 0
        dois = {v["doi"].split("org/")[-1].lower() for v in js(k + "fwd")["results"]}
        assert {
            v["citingPaper"]["externalIds"]["DOI"].lower() for v in js(k + "s2")["data"]
        } <= dois
        assert {
            v["citing"].split("doi:")[-1].split()[0].lower() for v in js(k + "oc")
        } <= dois
    for k in ("afwd", "bfwd", "jwk", "jwp"):
        assert [v["key"] for v in read("discovery") if v["origin"] == k] == [
            r["id"].split("/")[-1] for r in js(k)["results"]
        ]
    q = [js("replay" + str(i))["esearchresult"]["idlist"] for i in range(3)]
    assert q[0] == [] and q[1] == q[2] and len(q[1]) == 9
    assert set(q[1]) - {
        v["pmid"] for v in read("references") if v["record"] == "PMID:38421462"
    } == {"30317742"}
    print("Receipts, source comparisons and index checks passed")


if __name__ == "__main__":
    main(*sys.argv[1:])
