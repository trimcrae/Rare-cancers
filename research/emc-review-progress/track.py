"""Derive report-level progress from dated EMC searches and evidence packets."""

import argparse
import csv
import json
import re
import shutil
import tempfile
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote

import impact
from tiers import DIRECT, assign, summary
from workbook import write_workbook

HERE = Path(__file__).resolve().parent
BASE = "2026-12-16-emc-"
WEB = "https://github.com/trimcrae/Rare-cancers/blob/main/research/"
BOOK = "EMC-review-progress.xlsx"
LEDGER = "progress.csv"
NAME = re.compile(r"extra[ -]?skeletal myxoid chondrosarcoma", re.IGNORECASE)
STATES = ("Pending", "Partial", "Fully audited", "Inaccessible", "Excluded")


def read(path, *required):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not set(required) <= set(reader.fieldnames or []):
            raise ValueError(f"Missing columns in {path}")
        rows = list(reader)
    for i, r in enumerate(rows, 2):
        if None in r or None in r.values() or any(not r[k].strip() for k in required):
            raise ValueError(f"Incomplete row in {path} line {i}")
    return rows


def yes(flag):
    return "Yes" if flag else "No"


def identifier(value):
    k = value.strip().lower().removeprefix("linked:").removeprefix("doi:")
    return "pmid:" + k if k.isdecimal() else k


def link(row):
    if row.get("source"):
        return row["source"]
    if row.get("pmid"):
        return "https://pubmed.ncbi.nlm.nih.gov/" + row["pmid"] + "/"
    if row.get("doi"):
        return "https://doi.org/" + quote(row["doi"], safe="/")
    if row.get("pmcid"):
        return "https://pmc.ncbi.nlm.nih.gov/articles/" + row["pmcid"] + "/"
    if row["record"].startswith("CTG:NCT"):
        return (
            "https://clinicaltrials.gov/study/"
            + row["record"].split(":")[1]
            + "?tab=results"
        )
    if row.get("openalex"):
        return "https://openalex.org/" + row["openalex"].split("|")[0]
    return row.get("url", "")


class Catalogue:
    def __init__(self):
        self.records = {}
        self.aliases = {}

    def register(self, r, original=False):
        key = r["record"]
        ids = {
            identifier(v)
            for v in (
                key,
                r.get("doi", ""),
                r.get("pmcid", ""),
                r.get("pmid", ""),
                *r.get("other_doi", "").split("|"),
            )
            if v
        }
        matches = {self.aliases[v] for v in ids if v in self.aliases}
        if len(matches) > 1 or (matches and original):
            raise ValueError(
                f"Check conflicting identifiers for {key}: {sorted(matches)}"
            )
        canonical = next(iter(matches), key)
        for v in ids:
            self.aliases[v] = canonical
        entry = self.records.setdefault(
            canonical,
            {"record": canonical, "origin": "Original" if original else "Additional"},
        )
        for field in ("title", "year", "source"):
            if not entry.get(field):
                entry[field] = link(r) if field == "source" else r.get(field, "")
        return canonical

    def resolve(self, *values):
        matches = {
            self.aliases[identifier(v)] for v in values if identifier(v) in self.aliases
        }
        if len(matches) != 1:
            raise ValueError(
                f"Register or reconcile {values} in candidates.csv before refreshing."
            )
        return matches.pop()


