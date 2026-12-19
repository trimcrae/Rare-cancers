"""Assign review work without changing scientific eligibility or audit decisions."""

import csv
import json
import re
from collections import Counter
from datetime import date

START = date(2021, 12, 16)
CUTOFF = date(2026, 12, 15)
AMENDED = date(2026, 12, 18)
TIERS = ("Tier 1", "Tier 2", "Tier 3")
ROLES = {
    "clinical",
    "guidance",
    "foundation",
    "identity",
    "assess",
    "uncertain",
    "context",
}

# Sensitivity-first queue signals. Only a reader may make a scientific decision.
DISEASE = re.compile(
    r"extra[ -]?(?:skeletal|osseous) myxoid chondrosarcom|myxoid extraskeletal chondrosarcom|"
    r"chondrosarcome myxo[iï]de extrasque|condross?arcoma mix[oó]ide extra|骨外性?[粘黏]液",
    re.IGNORECASE,
)
CLINICAL = re.compile(
    r"trial|phase [123iv]|treated|treatment|outcome|prognos|surviv|metasta|recurrence|relapse|"
    r"resection|morbid|mortali|therapy|therapeutic|surgery|surgical|management|response|follow.up|"
    r"series of|retrospective|systematic review|comprehensive review|clinical practice|guideline|"
    r"pazopanib|sunitinib|radiation|trabectedin|anthracyclin|imatinib|化学療法|転移|治療|再発|手術",
    re.IGNORECASE,
)
HISTORY = re.compile(
    r"case report|report of .{0,8}case|a case of|\d+ cases|病例|一例|[0-9０-９]+例|caso|à propos",
    re.IGNORECASE,
)
BASIC = re.compile(
    r"mouse|cell line|cellular model|xenograft|in vitro|recurrent breakpoint|transfection|cell[s]? to |signaling|expression profile",
    re.IGNORECASE,
)
RISK = re.compile(
    r"sarcoma|chordoid|chondrosarc|NR4A3|\bEMCS?\b|myxoid|软骨|肉腫|sarcome|sarcom[ae]|clinical trial",
    re.IGNORECASE,
)
DIRECT = re.compile(
    r"metasta|surviv|recurr|prognos|therapy|treatment|resection|outcome|response|progression|toxic|regimen|dosing|patient course|local control|lung course|\b(?:PFS|OS|DFS|RFS|ORR)\b",
    re.IGNORECASE,
)


def keyed(path, cat):
    out = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        for item in csv.DictReader(f):
            if None in item or None in item.values():
                raise ValueError(f"Malformed {path.name} row")
            key = cat.resolve(item["record"])
            if key in out:
                raise ValueError(f"Reconcile {path.name} for {key}")
            out[key] = item
    return out


def recent(year, published):
    # Precision matters in 2021 and at the frozen cutoff. Retain the earlier year if dates conflict.
    y = int(year) if re.fullmatch("[0-9]{4}", year) else None
    if published and (not y or published.year <= y):
        return "Yes" if START <= published <= CUTOFF else "No"
    if not y or y == START.year:
        return "Unknown"
    return "Yes" if START.year < y <= CUTOFF.year else "No"


def ranking(counts, cat):
    ids = set()
    for key, item in counts.items():
        if (
            not item["citations"].isdecimal()
            or not re.fullmatch(r"https://openalex.org/W\d+", item["work"])
            or item["work"] in ids
        ):
            raise ValueError(f"Check citation mapping for {key}")
        ids.add(item["work"])
        date.fromisoformat(item["publication_date"])
    keys = sorted(
        (k for k in counts if cat.records[k]["status"] != "Excluded"),
        key=lambda k: (-int(counts[k]["citations"]), k),
    )
    return {k: i for i, k in enumerate(keys, 1)}


