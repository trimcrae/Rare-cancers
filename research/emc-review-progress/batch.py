"""Compare review checkpoints and prepare a blinded source list for a separate AI reader."""

import argparse
import csv
import hashlib
import io
import itertools
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

from track import HERE, LEDGER, STATES, original_aliases, read, screen_pairs

ROOT = HERE.parents[1]
REL = (HERE / LEDGER).relative_to(ROOT).as_posix()
FULL = "Fully audited"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, encoding="utf-8")


def index(rows):
    result = {}
    for r in rows:
        key = r["record"]
        if not key or key in result or r["status"] not in STATES:
            raise ValueError(f"Check progress row for {key}")
        result[key] = r
    return result


def snapshot(ref):
    commit = git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip()
    return index(csv.DictReader(io.StringIO(git("show", f"{commit}:{REL}"))))


def compare(old, new):
    lost = old.keys() - new.keys()
    aliases = original_aliases(HERE) if lost else {}
    deposits = original_aliases(HERE, "deposit_aliases.csv") if lost else {}
    aliases.update(deposits)
    for key in sorted(lost):
        target = aliases.get(key)
        if (
            target not in old
            or target not in new
            or (
                key not in deposits
                and (old[key].get("status") != "Pending" or old[key].get("checks") != "0")
            )
            or (
                key in deposits
                and (
                    old[key].get("origin") != "Additional"
                    or old[key].get("status") not in {"Partial", "Pending", "Inaccessible"}
                    or new[target].get("origin") != "Original"
                    or int(new[target]["checks"])
                    < int(old[target]["checks"]) + int(old[key]["checks"])
                )
            )
            or any(
                old[key].get(field) == "Yes" and new[target].get(field) != "Yes"
                for field in (
                    "paired",
                    "named",
                    "clinical",
                    "initial_clinical",
                    "clinical_table",
                    "archived",
                )
            )
        ):
            raise ValueError(f"Reconcile removed or renamed ID first: {key}")
    if any(
        v.get("paired") == "Yes" and new[k].get("paired") != "Yes"
        for k, v in old.items()
        if k not in lost
    ):
        raise ValueError("A previously paired screen lost its reading")
    transitions = Counter(
        (old.get(k, {}).get("status", "New"), r["status"]) for k, r in new.items()
    )
    gained = sum(v for (a, b), v in transitions.items() if a != FULL and b == FULL)
    reopened = sum(v for (a, b), v in transitions.items() if a == FULL and b != FULL)
    regraded = sum(
        r.get("review_basis") == "Reassessment"
        and r["status"] == FULL
        and old.get(k, {}).get("status") != FULL
        for k, r in new.items()
    )

    def exhausted(rows):
        return {
            k
            for k, r in rows.items()
            if r.get("available_exhausted") == "Yes" or r["status"] == FULL
        }

    before, after = exhausted(old), exhausted(new)
    access = {k for k in after if new[k].get("available_basis") == "Access exhausted"}
    prior_access = {
        k for k in before if old[k].get("available_basis") == "Access exhausted"
    }
    extras = {k for k in after - before - access if new[k]["status"] != FULL}
    return {
        "exhausted_now": len(after),
        "left_exhausted": len(before - after),
        "net_exhausted": len(after) - len(before),
        "additional_partials": len(extras),
        "new_access_exhausted": len(access - prior_access),
        "left_access_exhausted": len(prior_access - access),
        "of_those_reclassified_without_new_checks": sum(
            old.get(k, {}).get("checks") == new[k]["checks"] for k in extras
        ),
        "added": len(new.keys() - old.keys()),
        "merged": len(lost),
        "completed": gained,
        "from_partial": transitions["Partial", FULL],
        "left_full": reopened,
        "net_coverage_change": gained - reopened,
        "reclassified_full": regraded,
        "new_audits": gained - regraded,
        "net_full": gained - regraded - reopened,
        "new_exclusions": sum(
            v for (a, b), v in transitions.items() if a != b and b == "Excluded"
        ),
        "partial_now": sum(r["status"] == "Partial" for r in new.values()),
    }