def screen_pairs(folder, *, repeat=False):
    """Check the two independent reader IDs and preserve vote order and uncertainty."""
    roster_file, vote_file, decision_file = (
        ("reread.csv", "additional_votes.csv", "updates.csv")
        if repeat
        else ("roster.csv", "votes.csv", "decisions.csv")
    )
    people = defaultdict(list)
    for row in read(folder / vote_file, "reader", "rank", "code", "material"):
        people[row["rank"]].append(row)
    roster = read(folder / roster_file, "rank", "record", "abstract", "title")
    decisions = read(
        folder / decision_file,
        "rank",
        "record",
        "code_pair",
        "material_pair",
        "route",
        "rationale",
    )
    if len(people) != len(roster) or set(people) != {r["rank"] for r in roster}:
        raise ValueError(f"Check votes and roster ranks in {folder}")
    for r, d in zip(roster, decisions, strict=True):
        rank = r["rank"]
        votes = people[rank]
        readers = {v["reader"].strip().casefold() for v in votes}
        if (
            d["rank"] != rank
            or r["record"] != d["record"]
            or r["abstract"] not in ("yes", "no")
            or len(votes) != 2
            or len(readers) != 2
            or (
                "origin" in r
                and (
                    not r["origin"].strip() or r["origin"].strip().casefold() in readers
                )
            )
            or any(
                v["code"] not in set("PSHLCUD") or v["material"] not in set("Y?NM")
                for v in votes
            )
            or any(
                "".join(v[k] for v in votes) != d[k + "_pair"]
                for k in ("code", "material")
            )
        ):
            raise ValueError(f"Check pair at {folder} rank {rank}")
        yield r, d


def paired_batch(folder, cat):
    seen = set()
    for r, _ in screen_pairs(folder):
        key = cat.resolve(r["record"])
        if key in seen:
            raise ValueError(f"Repeated record in {folder}: {key}")
        seen.add(key)
        yield key


def original_aliases(folder, filename="original_aliases.csv"):
    """Load explicit, direct alias decisions for one registration stage."""
    aliases = {}
    for row in read(
        folder / filename,
        "alias",
        "canonical",
        "date",
        "source",
        "reason",
    ):
        date.fromisoformat(row["date"])
        if row["alias"] in aliases or not row["source"].startswith("https://"):
            raise ValueError(f"Check original alias decision {row['alias']}")
        aliases[row["alias"]] = row["canonical"]
    if aliases.keys() & set(aliases.values()):
        raise ValueError("Original aliases must point directly to retained records")
    return aliases


def merge_deposits(cat, decisions):
    """Join reviewed later deposits to their originals before resolving evidence."""
    for alias, target in decisions.items():
        source = cat.records.get(alias, {})
        retained = cat.records.get(target, {})
        if (
            source.get("origin") != "Additional"
            or retained.get("origin") != "Original"
            or not source.get("year")
            or source["year"] != retained.get("year")
        ):
            raise ValueError(f"Check deposit and original for {alias}")
        for identifier_key, record in cat.aliases.items():
            if record == alias:
                cat.aliases[identifier_key] = target
        del cat.records[alias]


def original_groups(analyses, cat, aliases):
    original = analyses / (BASE + "systematic")
    for r in read(original / "inventory.csv", "record"):
        cat.register(r, original=True)
    # Validate all original identifiers separately before applying reviewed merges.
    if not aliases.keys() <= cat.records.keys():
        raise ValueError("Original aliases must start at frozen inventory keys")
    # A reviewed original can also identify a report already registered later
    # with a DOI. Keep the DOI and project the original screen onto it.
    external = set(aliases.values()) - cat.records.keys()
    if external:
        for row in read(
            analyses.parent / "emc-review-progress" / "candidates.csv",
            "record",
            "source",
            "added",
        ):
            if row["record"] in external:
                cat.register(row, original=True)
        for alias, key in aliases.items():
            if key in external and (
                key not in cat.records
                or any(
                    not cat.records[key][field]
                    or cat.records[key][field] != cat.records[alias][field]
                    for field in ("year", "title")
                )
            ):
                raise ValueError(
                    f"Verify registered target, title and year for {alias}"
                )
    named = {
        aliases.get(k, k) for k, r in cat.records.items() if NAME.search(r["title"])
    }
    for key in aliases:
        del cat.records[key]
    for value, key in cat.aliases.items():
        if key in aliases:
            cat.aliases[value] = aliases[key]
    for r in read(original / "metadata/linked.csv", "pmid"):
        row = cat.records[cat.resolve(r["pmid"])]
        if not row["title"]:
            row["title"] = r["title"]
    previous = analyses.parent / "literature/emc-census-2026-09-12/manual-records.json"
    for r in json.loads(previous.read_text())["records"]:
        if (
            r["id"] in cat.records
            and not cat.records[r["id"]]["source"]
            and not r["id"].startswith("CITED:")
        ):
            cat.records[r["id"]]["source"] = r["record_url"]
    archived = {
        cat.resolve(r["record"]): r["link"]
        for r in read(original / "bodies/locations.csv", "record", "access")
        if r["access"] == "body"
    }
    initial = set()
    paired = set()
    for file, field in [("decisions", "pmid"), ("titles", "record")]:
        for r in read(
            original / "screening" / (file + ".csv"), field, "first", "second"
        ):
            k = cat.resolve(r[field])
            paired.add(k)
            if r["first"] == r["second"] and r["first"] in ("P", "H"):
                initial.add(k)
    table = set()
    for part in ("tables", "recurrence"):
        for r in read(
            analyses / (BASE + part) / "screen/decisions.csv", "record", "code"
        ):
            if r["code"] == "P":
                table.add(cat.resolve(r["record"]))
    for r in read(
        analyses / (BASE + "recurrence") / "abstracts/votes.csv",
        "pmid",
        "first",
        "second",
    ):
        paired.add(cat.resolve(r["pmid"]))
    return named, archived, paired, initial, table


