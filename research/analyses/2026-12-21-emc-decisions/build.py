"""Rejoin human-readable AI assessments to the frozen primary and secondary evidence.
Python checks keys and arithmetic. All substantive decisions are in the reviewed CSVs.
"""

import csv
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from textwrap import wrap
from urllib.parse import urlsplit

import xlsxwriter
from openpyxl import load_workbook

import trials as arithmetic

D = Path(__file__).resolve().parent
R = D.parent / "2026-12-20-emc-reliance"
T = D.parents[1] / "emc-review-progress"
BOOK = D / "EMC-decisions.xlsx"


def rows(file):
    with file.open(encoding="utf-8-sig", newline="") as f:
        v = list(csv.DictReader(f))
    assert v and all(None not in x and None not in x.values() for x in v), file
    return v


def keyed(file, field):
    items = rows(file)
    by_id = {r[field]: r for r in items}
    assert len(items) == len(by_id) and "" not in by_id
    return by_id


def review():
    cats = keyed(R / "catalogue.csv", "finding")
    decisions = keyed(D / "decisions.csv", "finding")
    original = keyed(R / "support.csv", "check")
    groups = keyed(D / "priorities.csv", "focus")
    tracker = {
        x["record"]: x
        for x in rows(T / "progress.csv")
        if x["tier"] in ("Tier 1", "Tier 2")
        and x["eligibility"] == "Eligible"
        and x["major_roots"]
    }
    found = defaultdict(set)
    for k, x in tracker.items():
        for name in x["major_roots"].split("|"):
            found[name].add(k)
    major = [r for r in rows(T / "impact.csv") if r["grade"] == "Major"]
    assert (
        len(major) == 116
        and {x["finding"] for x in major}
        == cats.keys()
        == decisions.keys()
        == found.keys()
    )
    assert len(tracker) == 85 and len(cats) == 111
    assert sum(x["status"] == "Fully audited" for x in tracker.values()) == 59
    assert sum(int(x["full_audits"]) > 0 for x in cats.values()) == 77
    assert (
        sum(bool(x["use"] == "Citation-linked recurrence") for x in cats.values()) == 7
    )
    extra = set(k for a in decisions.values() for k in a["additional_checks"].split())
    new = {}
    for file in sorted(D.parent.glob("2026-12-*-emc-*/evidence.csv")):
        if file.parent.name > R.name:
            continue
        for a in rows(file):
            if a["id"] in extra:
                assert a["id"] not in new, a["id"]
                new[a["id"]] = dict(a, check=a["id"], folder=file.parent.name)
    assert new.keys() == extra, extra - new.keys()
    uses = defaultdict(list)
    for k, d in decisions.items():
        a = cats[k]
        assert set(a["affected_records"].split(" | ")) == found[k]
        assert d["focus"] in groups and all(d[x] for x in d if x != "additional_checks")
        assert d["clinical"] != "-" or d["development"] != "-"
        assert d["effect"] in ("Withdraw", "Clarify", "Narrow", "Reverse")
        assert d["certainty"] in ("Direct", "Conditional", "Unresolved")
        keys = a["checks"].split() + d["additional_checks"].split()
        assert keys and len(set(keys)) == len(keys)
        for code in keys:
            source = original[code] if code in a["checks"].split() else new[code]
            assert (
                source["locator"]
                and source["test"]
                and urlsplit(source["source"]).scheme in {"http", "https"}
            )
            uses[code].append(k)
    for code in original.keys() & new.keys():
        for key in ["source", "test", "locator"]:
            assert original[code][key] == new[code][key], code
    cohort = keyed(R / "survival.csv", "record")
    assert len(cohort) == 23 and Counter(a["form"] for a in cohort.values()) == {
        "Point": 14,
        "Lower bound": 9,
    }
    assert all(r["check"] in original for r in cohort.values())
    bp = rows(D.parent / "2026-12-17-emc-local/bishop/strata.csv")
    assert [x["LC10"] for x in bp[18:21]] == ["63", "100", "100"]
    assert bp[18]["p_L"] == "0.01" and bp[22]["p_L"] == "0.004"
    assert 34 + 3 + 4 + 1 == 42 and 23 + 10 + 1 == 34 and 29 + 5 == 34
    assert (438 - 710, 438 - 390) == (-272, 48)
    counts = Counter(d["focus"] for d in decisions.values())
    assert set(counts) == set(groups) and counts["Source notes"] == 78
    assert Counter(x["effect"] for x in decisions.values()) == dict(
        Withdraw=65, Narrow=36, Reverse=5, Clarify=5
    )
    assert Counter(x["certainty"] for x in decisions.values()) == dict(
        Direct=89, Conditional=13, Unresolved=9
    )
    assert len(uses) == 422 and sum(map(len, uses.values())) == 472
    assert any(
        r["cited"] == "pmid:24944710" and r["citing"] == "pmid:26448808"
        for r in rows(D.parent / "2026-12-17-emc-sunitinib/drugcourse/passages.csv")
    )
    assert any(
        r["source"] == "PMID:26125202" and "35775709" in r["target"]
        for r in rows(D.parent / "2026-12-17-emc-checkpoint/breastpath/passages.csv")
    )
    for key in ["effect", "certainty", "focus"]:
        print(key, Counter(x[key] for x in decisions.values()))
    print(
        "Unique supporting checks",
        len(uses),
        "including additional contextual checks",
        len(extra),
    )
    print("Eligible records", len(tracker), "Distinct findings", len(decisions))
    joined = original | new
    return cats, decisions, groups, {k: joined[k] for k in uses}, tracker, cohort


