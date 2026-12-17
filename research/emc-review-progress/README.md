---
id: DOC-EMC-REVIEW-PROGRESS
title: How far has the EMC literature review progressed?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-17
purpose: Track every candidate from discovery through full audit with independent human review recorded separately.
scope: The original EMC systematic search and subsequent registered reports, including contextual comparisons.
audience: [maintainers, external reviewers]
---

# Audit every eligible EMC paper

[Download the Excel tracker](EMC-review-progress.xlsx) · [Filter the records on GitHub](progress.csv) · [Review protocol and amendments](../analyses/2026-12-16-emc-systematic/protocol.md) · [Evidence index](../EMC_EVIDENCE_INDEX.md)

<!-- coverage:start -->
**4.98% of known records resolved by AI** · 262 fully audited + 54 excluded = 316 of 6,348. 6,032 remain open.

**Review through 2026-12-17** · 6,348 tracked records across all sources, including contextual comparisons.

Paired AI screening covers 2,930 of 2,930 original candidates. 0 still need paired screening. Across all sources, 548 records have at least one claim check (6,056 checks).

| Pending | Partial | Fully audited | Inaccessible | Excluded |
|---:|---:|---:|---:|---:|
| 5,763 | 267 | 262 | 2 | 54 |

Of 267 partial records, 122 have one check and 39 have at least ten. By eligibility, 40 are eligible and 227 await a decision. The two breakdowns overlap.

Checks labelled as conflicting statements include repeat comparisons and contextual studies. They do not count independent errors.

| Current report status | Records with checks | Claim checks | Checks flagging a conflict |
|---|---:|---:|---:|
| Partial | 267 | 1,352 | 261 |
| Fully audited | 262 | 4,594 | 818 |
| Inaccessible | 1 | 1 | 0 |
| Excluded | 18 | 109 | 23 |

Independent human verification is documented for 0 reports. The number of eligible EMC papers remains open.
<!-- coverage:end -->

## What counts as progress?

The goal is a full audit of every identifiable eligible paper on extraskeletal myxoid chondrosarcoma (EMC), in every language and across the clinical, secondary and research streams. Aim to account for every candidate. Keep reports from the same study linked. The protocol cutoff remains 15 December 2026. Tag later material in the dated research packet and keep it separate in any synthesis. New searches can expand the queue. A paper may have no errors. The unit here is a bibliographic record, distinct from a patient, a study or an independent error.

| Audit status | Interpretation |
|---|---|
| Pending | No claim check or paper decision yet. The record may have been screened. |
| Partial | At least one check or documented partial review. This can be a check of a citation or supporting comparison. It says nothing about eligibility or the rest of the paper. |
| Fully audited | An eligible report has paired screening, claim checks and a documented review of all applicable sections and linked sources. A completed review can still identify unresolvable claims. Record human verification separately. |
| Inaccessible | A documented retrieval barrier blocks the audit. Record what was tried and a concrete reopening route. Missing XML alone cannot establish this. |
| Excluded | A documented ineligibility decision under all protocol amendments with a reason. AI screening votes alone cannot exclude a report. |

**What counts as done?** The first tab divides full AI audits plus documented exclusions by all currently tracked records. Pending, partial and inaccessible records stay open. Reopened decisions and new discoveries can reduce the percentage. Each bibliographic record has the same weight even though a short exclusion takes less work than a large cohort audit. This measures progress through known records. The final eligible denominator and remaining time are unknown. Human verification is separate.

**Reading the workbook.** On the Overview tab the first six comparisons preserve the initial benchmarks. The clinical group combines matching primary or hybrid votes from the original PubMed and title-only screens with clinical leads from the two table checks. The title filter includes the English disease name with optional space or hyphen after “extra”, including plurals and adjoining non-English text. These overlapping groups are planning aids. Archived text refers to the initial PMC XML collection only. Paired screens count assignments on available metadata, including six missing titles. Table inspection and repeated votes do not add new paired metadata screens. No percentage shown estimates the fraction of all eligible reports fully audited.

## Refresh on each recurring run