# The original packet stays frozen. See 2026-12-17-emc-comparisons/images.
# Map each withdrawn conflict check to the public recheck that superseded it.
WITHDRAWN = {"cranialaudit-15": "shiimages-04"}


def active_flag(check):
    return (
        check["status"] == "conflict_as_printed"
        and check["stream"] in ("primary", "secondary")
        and check["id"] not in WITHDRAWN
    )


def attach_flags(row, roots):
    # Apply eligibility only after the current decisions and aliases are resolved.
    active = sorted(set(roots)) if row["eligibility"] == "Eligible" else []
    if any(not key.strip() or "|" in key for key in active):
        raise ValueError("Invalid flag root for " + row["record"])
    row["flagged"] = "Yes" if active else ""
    row["flag_roots"] = "|".join(active)


def text_access(folder, cat, archived):
    """Carry documented access independently of screening, flags and audit status."""
    receipts = {}
    for r in read(
        folder / "text_receipts.csv", "record", "url", "sha256", "bytes", "locator"
    ):
        key = cat.resolve(r["record"])
        if key in receipts or not re.fullmatch(r"[0-9a-f]{64}", r["sha256"]):
            raise ValueError(f"Check duplicate or invalid text receipt for {key}")
        if not r["bytes"].isdecimal() or int(r["bytes"]) < 1:
            raise ValueError(f"Check receipt size for {key}")
        if not r["url"].startswith("https://"):
            raise ValueError(f"Expected a public source URL for {key}")
        receipts[key] = r["url"]
    for key, row in cat.records.items():
        if key in receipts:
            basis, location = "Source receipt", receipts[key]
        elif key in archived:
            basis, location = "PMC archive", archived[key]
        elif row["status"] == "Fully audited":
            # The dossier documents access, but might not link to a file directly.
            basis, location = "Audit dossier", ""
        else:
            basis, location = "", ""
        row.update(
            text_on_hand="Yes" if basis else "Unconfirmed",
            text_basis=basis,
            text_link=location,
        )