def route(row, scope, rank, window, direct, screen):
    title = row["title"]
    role = scope.get("role")
    focused = scope["focus"] == "Yes" if scope else bool(DISEASE.search(title))
    priority = []
    if rank and rank <= 100:
        priority.append(f"OpenAlex top 100 (#{rank})")
    if focused and window == "Yes":
        priority.append("Recent EMC focus")
    if role == "foundation":
        priority.append("Foundational research lead")
    if row["status"] == "Excluded":
        return "Excluded", "Existing scope decision"
    if role == "clinical":
        lead = "Clinical course, cohort or trial lead"
    elif role == "guidance":
        lead = "Guidance, major review or clinical source lead"
    elif role in {"identity", "uncertain"} and not (priority or direct):
        return "Unassigned", "Resolve identity or historical disease label"
    elif role == "context" and not priority:
        return "Tier 3", "Context, comparator or linked item"
    elif direct:
        lead = "Primary clinical endpoint to confirm"
    elif focused and CLINICAL.search(title) and not BASIC.search(title):
        lead = "EMC clinical title signal"
    elif (
        focused
        and role != "foundation"
        and (row["clinical"] == "Yes" or HISTORY.search(title))
        and not re.search(
            r"cytolog|cytopath|immunohistochem|ultrastructur|fusion|in situ hybrid|rearrangement|translocat|gene expression|genetic|immunoreactiv|molecular|chromosom|immunophenotyp|marker|免疫|細胞診",
            title,
            re.IGNORECASE,
        )
        and not BASIC.search(title)
    ):
        lead = "Check case or series for clinical outcomes"
    elif priority:
        return "Tier 2", " / ".join(priority)
    elif focused:
        if window == "Unknown" or not rank:
            return "Unassigned", "Verify publication date, citation coverage or scope"
        return "Tier 3", "Other EMC report. Verify scope and clinical relevance"
    elif not title or row["paired"] != "Yes":
        return "Unassigned", "Recover title or complete paired screening"
    elif row["eligibility"] == "Eligible":
        return "Tier 3", "Mixed study, research comparator or secondary passage"
    elif (
        row["clinical"] == "Yes"
        or "Y" in screen
        or re.search(
            r"myxoid chondrosarc|chordoid sarcoma|NR4A3|\bEMCS?\b|extra.{0,6}skeletal chondrosarc",
            title,
            re.IGNORECASE,
        )
    ):
        return "Unassigned", "Check disease identity or clinical relevance"
    elif RISK.search(title) and CLINICAL.search(title):
        return "Tier 3", "Check mixed clinical source for EMC outcomes first"
    else:
        return "Tier 3", "Verify relevance of peripheral lead or citing passage"
    return "Tier 1", " / ".join([lead, *priority])


def assign(folder, cat, direct, signals):
    scopes = keyed(folder / "tier_scope.csv", cat)
    citations = keyed(folder / "citation_counts.csv", cat)
    decisions = keyed(folder / "tier_reviews.csv", cat)
    sources = json.loads((folder / "citation_sources.json").read_text())
    at = max(AMENDED, date.fromisoformat(sources["snapshot"]))
    for k, s in scopes.items():
        if (
            s["role"] not in ROLES
            or s["focus"] not in ("Yes", "No")
            or not s["source"]
            or not s["basis"]
        ):
            raise ValueError(f"Invalid tier lead {k}")
    for k, m in citations.items():
        if (
            scopes.get(k, {}).get("focus") != "Yes"
            or m["query"] not in sources["requests"]
        ):
            raise ValueError(f"Check citation pool or receipt for {k}")
    ranks = ranking(citations, cat)
    for k, row in cat.records.items():
        rank = ranks.get(k)
        item = citations.get(k, {})
        published = date.fromisoformat(item["publication_date"]) if item else None
        window = recent(row["year"], published)
        tier, basis = route(
            row, scopes.get(k, {}), rank, window, k in direct, signals.get(k, "")
        )
        state = "Excluded" if tier == "Excluded" else "Provisional"
        targeted = "No"
        if k in decisions:
            x = decisions[k]
            at = max(at, date.fromisoformat(x["date"]))
            if (
                tier == "Excluded"
                or x["tier"] not in TIERS
                or not x["reason"].strip()
                or not x["locator"].strip()
                or not x["source"].startswith(("https://", "http://"))
                or x["targeted"] not in ("Yes", "No")
            ):
                raise ValueError(f"Review disposition for {k}")
            tier, basis, state, targeted = (
                x["tier"],
                x["reason"],
                "Reviewed",
                x["targeted"],
            )
            if targeted == "Yes" and (
                tier != "Tier 3"
                or not int(row["checks"])
                or int(row["checks"]) != int(x["checks_at_review"])
                or row["status"] not in ("Partial", "Fully audited")
            ):
                raise ValueError(f"Reopen targeted verification for {k}")
        row.update(
            tier=tier,
            tier_basis=basis,
            tier_review=state,
            citations=item.get("citations", ""),
            citation_rank=str(rank or ""),
            recent=window,
            targeted=targeted,
        )
    return at


def flag_counts(rows):
    """Count canonical records once regardless of the number of flagged findings."""
    flagged = [r for r in rows if r["flagged"] == "Yes"]
    return len(flagged), sum(r["status"] == "Fully audited" for r in flagged)


def text_counts(rows):
    with_text = [r for r in rows if r["text_on_hand"] == "Yes"]
    return len(with_text), sum(
        r["available_exhausted"] != "Yes" and r["status"] != "Excluded"
        for r in with_text
    )


