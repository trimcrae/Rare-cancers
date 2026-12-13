import argparse
import csv
import hashlib
import json
import math
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
from urllib.request import urlopen


def probability(blocks):
    """Three-group log-rank. Use two independent score entries and the finite-population
    covariance for tied failures. The chi-square tail with two degrees is exp(-x/2).
    """
    n = [10, 12, 4]
    s = t = xx = yy = xy = 0.0
    for block in blocks:
        N = sum(n)
        d = sum(block.count(i) for i in "LMO")
        if d and N > 1:
            p, q = n[0] / N, n[1] / N
            s += block.count("L") - p * d
            t += block.count("M") - q * d
            c = d * (N - d) / (N - 1)
            xx += c * p * (1 - p)
            yy += c * q * (1 - q)
            xy -= c * p * q
        for i, ch in enumerate("LMO"):
            n[i] -= block.lower().count(ch.lower())
        assert min(n) >= 0
    assert n == [0, 0, 0]
    return math.exp(
        -0.5 * (s * s * yy + t * t * xx - 2 * s * t * xy) / (xx * yy - xy * xy)
    )


def grouped_test():
    """Whole-year risk sets, with all possible allocations to visible censor marks."""
    result = {}
    for ties in [True, False]:
        vals = []
        for extra in combinations_with_replacement("abcd", 3):
            L = ["l" * (1 + extra.count(w)) for w in "abcd"]
            # Uppercase is a death. Lowercase denotes censoring. Only grouped counts enter the tests.
            blocks = [
                "LLO",
                "LMMm",
                "O",
                "MM",
                "MMMm" + L[0],
                "O",
                "O",
                "M",
                L[1],
                "m",
                L[2],
                "M",
                L[3],
            ]
            if ties:
                vals.append(probability(blocks))
            else:
                # Enumerate within-year total orders that keep mixed censoring after same-group deaths.
                for a, b, c in product(
                    set(permutations("LLO")),
                    set(permutations("LMMm")),
                    set(permutations("MMMm" + L[0])),
                ):
                    if (
                        "".join(b).replace("L", "") != "MMm"
                        or "".join(c).replace("l", "") != "MMMm"
                    ):
                        continue
                    vals.append(
                        probability(
                            "".join(a + b) + "OMM" + "".join(c) + "".join(blocks[5:])
                        )
                    )
        result["annual_ties" if ties else "within_year_orders"] = {
            "schedules": len(vals),
            "minimum": round(min(vals), 6),
            "maximum": round(max(vals), 6),
            "matches": sum(round(x, 3) == 0.137 for x in vals),
        }
    return result


def match(n, ys, tol, s=1):
    """A death at risk a multiplies survival by (a-1)/a. Skips model censoring.
    Consecutive deaths also describe tied events by cancellation. During a
    plotted drop allow skipped risk sets between the component deaths.
    """
    if not ys:
        yield ()
        return
    target = (497 - ys[0]) / 475.5
    for a in range(n, 0, -1):
        v = s * (a - 1) / a
        if abs(v - target) <= tol:
            for r in match(a - 1, ys[1:], tol, v):
                yield ((a,),) + r
        if v > target - tol and a > 1:
            for r in match(a - 1, ys, tol, v):
                yield ((a,) + r[0],) + r[1:]


HERE = Path(__file__).resolve().parent


def curves(rows):
    results = []
    for px in [1, 2, 3, 5]:
        for key in ["lung", "mixed", "other"]:
            ys = [int(r["y"]) for r in rows if r["group"] == key]
            for n in range(1, 28):
                matches = list(match(n, ys, px / 475.5))
                if matches:
                    results.append(
                        {
                            "group": key,
                            "pixels": px,
                            "minimum_first_risk": n,
                            "possible_deaths": sorted(
                                {sum(map(len, r)) for r in matches}
                            ),
                            "paths": len(matches),
                        }
                    )
                    break
        assert [r["minimum_first_risk"] for r in results[-3:]] == [10, 12, 4]
    return results