def apply_materiality(records, decisions, reviews):
    """Validate the dated reviewer's decision. Do not infer it from access or flags."""
    fields = (
        "audit_outcome",
        "review_basis",
        "review_action",
        "review_locator",
        "gap",
        "materiality",
        "challenge",
    )
    seen = set()
    for key, row in records.items():
        row.update(dict.fromkeys(fields, ""))
        if row["status"] == "Fully audited":
            row["audit_outcome"] = "Earlier full audit"
    for review in reviews:
        key = review["record"]
        if key in seen or key not in decisions or key not in records:
            raise ValueError(f"Duplicate or unlinked materiality review for {key}")
        seen.add(key)
        row = records[key]
        if (
            review["date"] != decisions[key]["date"]
            or review["date"] < "2026-12-19"
            or review["checks_at_review"] != row["checks"]
            or review["review_basis"] not in {"Reassessment", "New audit"}
            or not row["next_step"].strip()
        ):
            raise ValueError(f"Stale or incomplete materiality review for {key}")
        outcome = review["audit_outcome"]
        action = review["review_action"]
        if outcome in {"Complete", "Complete with limitations"}:
            if (
                row["status"] != "Fully audited"
                or action != "Closed"
                or (outcome == "Complete" and decisions[key].get("unresolved_coverage"))
                or (outcome == "Complete") != (review["gap"] == "None")
                or (
                    outcome == "Complete with limitations"
                    and not review["challenge"].startswith("Reviewed ")
                )
            ):
                raise ValueError(f"Recheck completion and limitations for {key}")
        elif outcome in {"Blocked", "Partial"}:
            if (
                row["status"] != "Partial"
                or review["gap"] == "None"
                or action not in {"Check available evidence", "Await new evidence"}
                or (outcome == "Partial" and action == "Await new evidence")
            ):
                raise ValueError(f"Recheck open decision for {key}")
        else:
            raise ValueError(f"Unknown materiality outcome for {key}")
        row.update({field: review[field] for field in fields})
    for key, d in decisions.items():
        if (
            d["status"] == "Fully audited"
            and d["date"] >= "2026-12-19"
            and key not in seen
        ):
            raise ValueError(f"Missing amendment 4 assessment for {key}")


def text_versions(folder, cat):
    """Use the same canonical archive and subsequent receipt precedence as text_access."""
    archive = folder.parent / "analyses/2026-12-16-emc-systematic/bodies"
    hashes = {r["key"]: r["sha256"] for r in read(archive / "sources.csv")}
    versions = {
        cat.resolve(r["record"]): hashes[r["key"]]
        for r in read(archive / "locations.csv")
        if r["access"] == "body"
    }
    versions.update(
        {
            cat.resolve(r["record"]): r["sha256"]
            for r in read(folder / "text_receipts.csv")
        }
    )
    return versions


def apply_available(records, decisions, reviews, versions):
    """Only explicit, current decisions add partial records to this union."""
    for row in records.values():
        full = row["status"] == "Fully audited"
        row.update(
            available_exhausted=yes(full),
            available_basis="Fully audited" if full else "",
            available_coverage="",
            reopen_on="",
        )
    seen = set()
    for review in reviews:
        k = review["record"]
        if k in seen or k not in decisions or k not in records:
            raise ValueError(
                f"Duplicate or unlinked available evidence decision for {k}"
            )
        seen.add(k)
        r = records[k]
        if (
            r["status"] != "Partial"
            or r["audit_outcome"] != "Blocked"
            or r["review_action"] != "Await new evidence"
            or r["paired"] != "Yes"
            or r["text_on_hand"] != "Yes"
            or not r["text_link"]
            or r["text_link"] != review["text_link"]
            or versions.get(k) != review["sha256"]
            or not int(r["checks"])
            or review["checks_at_review"] != r["checks"]
            or review["date"] != decisions[k]["date"]
            or review["date"] < "2026-12-19"
            or review["reopen_on"] != r["next_step"]
            or not all(review[f].strip() for f in ("coverage", "reopen_on"))
            or review["gap"] != r["gap"]
        ):
            raise ValueError(f"Reassess available evidence for {k}")
        r.update(
            available_exhausted="Yes",
            available_basis="Audited to available evidence",
            available_coverage=review["coverage"],
            reopen_on=review["reopen_on"],
        )