OUTCOMES = ("Earlier full audit", "Complete", "Complete with limitations", "Blocked")


def outcome_counts(rows):
    counts = Counter(r.get("audit_outcome", "") for r in rows)
    return [counts[k] for k in OUTCOMES]


def priority_counts(group):
    """Split incomplete audits into work remaining and each distinct stopping reason."""
    incomplete = [r for r in group if r["status"] != "Fully audited"]
    available = sum(
        r.get("available_basis") == "Audited to available evidence" for r in incomplete
    )
    access = sum(r.get("available_basis") == "Access exhausted" for r in incomplete)
    unfinished = [r for r in incomplete if r["available_exhausted"] != "Yes"]
    with_text = [r for r in unfinished if r["text_on_hand"] == "Yes"]
    if len(unfinished) + available + access != len(incomplete):
        raise ValueError("Check the coverage basis for each exhausted report")
    return [
        len(unfinished),
        len(with_text),
        len(unfinished) - len(with_text),
        available,
        access,
    ]


def top_texts(group):
    ranked = [r for r in group if 1 <= int(r["citation_rank"] or 0) <= 100]
    on_hand = sum(r["text_on_hand"] == "Yes" for r in ranked)
    full = sum(r["status"] == "Fully audited" for r in ranked)
    access = sum(r["available_basis"] == "Access exhausted" for r in ranked)
    return [len(ranked), on_hand, len(ranked) - on_hand, access, full]


def summary(rows):
    from impact import counts

    groups = {t: [r for r in rows if r["tier"] == t] for t in ("Tier 1", "Tier 2")}
    priority = groups["Tiers 1 + 2"] = groups["Tier 1"] + groups["Tier 2"]

    def fraction(count, n):
        return f"{count:,}/{n:,} ({count / n:.2%})" if n else "0/0 (—)"

    lines = [
        "| Review tier | Fully audited by AI | Available evidence exhausted | Available only | Access exhausted | Full text on hand | Records with Major findings (fully audited) | Records with Potentially major concerns (fully audited) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for key, group in groups.items():
        n = len(group)
        full = sum(r["status"] == "Fully audited" for r in group)
        exhausted = sum(r["available_exhausted"] == "Yes" for r in group)
        _, _, _, available, access = priority_counts(group)
        major = counts(group, "major_roots")
        potential = counts(group, "potential_roots")

        lines.append(
            f"| {key} | {fraction(full, n)} | {fraction(exhausted, n)} | {available:,} | {access:,} | {text_counts(group)[0]:,} | {major[2]:,} ({major[3]:,}) | {potential[2]:,} ({potential[3]:,}) |"
        )
    lines += [
        "",
        "| Review tier | Unfinished work | With text | Text unconfirmed | Earlier full audits | Complete | Complete with limitations | Blocked |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for key, group in groups.items():
        values = priority_counts(group)[:3] + outcome_counts(group)
        lines.append(f"| {key} | " + " | ".join(f"{v:,}" for v in values) + " |")
    lines += [
        "",
        "| OpenAlex top 100 | Ranked | Full text on hand | Text unconfirmed | Of those, access exhausted | Fully audited |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for key, group in groups.items():
        lines.append(
            f"| {key} | " + " | ".join(str(v) for v in top_texts(group)) + " |"
        )
    lines += [
        "",
        "| Consequence for EMC | Groups | In a full audit | Partial only | Distinct records | Fully audited records |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for label, field in (
        ("Major", "major_roots"),
        ("Potentially major", "potential_roots"),
    ):
        n, audited, affected, complete = counts(priority, field)
        lines.append(
            f"| {label} | {n} | {audited} | {n - audited} | {affected} | {complete} |"
        )
    distinct = sum(bool(r["major_roots"] or r["potential_roots"]) for r in priority)
    totals = Counter(r["tier"] for r in rows)
    lines += [
        "",
        "**Available evidence exhausted** counts full audits, partial audits through available evidence and separately verified access closures once each. Unfinished work excludes all three. Only full audits count as fully audited.",
        "",
        "Blocked describes scientific uncertainty and can overlap either stopping decision. Text unconfirmed means the tracker lacks a verified complete copy. A missing file alone cannot close a record.",
        "",
        f"**{distinct} distinct priority records** have at least one material finding or concern. A record can appear at both levels. Conditional concerns remain provisional. These AI assessments await independent human verification.",
        "",
        f"Assignments remain provisional for {sum(r['tier_review'] == 'Provisional' for r in priority):,} priority records. Outside the priority count, {totals['Unassigned']:,} records remain unassigned and {totals['Excluded']:,} are excluded. The inventory preserves earlier work. No peripheral queue is active.",
    ]
    return "\n".join(lines)
