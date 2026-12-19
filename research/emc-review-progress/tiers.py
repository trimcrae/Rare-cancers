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
        r["status"] not in ("Fully audited", "Excluded") for r in with_text
    )


OUTCOMES = ("Earlier full audit", "Complete", "Complete with limitations", "Blocked")


def outcome_counts(rows):
    counts = Counter(r.get("audit_outcome", "") for r in rows)
    return [counts[k] for k in OUTCOMES]


def summary(rows):
    groups = {t: [r for r in rows if r["tier"] == t] for t in TIERS}
    groups["Tiers 1 + 2"] = groups["Tier 1"] + groups["Tier 2"]
    groups["All candidates"] = rows
    totals = Counter(r["tier"] for r in rows)
    lines = [
        "| Review tier | Assigned records | Fully audited by AI | Full audit coverage | Available evidence exhausted | % exhausted | Additional partials | Flagged records | Of those, fully audited | Full text on hand | Open with text | Provisional assignments |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for key, group in groups.items():
        n = len(group)
        full = sum(r["status"] == "Fully audited" for r in group)
        pct = f"{full / n:.2%}" if n else "—"
        exhausted = sum(r["available_exhausted"] == "Yes" for r in group)
        share = f"{exhausted / n:.2%}" if n else "—"
        pending = sum(r["tier_review"] == "Provisional" for r in group)
        flagged, flagged_full = flag_counts(group)
        texts, available = text_counts(group)
        lines.append(
            f"| {key} | {n:,} | {full:,} | {pct} | {exhausted:,} | {share} | {exhausted - full:,} | {flagged:,} | {flagged_full:,} | {texts:,} | {available:,} | {pending:,} |"
        )
    flagged, flagged_full = flag_counts(rows)
    priority = groups["Tiers 1 + 2"]
    remaining = sum(r["status"] != "Fully audited" for r in priority)
    documented = sum(r["text_basis"] == "Audit dossier" for r in rows)
    linked = sum(bool(r["text_link"]) for r in rows)
    g = groups["Tier 3"]
    covered = sum(r["status"] == "Fully audited" or r["targeted"] == "Yes" for r in g)
    ratio = f"{covered / len(g):.2%}" if g else "—"
    extra = sum(
        r["status"] == "Fully audited" and r["tier"] == "Unassigned" for r in rows
    )
    lines += [
        "",
        "| Review tier | Earlier full audits | Complete | Complete with limitations | Blocked |",
        "|---|---:|---:|---:|---:|",
    ]
    for key, group in groups.items():
        lines.append(
            f"| {key} | " + " | ".join(f"{v:,}" for v in outcome_counts(group)) + " |"
        )
    actions = Counter(r.get("review_action") for r in priority)
    return "\n".join(
        [
            *lines,
            "",
            "**Available evidence exhausted includes every full audit.** The additional records have explicit coverage and reopening decisions. They remain Partial with material gaps. Open with text includes these records.",
            "",
            "Earlier full audits retain their original grades. The first three outcome columns sum to full AI audits. Blocked is a subset of Partial. Other open records may still need assessment.",
            "",
            f"Among reviewed priority records, {actions['Check available evidence']:,} have work possible now and {actions['Await new evidence']:,} need a new evidence lead.",
            "",
            f"**{text_counts(priority)[1]:,} of {remaining:,} unfinished priority records have documented full text.** Figures, supplements or cited sources may still be missing. Unconfirmed records may have public copies.",
            "",
            f"Full text on hand includes {linked:,} records with file or archive receipts and {documented:,} documented only by full audit dossiers. The count covers complete report versions, including standalone abstracts and registries.",
            "",
            f"**{flagged:,} records with provisional flags** across the inventory, including {flagged_full:,} fully audited and {flagged - flagged_full:,} with incomplete audits. Each eligible record with a qualifying discrepancy counts once. Independent human review is separate.",
            "",
            f"Tier 3 targeted or full coverage is {covered:,}/{len(g):,} ({ratio}). Outside these tiers, {totals['Unassigned']:,} records await routing ({extra:,} fully audited) and {totals['Excluded']:,} are excluded.",
            "",
            "These are work assignments. Tiers 1 and 2 require full review. A provisional assignment can change after source review. Tier 3 only needs targeted verification unless escalated.",
        ]
    )