def apply_access(records, decisions, reviews):
    """Retire an independently verified access gap without granting a scientific audit."""
    seen = set()
    for decision in reviews:
        k = decision["record"]
        if k in seen or k not in records or k not in decisions:
            raise ValueError(f"Duplicate or missing access decision for {k}")
        seen.add(k)
        row = records[k]
        if (
            row["tier"] not in ("Tier 1", "Tier 2")
            or decision["tier"] != row["tier"]
            or row["status"] not in {"Partial", "Inaccessible"}
            or row["text_on_hand"] != "Unconfirmed"
            or row["text_link"]
            or row["available_exhausted"] != "No"
            or row["review_action"] not in {"", "Await new evidence"}
            or row["paired"] != "Yes"
            or decision["decision"] != "Access exhausted"
            or not decision["challenge"].strip().startswith("Confirmed ")
            or decision["date"] != decisions[k]["date"]
            or date.fromisoformat(decision["date"]) < date(2026, 12, 19)
            or decision["checks_at_review"] != row["checks"]
            or decision["reopen_on"] != row["next_step"]
            or decision["reviewer"].strip().casefold()
            == decision["challenger"].strip().casefold()
            or not decision["source"].startswith("https://")
            or not all(v.strip() for v in decision.values())
        ):
            raise ValueError(f"Reassess access for {k}")
        row.update(
            available_exhausted="Yes",
            available_basis="Access exhausted",
            available_coverage=decision["coverage"],
            reopen_on=decision["reopen_on"],
            review_action="Await new evidence",
        )
        # Retain any separate materiality assessment and its dossier.
        if not row["review_basis"]:
            row.update(
                review_basis="Access review",
                review_locator=decision["version"],
                gap=decision["gap"],
                materiality=decision["public_checks"],
                challenge=decision["challenge"],
            )