1. Read the [latest handoff](../EMC_EVIDENCE_INDEX.md), protocol and this tracker on current main. Coordinate with other work. Select consequential open items and continue through untouched reports and remaining sections even when nothing seems wrong. Keep test results that agree, changed conclusions, unresolved outcomes and source limits.
2. Register discoveries once by stable identifier. Place new dated packets under `research/analyses/YYYY-MM-DD-emc-*/`. Use the [existing evidence schema](../analyses/2026-12-16-emc-safety/evidence.csv), unique check IDs and the same record across packets. The builder reads `additions/records.csv`, `screen/roster.csv` with its `votes.csv` and `decisions.csv`, and `evidence.csv` from these packets. Use [candidates.csv](candidates.csv) for additional identifiers or aliases. Reconcile identifier conflicts before proceeding. Register any new discovery lists or screening formats explicitly and test them. Four missing titles use [linked metadata](../analyses/2026-12-16-emc-systematic/metadata/linked.csv). Conference and thesis links also use [the earlier census](../literature/emc-census-2026-09-12/manual-records.json). The original [inventory](../analyses/2026-12-16-emc-systematic/inventory.csv) remains frozen.
3. For explicit decisions maintain one current row per report in [audits.csv](audits.csv). Git preserves earlier versions. Use ISO dates, the canonical record, eligibility (Pending, Eligible or Ineligible), audit status, human review (Pending or Verified), the current check count, a public dossier path relative to `research/`, a reason and the next step. Include the record in the dossier. Only record Verified after actual independent human review with a public “Human verification” entry. Keep all private information out of the tracker. Revisit decisions when new checks, versions or contrary evidence appear.
4. Before declaring a full audit, record the version, claims and source comparisons in the dated packet. Use a CSV dossier with fields `record,area,locator,assessment,outcome`. Cover text, tables, figures, supplements, linked sources and results using those exact area names. Use Checked, Unresolved or Not applicable for the outcome. Unresolved means the source was checked and cannot settle a claim. Explain every inapplicable area. Keep missing applicable sections open. The program checks the presence of records. Scientific completeness and any human review must be checked against the sources.
5. From the repository root, run the following commands with Python 3.11 or later and XlsxWriter 3.2.9. The independent tests also use openpyxl. The second command fails if the derived files are stale.

```sh
python -B research/emc-review-progress/track.py --write
python -B research/emc-review-progress/track.py
python -B research/emc-review-progress/verify.py
```

Inspect the change in counts and remaining work. Include the refreshed workbook, [CSV](progress.csv) and summary in the research checkpoint. Use the normal repository checks and verify remote integration. Refresh the shared copy from the verified workbook and give readers the stable tracker link. Do not edit generated counts or the workbook by hand. If nothing changed, avoid an empty checkpoint.

## Efficient review with independent checks

**Provisional lower-cost screening is suspended as of [the intervals checkpoint](../analyses/2026-12-17-emc-intervals/screen/README.md).** Both provisional readers missed mixed-cohort signals. One returned the same classification for 36 consecutive papers, including clinical trials. Two fresh strong readers repeated the entire batch and screened the late leads. A separate strong reader challenged all 39. Use two independent strong readers for routing until a separate validated trial justifies resuming. Retain caching, source-linked calculations and independent challenge. This supersedes the reader allocation in item 2 below.

**17 December 2026 workflow change, after the [reconciliation checkpoint](../analyses/2026-12-17-emc-reconciliation/README.md).** The question is whether lower-cost preparation frees time for more complete audits while preserving the decisions a careful reader would make. Keep the dated protocol, evidence standards and human review requirements. Historical screens and scientific decisions stay frozen. The pilot affects allocation of AI work.

1. Retrieve each public version once. Keep the URL, date, file digest and exact location. Reuse a verified copy for separate readings and refresh on a version change or new lead. Use Python for deterministic joins, counts and arithmetic. Preserve comparison operators, missing values, units, table headers and footnotes. Escalate uncertain matches, scans, figures and damaged layouts.
2. Give two fresh independent readers the same ranked titles and available abstracts. Use lower-cost agents for these provisional votes, citation matching, metadata and clearly structured rows. Keep each blind to the other's output. Record distinct reader and contributor IDs. Neither an agent nor a script can drop a candidate from a negative screen. Preserve the stronger reader's original-source audit of every scientific extraction and disposition. Use a separate strong reader to challenge possible corrections, exclusions and ambiguous results.
3. For each new screen, keep the existing [roster](../analyses/2026-12-17-emc-reconciliation/screen/roster.csv), votes and decisions formats. Preserve vote order for both report type and material. Include the contributor in `origin` and retain the digest and file key. In scratch storage keep the common input as one JSON object per line with `rank`, `title` and `abstract` (empty string if missing). Compute the SHA-256 digest in the roster from UTF-8 bytes of `f"{rank}. {title}\n{abstract}\n"`. Keep raw text out of the repository. Check source bytes and locators in the dated packet. A digest only tests consistency.
4. After a first tracker refresh and before integration, run the helper below from the repository root. Set `PACKET` to the single new analysis directory and `SCRATCH` to a private working directory outside the repository. If the common inputs are unavailable, omit `--inputs` to send all screens for independent review. Use a fresh filename for every output.