def workbook(data):
    cats, decisions, groups, checks, tracker, cohort = data
    book = xlsxwriter.Workbook(
        BOOK, {"strings_to_formulas": False, "strings_to_urls": False}
    )
    book.set_properties(
        {
            "title": "EMC | Treatment and research decisions",
            "created": datetime(2026, 12, 21),
        }
    )

    def fmt(**kw):
        return book.add_format(
            dict(font_name="Calibri", font_size=11, valign="vcenter", text_wrap=True)
            | kw
        )

    navy = "#142F45"
    teal = "#086861"
    sand = "#954F17"
    title = fmt(bg_color=navy, font_color="#FFFFFF", bold=True, font_size=16, indent=1)
    note = fmt(bg_color="#E0F1EF", font_color=navy, font_size=11, indent=1)
    headings = fmt(bg_color=teal, font_color="white", bold=True, indent=1)
    palette = {}
    for b, fill in enumerate(["#FFFFFF", "#F0F5F9"]):
        for t, color in enumerate([navy, teal, "#125F99", sand]):
            palette[b, t] = fmt(
                bg_color=fill,
                font_color=color,
                bold=(t == 1 or t == 3),
                underline=t == 2,
                indent=1,
            )

    def page(name, heading, context, widths, labels, records, freeze=1):
        assert records
        w = book.add_worksheet(name)
        w.hide_gridlines(2)
        w.set_zoom(85)
        w.set_tab_color(teal if name in ["Read first", "Decisions", "Use"] else navy)
        w.set_landscape()
        w.fit_to_pages(1, 0)
        w.set_paper(8)
        w.repeat_rows(0, 2)
        w.set_footer("&LEMC    /    AI synthesis    21 December 2026&R&P")
        w.freeze_panes(3, freeze)
        for j, a in enumerate(widths):
            w.set_column(j, j, a)
        end = 1
        while sum(widths[: end + 1]) < 118 and end < len(widths) - 1:
            end += 1
        for i, s, f, h in [(0, heading, title, 37), (1, context, note, 52)]:
            w.merge_range(i, 0, i, end, s, f)
            if end + 2 < len(widths):
                w.merge_range(i, end + 1, i, len(widths) - 1, "", f)
            elif end + 1 < len(widths):
                w.write_blank(i, end + 1, None, f)
            w.set_row(i, h)
        w.write_row(2, 0, labels, headings)
        w.set_row(2, 32)
        for i, record in enumerate(records, 3):
            assert len(record) == len(widths) == len(labels)
            lines = 1
            for j, v in enumerate(record):
                islink = isinstance(v, tuple)
                val = v[0] if islink else v
                length = sum(
                    max(1, len(wrap(t, max(6, int((widths[j] - 3) * 0.87)))))
                    for t in str(val).splitlines()
                )
                lines = max(lines, length)
                role = (
                    2
                    if islink
                    else (
                        1
                        if j == 0
                        else (3 if val in ("Unresolved", "Conditional") else 0)
                    )
                )
                if islink:
                    assert w.write_url(i, j, v[1], palette[i % 2, role], v[0]) == 0
                else:
                    w.write(i, j, v, palette[i % 2, role])
            w.set_row(i, max(45, min(405, 16 * lines + 16)))
        w.autofilter(2, 0, len(records) + 2, len(widths) - 1)

    def link(label, sheet, index=0):
        return (label, "internal:'" + sheet + "'!A" + str(4 + index))

    order = sorted(
        cats, key=lambda k: (list(groups).index(decisions[k]["focus"]), k.lower())
    )
    focus = {k: [a for a in order if decisions[a]["focus"] == k] for k in groups}
    page(
        "Read first",
        "EMC    /    Treatment decisions and research priorities",
        "21 December 2026   •   AI synthesis of 111 findings previously graded Major in 85 eligible reports. Select a group to open its first row. Numbers order topics for each audience. They do not measure clinical impact.",
        [23, 36, 10, 48, 46, 48, 45],
        [
            "Section",
            "Decision",
            "Rows",
            "What changes",
            "Why it matters",
            "Use in the literature",
            "Main limit",
        ],
        [
            [
                link(k, "Decisions", order.index(focus[k][0])),
                v["question"],
                len(focus[k]),
                v["decision"],
                v["why"],
                v["reach"],
                v["limit"],
            ]
            for k, v in groups.items()
        ],
    )
    proof = []
    use = []
    decisions_rows = []
    records = sorted(tracker)
    for i, k in enumerate(order):
        a, d = cats[k], decisions[k]
        keys = a["checks"].split() + d["additional_checks"].split()
        decisions_rows.append(
            [
                d["focus"],
                link(k, "Use", i),
                d["clinical"],
                d["development"],
                d["effect"],
                d["change"],
                d["certainty"],
                d["reason"],
                d["test"],
                link("View " + str(len(keys)) + " checks", "Evidence", len(proof)),
            ]
        )
        detail = {
            "ankle-keratin": "A grouped citation also repeats the keratin claim. See PMC4587080 Discussion refs 14–16. The origin remains uncertain.",
            "dosecheck-lineage": "Two more attributions in Cong p. 4320 ref 21 and Sharma discussion ref 4 concern the same person.",
            "drilon-os": "23 appearances include 14 point estimates and 9 lower ends of ranges. See Year 15.",
            "im2-design": "A later review discusses earlier use based on treatment history. No reliance on the error rate is demonstrated.",
            "series71-5137-08": "Both timing groups have favorable descriptive rates. The pooled test cannot establish equal benefit.",
        }.get(k, "")
        use.append(
            [
                link(k, "Decisions", i),
                a["summary"],
                a["use"],
                a["passage"],
                a["limit"],
                detail or "—",
                a["evidence"],
                a["affected_records"],
                int(a["full_audits"]),
                link("View checks", "Evidence", len(proof)),
            ]
        )
        for code in keys:
            c = checks[code]
            url = c["source"]
            if "euclinicaltrials.eu/ctis-public-api/" in url:
                url = "https://euclinicaltrials.eu/ctis-public/view/2024-514776-40-00"
            proof.append(
                [
                    link(k, "Decisions", i),
                    (code, url),
                    c["locator"],
                    c["reported"],
                    c["test"],
                    c["reader_guidance"],
                    c["status"],
                    c["record"],
                    c["folder"],
                ]
            )
    page(
        "Decisions",
        "01    /    What would change for each audience?",
        "The finding key opens Use. The last column opens the underlying checks. Effect describes the change to a statement. Certainty applies to that narrow change. A dash means no specific application identified for that audience.",
        [19, 28, 45, 47, 15, 51, 16, 48, 44, 19],
        [
            "Section",
            "Finding → use",
            "Clinician",
            "Treatment developer",
            "Effect",
            "Magnitude and evidence",
            "Certainty",
            "Counterargument or limit",
            "What would settle it",
            "Trace",
        ],
        decisions_rows,
        2,
    )
    page(
        "Use",
        "02    /    How far did the statement travel?",
        "The historical evidence tag and use category are preserved. Read the passage and any qualification together. A citation or recurrence alone cannot establish an effect on practice, enrollment or investment.",
        [28, 38, 22, 54, 50, 42, 17, 34, 13, 18],
        [
            "Finding → decision",
            "Claim at issue",
            "Original use category",
            "Documented use or comparison",
            "Limits on attribution",
            "Additional context",
            "Original evidence",
            "Affected records",
            "Full audits",
            "Trace",
        ],
        use,
    )
    page(
        "Evidence",
        "03    /    Source comparisons",
        "Select a check to open the public reference. Checks can support multiple findings. Count a repeated check once. Sources are linked to the record under review. See locators for comparators or other versions. Historical evidence wording is preserved.",
        [25, 25, 38, 47, 91, 50, 20, 28, 32],
        [
            "Finding",
            "Check → source",
            "Where to look",
            "Reported claim",
            "Source check",
            "Interpretation at audit",
            "Evidence status",
            "Record",
            "Analysis folder",
        ],
        proof,
        2,
    )
    page(
        "Reports",
        "04    /    The 85 eligible reports",
        "59 fully audited and 26 partially audited reports. Each report appears once. A partial audit supports only checked passages. Open the original by selecting its identifier.",
        [32, 12, 10, 73, 20, 46],
        ["Record → source", "Tier", "Year", "Title", "Coverage", "Finding keys"],
        [
            [
                (k, tracker[k]["source"]),
                tracker[k]["tier"],
                tracker[k]["year"],
                tracker[k]["title"],
                tracker[k]["status"],
                tracker[k]["major_roots"].replace("|", " • "),
            ]
            for k in records
        ],
    )
    page(
        "Year 15",
        "05    /    Twenty-three later reports using 58% at 15 years",
        "Appearances found by the prior passage review. These are not 23 independent estimates. Lower bound refers to the lower end of a range across studies. It is not a confidence limit.",
        [32, 17, 23, 51, 60],
        ["Record → source", "Form", "Check", "Passage", "Interpretation"],
        [
            [(k, v["source"]), v["form"], v["check"], v["locator"], v["reading"]]
            for k, v in cohort.items()
        ],
    )
    for name, file, heading, context, widths, labels in [
        (
            "Trial rules",
            "thresholds",
            "06    /    Six-month decision thresholds",
            "Chance of passing at true rates of 50% and 80% under independent, complete binary outcomes. Minima use every possible ordering of the stipulated successes. A “No” allows failure. No observed trial result is inferred.",
            [16, 44, 11, 16, 18, 15, 15, 15, 15, 13, 16, 16],
            [
                "Study",
                "Assumption",
                "Pool",
                "Successes assumed",
                "Rule",
                "Need in 20",
                "Need in 22",
                "Min in 20",
                "Min in 22",
                "Always passes",
                "Null %",
                "Power %",
            ],
        ),
        (
            "Synthetic",
            "synthetic",
            "07    /    Synthetic treatment histories only",
            "No patient data. Swap one pair of prior-treatment labels in each A/B comparison. All event times and antiangiogenic groups stay fixed. Exact Kaplan–Meier fractions are text. Differences are in percentage points.",
            [19, 16, 15, 26, 16, 13, 17, 17, 17],
            [
                "Illustration",
                "No prior n",
                "Any prior n",
                "Prior other slots",
                "Outcome",
                "Months",
                "No prior KM",
                "Any prior KM",
                "Diff. pp",
            ],
        ),
    ]:
        vals = rows(D / (file + ".csv"))
        page(
            name,
            heading,
            context,
            widths,
            labels,
            [
                [
                    float(v)
                    if k.endswith(("_pct", "_pp"))
                    else int(v)
                    if v.isdigit() and "KM" not in k
                    else v
                    for k, v in z.items()
                ]
                for z in vals
            ],
        )
    page(
        "Key",
        "08    /    How to interpret this review",
        "Retrospective, AI-led assessment. Publication cutoff 15 December 2026. Restricted to the two active priority tiers. No independent adoption survey, patient-level reanalysis, recommendation or estimate of error frequency.",
        [27, 55, 59],
        ["Field", "Meaning", "Limit or example"],
        [
            [
                "Order",
                "Editorial priorities within each audience. Highest priority requires a specific evidence choice a reader could change.",
                "One primary location per finding. Reach check compares prominent examples. Source notes retain all remaining decisions.",
            ],
            [
                "Effect",
                "Withdraw removes a specified inference. Narrow limits its scope. Reverse changes a direction or polarity. Clarify repairs interpretation or detail.",
                "These terms apply to an individual statement, including an observation with a remaining useful signal. They are not severity grades.",
            ],
            [
                "Certainty",
                "Direct means the stated comparison establishes the narrow correction. Conditional depends on listed assumptions. Unresolved means competing explanations remain.",
                "A direct contradiction can leave the correct value, actual decision or clinical effect unknown. Historical evidence status appears separately.",
            ],
            [
                "Use",
                "Comparison concerns a check against a source. Source only means no exact later use found. A parallel assertion need not share an origin.",
                "Citation-linked recurrence shows reuse in a linked passage. Grouped citations leave attribution open. Advice and protocols establish wording only.",
            ],
            [
                "Independence",
                "One cohort, one person or one protocol can recur. Findings about the same source can share one basis.",
                "Never sum linked examples as independent biological replications. An earlier regimen can clear a threshold without being a valid comparator.",
            ],
            [
                "Technical terms",
                "PFS = progression-free survival. OS = overall survival. KM = Kaplan–Meier. RT = radiation therapy. FFPE = formalin-fixed paraffin-embedded.",
                "A tumor response, a stable course and being progression-free at six months measure different things. Censored cases retain earlier observation time.",
            ],
            [
                "Verification",
                "Each finding belongs to a previously graded Major root or a merged set. This analysis adds editorial interpretation without changing historical status.",
                "No general clinical or investigator validation. The reappraisal and simulations are AI analyses. No verification for the whole set is implied.",
            ],
        ],
    )
    book.close()