def collect(folder, *, catalogue=None, inventory_only=False):
    analyses = folder.parent / "analyses"
    cat = Catalogue() if catalogue is None else catalogue
    named, archived, paired, initial, table = original_groups(
        analyses, cat, original_aliases(folder)
    )
    # Some context reports and citing papers predate the common additions format.
    extra = [
        analyses / (BASE + "diagnosis") / "additions" / f
        for f in ("liu.csv", "context.csv")
    ]
    packets = sorted(
        p
        for p in analyses.glob("20??-??-??-emc-*")
        if p.name >= BASE
        and any(
            (p / f).exists()
            for f in ("evidence.csv", "screen/roster.csv", "additions/records.csv")
        )
    )
    dates = [date.fromisoformat(p.name[:10]) for p in packets]
    for p in packets:
        records = p / "additions/records.csv"
        if records.is_file():
            extra.append(records)
    for path in extra:
        for r in read(path, "record"):
            cat.register(r)
    for r in read(folder / "candidates.csv", "record", "source", "added"):
        dates.append(date.fromisoformat(r["added"]))
        cat.register(r)
    merge_deposits(cat, original_aliases(folder, "deposit_aliases.csv"))
    for p in packets:
        amendments = p / "additions" / "titles.csv"
        if amendments.is_file():
            for change in read(
                amendments, "record", "prior", "title", "source", "reason"
            ):
                entry = cat.records[cat.resolve(change["record"])]
                if entry["title"] != change["prior"] or not all(change.values()):
                    raise ValueError("Check title amendment " + change["record"])
                entry["title"] = change["title"]
    direct = set()
    signals = {}
    conflicts = Counter()
    raw_impact = []
    flag_roots = defaultdict(set)
    counts = Counter()
    seen = set()
    references = {}
    for p in packets:
        if (p / "screen/roster.csv").exists():
            paired.update(paired_batch(p / "screen", cat))
            for repeat in (False, True):
                if repeat and not (p / "screen/updates.csv").exists():
                    continue
                for r, decision in screen_pairs(p / "screen", repeat=repeat):
                    signals[cat.resolve(r["record"])] = decision["material_pair"]
        file = p / "evidence.csv"
        if not file.is_file():
            continue
        for r in read(
            file,
            "record",
            "report",
            "id",
            "source",
            "section",
            "status",
            "stream",
            "root",
        ):
            if r["id"] in seen:
                raise ValueError(f"Duplicate check ID {r['id']}")
            seen.add(r["id"])
            k = cat.resolve(r["record"], r["report"])
            if r["id"] not in WITHDRAWN and r["status"] in (
                "conditional",
                "conflict_as_printed",
            ):
                raw_impact.append((k, r))
            counts[k] += 1
            if r.get("stream") == "primary" and DIRECT.search(r.get("domain", "")):
                direct.add(k)
            if r["status"] == "conflict_as_printed":
                conflicts[k] += 1
            if active_flag(r):
                flag_roots[k].add(r["root"])
            if not cat.records[k]["source"]:
                cat.records[k]["source"] = r["source"]
            path = p / r["section"] / "README.md"
            references[k] = WEB + quote(
                (path if path.is_file() else file).relative_to(folder.parent).as_posix()
            )
    for k, r in cat.records.items():
        if r["source"] and not r["source"].startswith(("https://", "http://")):
            raise ValueError(f"Invalid URL for {k}")
        r.update(
            named=yes(
                k in named or (r["origin"] == "Additional" and NAME.search(r["title"]))
            ),
            clinical=yes(k in initial or k in table),
            initial_clinical=yes(k in initial),
            clinical_table=yes(k in table),
            paired=yes(k in paired),
            archived=yes(k in archived),
            checks=str(counts[k]),
            conflicts=str(conflicts[k]),
            status="Partial" if counts[k] else "Pending",
            eligibility="Pending",
            human="Not required",
            note="",
            evidence=references.get(k, ""),
        )
        if k not in paired:
            step = "Pair the title and available abstract for screening."
        elif not r["title"]:
            step = "Recover the title and verify the record."
        elif counts[k]:
            step = "Check remaining sections and document coverage."
        else:
            step = "Verify eligibility in the full report and supplements."
        r["next_step"] = step
    decided = {}
    for decision in read(
        folder / "audits.csv",
        "record",
        "date",
        "status",
        "eligibility",
        "human",
        "checks_at_review",
        "dossier",
        "note",
    ):
        k = cat.resolve(decision["record"])
        if k in decided:
            raise ValueError(f"Conflicting decisions for {k}")
        decided[k] = decision
        dates.append(date.fromisoformat(decision["date"]))
        decision["unresolved_coverage"] = apply_decision(
            cat.records[k], decision, folder.parent
        )
    dates.append(assign(folder, cat, direct, signals))
    if not (set(WITHDRAWN) | set(WITHDRAWN.values())) <= seen:
        raise ValueError("Missing withdrawn conflict or its recheck")
    for k, row in cat.records.items():
        attach_flags(row, flag_roots[k])
    cat.impact_groups = impact.inventory(raw_impact, cat.records)
    if not inventory_only:
        ledger = impact.decisions(folder / "impact.csv")
        cat.impacts = impact.attach(cat.records, cat.impact_groups, ledger)
        dates.extend(date.fromisoformat(r["date"]) for r in ledger.values())
    text_access(folder, cat, archived)
    apply_materiality(
        cat.records,
        decided,
        read(
            folder / "materiality.csv",
            "record",
            "date",
            "checks_at_review",
            "audit_outcome",
            "review_basis",
            "review_action",
            "review_locator",
            "gap",
            "materiality",
            "challenge",
        ),
    )
    apply_available(
        cat.records,
        decided,
        read(
            folder / "available.csv",
            "record",
            "date",
            "checks_at_review",
            "text_link",
            "coverage",
            "gap",
            "reopen_on",
            "sha256",
        ),
        text_versions(folder, cat),
    )
    apply_access(
        cat.records,
        decided,
        read(
            folder / "access.csv",
            "record",
            "date",
            "tier",
            "checks_at_review",
            "version",
            "source",
            "public_checks",
            "coverage",
            "gap",
            "decision",
            "reviewer",
            "challenger",
            "challenge",
            "reopen_on",
        ),
    )
    rows = sorted(
        cat.records.values(),
        key=lambda r: (
            r["origin"] != "Original",
            r["named"] != "Yes",
            r["clinical"] != "Yes",
            int(r["checks"]) > 0,
            r["record"],
        ),
    )
    return rows, max(dates).isoformat()


