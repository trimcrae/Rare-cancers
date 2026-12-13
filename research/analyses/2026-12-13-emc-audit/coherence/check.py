"""Enumerate integer outcomes using exact arithmetic. No individual records."""

import argparse
import csv
import hashlib
import itertools
import json
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fit(published, pair, rule="either"):
    k, n = pair
    target = published.rstrip("%")
    unit = F(1, 10 ** len(target.partition(".")[2]))
    delta = F(100 * k, n) - F(target)
    return {
        "nearest": -unit / 2 <= delta < unit / 2,
        "either": -unit / 2 <= delta < unit,
        "one_point": abs(delta) <= 1,
    }[rule]


def candidates(r, rule="either"):
    """All non-empty assessable sets compatible with a single row."""
    a = r["assessable_if_stated"]
    return [
        (k, n)
        for n in range(1, int(r["treated"]) + 1)
        if not a or int(a) == n
        for k in range(int(r["known_control"]), n + 1 - int(r["known_progression"]))
        if fit(r["display"], (k, n), rule)
    ]


def totals(options):
    return sorted(
        {tuple(map(sum, zip(*cells))) for cells in itertools.product(*options)}
    )


def render(pairs):
    return " ".join(f"{k}/{n}" for k, n in pairs) or "none"


def verify(rows, path):
    b = path.read_bytes()
    assert (
        hashlib.sha256(b).hexdigest()
        == json.loads((HERE / "sources.json").read_text())["ch"]["sha256"]
    )
    article = ET.fromstring(b)
    tab = article.find(".//table-wrap[@id='T3']")
    actual = [
        ["".join(x.itertext()).strip() for x in tr] for tr in tab.findall(".//tr")
    ][1:]
    assert actual == [[r["group"], r["treated"], r["display"]] for r in rows]
    for scope in ["abstract", "body"]:
        assert any(
            "46.1%" in "".join(p.itertext()) for p in article.findall(f".//{scope}//p")
        )


def main():
    arg = argparse.ArgumentParser()
    arg.add_argument(
        "--xml", type=Path, help="original Europe PMC XML (ch in sources.json)"
    )
    args = arg.parse_args()
    with (HERE / "groups.csv").open() as f:
        rows = list(csv.DictReader(f))
    if args.xml:
        verify(rows, args.xml)
    for line, expected in [("1", (9, 18)), ("2", (5, 14))]:
        overall, *group = [r for r in rows if r["line"] == line]
        assert sum(int(r["treated"]) for r in group) == int(overall["treated"])
        possibilities = [candidates(r) for r in group]
        implied = totals(possibilities)
        allowed = candidates(overall)
        assert implied == [expected]
        assert bool(set(implied) & set(allowed)) == (line == "1")
        print(
            "Line",
            line,
            " + ".join(map(render, possibilities)),
            "=",
            render(implied),
            "| compatible overall fractions:",
            render(allowed),
        )
        if line == "2":
            assert allowed == [(6, 13)] and not candidates(overall, "nearest")
            relaxed = totals([candidates(r, "one_point") for r in group])
            assert not set(relaxed) & set(candidates(overall, "one_point"))
            # Treat each explicit outcome as assessed and ignore all component percentages.
            c, p = [
                sum(int(r[key]) for r in group)
                for key in ("known_control", "known_progression")
            ]
            assert (c, p) == (5, 8) and int(overall["treated"]) == c + p + 1
            options = [(c, c + p), (c, c + p + 1), (c + 1, c + p + 1)]
            assert all(not fit(overall["display"], x, "one_point") for x in options)
            print(
                "Narrative only, third trabectedin result missing / progression / controlled:",
                render(options),
            )
            # If 'all other' meant fewer progressions, find which counted progression
            # could instead be excluded, keeping 5 known controls and one unclassified.
            repairs = [
                (removed, extra)
                for removed in range(p + 1)
                for extra in (0, 1)
                if (c + extra, c + p - removed + 1) in allowed
            ]
            assert repairs == [(1, 1)]
            print(
                "To reach 6/13 with the unknown counted, add a control and remove one progression."
            )


if __name__ == "__main__":
    main()