def tier_changes(old, new):
    """Show pipeline changes apart from the full audit count in compare()."""
    if not old or "tier" not in next(iter(old.values())):
        return {"baseline": True}
    moved = Counter(
        (old[k]["tier"], new[k]["tier"])
        for k in old.keys() & new.keys()
        if old[k]["tier"] != new[k]["tier"]
    )
    return {
        "moves": {a + " to " + b: n for (a, b), n in sorted(moved.items())},
        "new_records_by_tier": dict(
            Counter(new[k]["tier"] for k in new.keys() - old.keys())
        ),
        "new_full_by_tier": dict(
            Counter(
                v["tier"]
                for k, v in new.items()
                if old.get(k, {}).get("status") != FULL
                and v["status"] == FULL
                and v.get("review_basis") != "Reassessment"
            )
        ),
        "new_targeted_only": sum(
            v["targeted"] == "Yes"
            and v["status"] != FULL
            and old.get(k, {}).get("targeted") != "Yes"
            for k, v in new.items()
        ),
    }


def source_maintenance(commit, old, new):
    """Only explicitly tagged non-run access updates with identical review fields."""
    tag = git(
        "log", "-1", "--format=%(trailers:key=EMC-Checkpoint,valueonly)", commit
    ).strip()
    if tag != "source-maintenance" or old.keys() != new.keys():
        return False
    fields = {"text_on_hand", "text_basis", "text_link"}
    return all(
        old[k].keys() == new[k].keys()
        and all(old[k][field] == new[k][field] for field in old[k].keys() - fields)
        for k in old
    )


def history(n, ref):
    ref = git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip()
    commits = git(
        "log", "--first-parent", "--format=%H", "-n", str(n + 8), ref, "--", REL
    ).splitlines()
    if len(commits) < n + 1:
        raise ValueError("Insufficient ledger history for requested comparison")
    current = snapshot(commits[0])
    results = []
    for commit, previous in itertools.pairwise(commits):
        baseline = snapshot(previous)
        # Pure column rollouts are not audit runs. Keep real zero-output runs.
        added_columns = (
            next(iter(current.values())).keys() - next(iter(baseline.values())).keys()
        )
        migration = (
            bool({"tier", "flagged", "text_on_hand"} & added_columns)
            and current.keys() == baseline.keys()
            and all(
                current[k].get(f) == v
                for k, row in baseline.items()
                for f, v in row.items()
            )
        )
        if not migration and not source_maintenance(commit, baseline, current):
            results.append({"revision": commit[:10], **compare(baseline, current)})
        current = baseline
        if len(results) == n:
            yield from reversed(results)
            return
    raise ValueError("Insufficient research history for requested comparison")


def order(key):
    return hashlib.sha256(("emc-qc-v1|" + key).encode()).digest()