def apply_decision(row, d, research):
    """A screening vote or one or more checks cannot automatically close a paper."""
    key = row["record"]
    status = d["status"]
    eligible = d["eligibility"]
    human = d["human"]
    if (
        status not in STATES
        or eligible not in ("Pending", "Eligible", "Ineligible")
        or human not in ("Not required", "Verified")
    ):
        raise ValueError(f"Unknown disposition for {key}")
    if (eligible == "Ineligible") != (status == "Excluded"):
        raise ValueError(f"Check exclusion and eligibility for {key}")
    if status == "Fully audited" and (
        eligible != "Eligible" or row["checks"] == "0" or row["paired"] != "Yes"
    ):
        raise ValueError(
            f"Full audit needs screening, eligibility and checks for {key}"
        )
    if status == "Pending" and row["checks"] != "0":
        raise ValueError(f"Already has checks for {key}")
    if d["checks_at_review"] != row["checks"]:
        raise ValueError(f"New or changed checks. Revisit the decision for {key}")
    if status not in ("Fully audited", "Excluded") and not d["next_step"].strip():
        raise ValueError(f"Open work needs a next step for {key}")
    file = (research / d["dossier"]).resolve()
    if (
        not file.is_relative_to(research.resolve())
        or not file.is_file()
        or file.suffix not in {".txt", ".md", ".csv"}
    ):
        raise ValueError(f"Missing public report log for {key}")
    text = file.read_text()
    if key not in text or (human == "Verified" and "Human verification" not in text):
        raise ValueError(f"Review evidence missing for {key}")
    if status == "Fully audited":
        sections = read(file, "record", "area", "locator", "assessment", "outcome")
        sections = [s for s in sections if s["record"] == key]
        if any(
            s["outcome"] not in {"Checked", "Unresolved", "Not applicable"}
            for s in sections
        ):
            raise ValueError(f"Unfinished or unknown section outcome for {key}")
        areas = {s["area"] for s in sections}
        if (
            not {
                "text",
                "tables",
                "figures",
                "supplements",
                "linked sources",
                "results",
            }
            <= areas
        ):
            raise ValueError(f"Missing section coverage for {key}")
    row.update(
        {k: d[k] for k in ("status", "eligibility", "human", "note", "next_step")}
    )
    row["evidence"] = WEB + quote(file.relative_to(research.resolve()).as_posix())
    return status == "Fully audited" and any(
        s["outcome"] == "Unresolved" for s in sections
    )


def overview(rows, as_of):
    return (
        summary(rows)
        + f"\n\nReview through {as_of}. Coverage and finding counts use independent AI checks. No human review is required or implied."
    )


def updated_note(path, rows, as_of):
    start, end = "<!-- coverage:start -->", "<!-- coverage:end -->"
    prefix, tail = path.read_text().split(start)
    _, suffix = tail.split(end)
    return prefix + start + "\n" + overview(rows, as_of) + "\n" + end + suffix


def refresh(folder, write=False):
    cat = Catalogue()
    rows, as_of = collect(folder, catalogue=cat)
    with tempfile.TemporaryDirectory() as temp:
        out = Path(temp)
        with (out / LEDGER).open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        (out / "README.md").write_text(updated_note(folder / "README.md", rows, as_of))
        write_workbook(out / BOOK, rows, as_of, cat.impacts)
        changed = [
            s
            for s in (LEDGER, BOOK, "README.md")
            if not (folder / s).exists()
            or (folder / s).read_bytes() != (out / s).read_bytes()
        ]
        if changed and not write:
            raise ValueError(
                "Stale tracker. Run track.py --write and review " + ", ".join(changed)
            )
        for s in changed:
            shutil.copyfile(out / s, folder / s)
    print(overview(rows, as_of))
    print(
        "Refreshed " + ", ".join(changed)
        if changed
        else "Verified workbook, CSV and progress summary."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="Regenerate the three progress views."
    )
    refresh(HERE, parser.parse_args().write)