def audit_book():
    wb = load_workbook(BOOK)
    assert [len(list(wb[s].values)) - 3 for s in wb.sheetnames] == [
        11,
        111,
        111,
        472,
        85,
        23,
        14,
        8,
        7,
    ]
    assert wb["Evidence"].max_row == 475
    for s in wb:
        for line in s.iter_rows(min_row=4):
            for c in line:
                assert c.data_type not in ("f", "e")
                if c.hyperlink:
                    if c.hyperlink.location and not c.hyperlink.target:
                        name, cell = c.hyperlink.location.replace("'", "").split("!")
                        assert wb[name][cell].value
                    else:
                        assert c.hyperlink.target.startswith("http")
    source = keyed(D / "decisions.csv", "finding")
    for i in range(4, 115):
        rec = source[wb["Decisions"][f"B{i}"].value]
        assert [c.value for c in wb["Decisions"][i][2:9]] == [
            rec[x]
            for x in [
                "clinical",
                "development",
                "effect",
                "change",
                "certainty",
                "reason",
                "test",
            ]
        ]
        loc = wb["Decisions"][f"J{i}"].hyperlink.location.split("!")[1]
        assert (
            wb["Decisions"][f"B{i}"].value
            == wb["Use"][f"A{i}"].value
            == wb["Evidence"][loc].value
        )
    print(
        "Workbook checked",
        wb["Evidence"].max_row - 3,
        "source links across finding rows",
    )


if __name__ == "__main__":
    arithmetic.verify()
    data = review()
    if "--write" in sys.argv:
        workbook(data)
    audit_book()