def sample(keys):
    """Take a reproducible tenth rounded up, independent of row order and reader."""
    return set(sorted(keys, key=order)[: (len(keys) + 9) // 10])


# Positive prompts for a stronger reader, never grounds to discard a record.
SIGNAL = re.compile(
    r"chondr?osarcom|chondrosarkom|\b(?:EMC|EMCS|NR4A3|EWSR1|SMARCB1|INI1)\b"
    r"|myxoid|soft[\W_]*tissue (?:sarcoma|tumou?r|neoplasm)|\bSTS\b|basket trial|\bNCT\d{8}\b"
    r"|\b(?:solid tumou?rs?|(?:advanced|metastatic|refractory) (?:solid )?malignanc(?:y|ies)|first[- ]in[- ]human|dose[- ]escalation|phase (?:[123]|i{1,3})[ab]? (?:trial|study))\b"
    r"|软骨肉瘤|軟骨肉腫|хондросарком",
    re.IGNORECASE,
)


def reader_text(path, pairs):
    """Bind both readers' common public text to this roster. No text goes to Git."""
    if path is None:
        return {}
    roster = {r["rank"]: r for r, _ in pairs}
    result = {}
    with path.open(encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            rank = str(row["rank"])
            if rank in result or rank not in roster:
                raise ValueError(f"Unknown or repeated rank {rank}")
            r = roster[rank]
            title, abstract = row["title"], row["abstract"]
            if (
                not isinstance(abstract, str)
                or title != r["title"]
                or bool(abstract.strip()) != (r["abstract"] == "yes")
            ):
                raise ValueError(f"Check reader text at rank {rank}")
            block = f"{rank}. {title}\n{abstract}\n"
            if hashlib.sha256(block.encode()).hexdigest() != r.get("digest"):
                raise ValueError(f"Check input digest at rank {rank}")
            result[rank] = block
    if result.keys() != roster.keys():
        raise ValueError("Incomplete reader inputs")
    return result


def challenge(packet, old, new, inputs=None):
    """For a single modern packet after tracker validation, before committing it."""
    compare(old, new)
    added = new.keys() - old.keys()
    pairs = (
        list(screen_pairs(packet / "screen"))
        if (packet / "screen/roster.csv").exists()
        else []
    )
    keys = [r["record"] for r, _ in pairs]
    recovered = {
        r["record"]
        for r, _ in pairs
        if r["record"] in old
        and not old[r["record"]].get("title")
        and new[r["record"]].get("title") == r["title"]
    }
    if len(set(keys)) != len(keys) or set(keys) != added | recovered:
        raise ValueError("Reconcile the new canonical IDs against the paired roster")
    folder = packet / "screen"
    if any(
        (folder / f).exists()
        for f in ("reread.csv", "additional_votes.csv", "updates.csv")
    ):
        extra = list(screen_pairs(folder, repeat=True))
        extra_keys = {r["record"] for r, _ in extra}
        if len(extra_keys) != len(extra) or not extra_keys <= old.keys() - recovered:
            raise ValueError("Repeat screens must identify distinct earlier records")
        pairs.extend(extra)
    if len({r["rank"] for r, _ in pairs}) != len(pairs):
        raise ValueError("Repeated screening rank")
    if any(not r.get("origin", "").strip() for r, _ in pairs):
        raise ValueError("Record the contributor for each screening assignment")
    texts = reader_text(inputs, pairs)
    flags = Counter()
    review = []
    routine = set()
    for r, d in pairs:
        code, material = d["code_pair"], d["material_pair"]
        if code[0] != code[1]:
            flags["type_disagreements"] += 1
        if material[0] != material[1]:
            flags["material_disagreements"] += 1
        if r["abstract"] == "no":
            flags["title_only"] += 1
        if (
            r["record"] in added
            and r["rank"] in texts
            and not SIGNAL.search(texts[r["rank"]])
            and r["abstract"] == "yes"
            and r.get("language", "").casefold() in {"en", "eng"}
            and material == "NN"
            and code[0] == code[1]
            and code[0] not in "UC"
            and new[r["record"]]["named"] != "Yes"
        ):
            routine.add(r["record"])
    flags["routine_screens"] = len(routine)
    controls = sample(routine)
    flags["routine_screens_sampled"] = len(controls)
    for r, _ in pairs:
        k = r["record"]
        if k not in routine or k in controls:
            review.append(
                {
                    "task": "screen",
                    "record": k,
                    "rank": r["rank"],
                    "source": new[k]["source"],
                    "file": r.get("file", ""),
                    "digest": r.get("digest", ""),
                }
            )
    flags["screens_to_check"] = len(review)
    evidence = read(
        packet / "evidence.csv", "record", "id", "source", "locator", "status", "stream"
    )
    ids = {r["id"] for r in evidence}
    # Fail closed on a partial packet, stale tracker or mixed baseline.
    delta = {
        k: int(r["checks"]) - int(old.get(k, {}).get("checks", 0))
        for k, r in new.items()
    }
    # A deposit's previous checks transfer with its identifier. Challenge only new work.
    lost = old.keys() - new.keys()
    if lost:
        deposits = original_aliases(HERE, "deposit_aliases.csv")
        for alias in lost & deposits.keys():
            delta[deposits[alias]] -= int(old[alias]["checks"])
    if len(ids) != len(evidence) or Counter(r["record"] for r in evidence) != {
        k: v for k, v in delta.items() if v
    }:
        raise ValueError("Reconcile the claim ledger with the tracker change")
    clean = {r["id"] for r in evidence if r["status"] == "compatible"}
    controls = sample(clean)
    flags["compatible_sampled"] = len(controls)
    for r in evidence:
        flags["checks_" + r["stream"]] += 1
        if r["id"] not in clean or r["id"] in controls:
            review.append(
                {
                    "task": "check",
                    "record": r["record"],
                    "id": r["id"],
                    "source": r["source"],
                    "locator": r["locator"],
                }
            )
    # Mix exclusions with routine completions so the decision is hidden.
    changed = {k for k, v in new.items() if v["status"] != old.get(k, {}).get("status")}
    excluded = {k for k in changed if new[k]["status"] == "Excluded"}
    completed = sample({k for k in changed if new[k]["status"] == FULL})
    # A missing citation can only be judged immaterial after independent review.
    completed.update(
        k
        for k, row in new.items()
        if row.get("audit_outcome") == "Complete with limitations"
        and (k in changed or row != old.get(k))
    )
    flags["completion_sampled"] = len(completed)
    extra_sample = sample(
        {
            k
            for k, r in new.items()
            if r.get("available_basis") == "Audited to available evidence"
            and (
                old.get(k, {}).get("available_exhausted") != "Yes"
                or old.get(k, {}).get("checks") != r.get("checks")
            )
        }
    )
    flags["additional_partials_sampled"] = len(extra_sample)
    access = {
        k
        for k, r in new.items()
        if r.get("available_basis") == "Access exhausted" and old.get(k) != r
    }
    flags["access_to_check"] = len(access)
    for k in excluded | completed | extra_sample | access:
        review.append({"task": "report", "record": k, "source": new[k]["source"]})
    if any(not r["source"].strip().startswith(("https://", "http://")) for r in review):
        raise ValueError("Provide source links for every independent check")
    # Keep locators from the same paper together so it needs to be opened once.
    flags["distinct_records_to_check"] = len({r["record"] for r in review})
    return sorted(
        review, key=lambda r: (order(r["record"]), order(r["task"] + r.get("id", "")))
    ), dict(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--base",
        default="HEAD",
        help="Earlier tracker revision, default HEAD before commit",
    )
    parser.add_argument(
        "--history",
        type=int,
        help="Compare this many ledger changes through base instead",
    )
    parser.add_argument(
        "--packet", type=Path, help="Single new research directory for this checkpoint"
    )
    parser.add_argument(
        "--blind",
        type=Path,
        help="Create a new JSONL file for a reader outside the repo",
    )
    parser.add_argument(
        "--inputs",
        type=Path,
        help="Reader JSONL with rank, title and abstract. Without it all new screens are sent for review.",
    )
    args = parser.parse_args()
    if args.history is not None:
        if args.history < 1 or args.packet or args.blind or args.inputs:
            parser.error("Use --history with a positive count and no packet or output")
        reports = list(history(args.history, args.base))
        print(
            json.dumps(
                {
                    "checkpoints": reports,
                    "mean_net_full": sum(r["net_full"] for r in reports) / len(reports),
                },
                indent=2,
            )
        )
        return
    old, new = snapshot(args.base), index(read(HERE / LEDGER, "record", "status"))
    summary = compare(old, new)
    if not args.packet:
        summary["tier_changes"] = tier_changes(old, new)
    if args.packet:
        from track import collect

        if index(collect(HERE)[0]) != new:
            raise ValueError("Refresh progress.csv before making assignments")
        tasks, flags = challenge(args.packet, old, new, args.inputs)
        summary.update(flags)
        summary["tasks"] = len(tasks)
        if args.blind:
            if args.blind.resolve().is_relative_to(ROOT):
                parser.error("Keep blind assignments in external scratch storage")
            with args.blind.open("x", encoding="utf-8") as f:
                for r in tasks:
                    print(json.dumps(r, ensure_ascii=False), file=f)
    elif args.blind or args.inputs:
        parser.error("Specify the new --packet for a blind assignment")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