def treatment():
    # Aggregate statuses controlled, progressing, unavailable.
    numerators = [
        (a, b)
        for b in range(1, 15)
        for a in range(b + 1)
        if 461 * b <= 1000 * a < 462 * b
    ]
    assert numerators == [(6, 13)]
    start = (5, 9, 0)
    targets = [(6, 7, 1)]

    def changes(a, b):
        return sum(abs(x - y) for x, y in zip(a, b, strict=True)) // 2

    assert changes(start, targets[0]) == 2
    # Minimum number of people changing status among the same 14 treated.
    # With five controls, 9 noncontrols are needed under the component percentages
    # and best response descriptions. None need be assumed beyond that reading.
    alternatives = []
    for counts, label in [
        ((3, 1, 5, 0), "component fractions"),
        ((3, 0, 5, 0), "unclear excluded"),
        ((3, 0, 5, 0), "unclear controlled"),
    ]:
        a = {"component fractions": 5, "unclear excluded": 5, "unclear controlled": 6}[
            label
        ]
        source = (a, sum(counts), 14 - a - sum(counts))
        alternatives.append(
            {
                "scenario": label,
                "start": source,
                "min_status_changes": changes(source, targets[0]),
                "can_reach_by_exclusion_only": a == 6,
            }
        )
    return {"truncation_pairs": numerators, "scenarios": alternatives}


def sites():
    """Use only disjoint curve classes, allowing bone and other non-lung sites to overlap."""
    cases = []
    for column, lung, bone, other in [("text", 22, 4, 12), ("table", 23, 4, 14)]:
        for initial_mark in (0, 1):
            for population in [26, 27]:
                valid = []
                for overlap in range(min(bone, other) + 1):
                    nonlung = bone + other - overlap
                    group = (
                        population - nonlung,
                        lung + nonlung - population,
                        population - lung,
                    )
                    if all(
                        g >= required
                        for g, required in zip(
                            group, (10 + initial_mark, 12, 4), strict=True
                        )
                    ):
                        valid.append({"counts": group, "bone_other_overlap": overlap})
                cases.append(
                    {
                        "collection": column,
                        "additional_lung_censor": initial_mark,
                        "total": population,
                        "compatible": valid,
                    }
                )
    assert sum(bool(c["compatible"]) for c in cases if c["total"] == 26) == 1
    return cases


def validate_cache(folder, fetch, rows):
    import xml.etree.ElementTree as et

    from PIL import Image

    meta = json.loads((HERE / "sources.json").read_text())
    for key in ["fig4", "ch", "oai", "pubmed", "related", "PMC7659953"]:
        entry = meta[key]
        path = folder / key
        if fetch and not path.exists():
            folder.mkdir(exist_ok=True, parents=True)
            with urlopen(entry["url"], timeout=40) as response:
                path.write_bytes(response.read())
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
            print("Hash changed", key)
    x = et.parse(folder / "ch")
    assert "".join(x.getroot().itertext()).count("46.1%") >= 3
    assert "46.1%" in (folder / "oai").read_text()
    assert not et.parse(folder / "pubmed").findall(".//CommentsCorrections")
    assert json.loads((folder / "related").read_text())["message"]["total-results"] == 0
    editorial = et.parse(folder / "PMC7659953").find(".//body")
    assert "solitary lung metastases" in "".join(editorial.itertext())
    assert "46.1" not in "".join(editorial.itertext())
    assert any(
        "10.3389/fonc.2020.00828" in str(i.attrib) for i in editorial.iter("ext-link")
    )
    im = Image.open(folder / "fig4").convert("RGB")
    assert im.size == (656, 599)
    for r in rows:
        if r["channel"] == "axis":
            continue
        idx = {"red": 0, "blue": 2}[r["channel"]]

        def score(y, r=r, idx=idx):
            colors = [
                im.getpixel((x, y)) for x in range(int(r["x_begin"]), int(r["x_end"]))
            ]
            return sum(p[idx] - p[2 - idx] for p in colors) / len(colors)

        y = int(r["y"])
        best = max(range(y - 3, y + 4), key=score)
        assert abs(best - y) <= 1 and score(best) > 15, (r, best, score(best))
    assert all(im.getpixel((99, y))[0] < 145 for y in [16, 18, 25, 26])
    print("Primary-source checks passed.")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cache", type=Path)
    p.add_argument("--fetch", action="store_true")
    opts = p.parse_args()
    rows = list(csv.DictReader((HERE / "heights.csv").open()))
    assert [int(r["year"]) for r in rows] == [1, 2, 2, 4, 6, 11, 15, 1, 3, 7, 8]
    result = {
        "sites": sites(),
        "curves": curves(rows),
        "treatment": treatment(),
        "time_sensitivity": grouped_test(),
    }
    if opts.fetch and not opts.cache:
        p.error("Use --cache DIR with --fetch")
    if opts.cache:
        validate_cache(opts.cache, opts.fetch, rows)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