```sh
python -B research/emc-review-progress/batch.py --packet "$PACKET" --inputs "$SCRATCH/inputs.jsonl" --blind "$SCRATCH/challenge.jsonl"
python -B research/emc-review-progress/batch.py --history 5
```

The first command compares the worktree ledger with HEAD. Supply `--base REV` to choose the prior tracker revision. It expects canonical new IDs, with recovered titles and separately recorded [rereadings](../analyses/2026-12-17-emc-panels/screen/README.md) accounted for. Reconcile omissions, repeat identifiers, stale votes, lost pairings and mismatched digests at source. Older rosters without contributor IDs can still be replayed by the tracker. They cannot establish reader independence with this helper.

**Strong challenge.** Send the assignment file and corresponding original evidence to a fresh reviewer. Group tasks for each source together. Reuse prior independent checks only when the question and evidence match. The file omits votes, interpretations and dispositions. It includes all new exclusions, non-compatible findings, uncertain screens, disagreements, missing abstracts, non-English or unknown language, rereads and potential EMC or mixed-study signals. The language and term checks are deliberately incomplete and only add work. Include other plausible signals and every proposed correction manually if needed. The helper mixes in a reproducible 10% sample, rounded up separately, of remaining routine screens, compatible checks and new completions. The sample uses the lowest SHA-256 values with a fixed prefix and stable IDs. This operational sample tests for shared misses. It cannot establish recall or error frequency.

Save the independent reading, source locator, discrepancies, resolution and any repeat work in the dated packet. Assignment alone supplies no verification. If a consequential miss emerges, suspend the affected shortcut, have stronger readers recheck its entire affected batch and any dependent claims, then rerun the tracker and checks. Preserve unresolved work as open. An AI challenge never qualifies as independent human review.

**Evaluation.** The pre-change baseline through `f6890a4c89` is 18, 32, 30, 25 and 31 net new full audits over five tracker changes, mean 27.2. Reproduce with `python -B research/emc-review-progress/batch.py --base f6890a4c89 --history 5`. The history command counts tracker-changing commits. Reconcile them to actual scheduled runs, including runs without a checkpoint. Net full audits subtract records leaving that status. Exclusions, new leads and extra claim checks are separate. Record run time, roles, case mix, coverage, reversals, missed signals and rework. Compare like tasks and include independent review costs. Use real usage or billing information privately when available. Without it, report work and time only. Reassess after five runs, sooner on any material problem.

**Replay check.** On the 419 [reconciliation screens](../analyses/2026-12-17-emc-reconciliation/screen/README.md), material differed on 42 records and report type on 36. Only seven overlapped. Checking both fields exposes 35 disagreements a type-only check would miss. These votes were already in the dated packet. With the original digest-matched inputs, the pilot sent 331 screens for additional checks, including 10 of the 98 routine agreements. The other 88 remain on the ledger under the usual full-text requirements. This measures the review assignment, without estimating time or money saved. No disposition changed.

## Sources and boundaries

This [tracking decision](plan.txt) follows the six December 16 research packets. The first tracker also includes the diagnosis packet's [context](../analyses/2026-12-16-emc-diagnosis/additions/context.csv) and [citing reports](../analyses/2026-12-16-emc-diagnosis/additions/liu.csv). Six records in candidates.csv reconcile four earlier linked keys and two [forward citations](../analyses/2026-12-16-emc-safety/margin/passages.csv). Run `python -B identifiers.py /path/to/receipts` in this directory on the three external files named by key in [sources.json](sources.json) to replay those metadata lookups. Candidate lists can include an abstract, later report, linked notice or contextual control. Other citation lists remain discovery leads until reconciled. Further searches and report-level decisions are needed before estimating coverage of the full literature.
