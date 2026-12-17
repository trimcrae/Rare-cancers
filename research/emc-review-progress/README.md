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
**2.71% of known records resolved by AI** · 103 fully audited + 32 excluded = 135 of 4,974. 4,839 remain open.

**Review through 2026-12-17** · 4,974 tracked records across all sources, including contextual comparisons.

Paired AI screening covers 2,930 of 2,930 original candidates. 0 still need paired screening. Across all sources, 410 records have at least one claim check (4,437 checks).

| Pending | Partial | Fully audited | Inaccessible | Excluded |
|---:|---:|---:|---:|---:|
| 4,543 | 294 | 103 | 2 | 32 |

Of 294 partial records, 123 have one check and 55 have at least ten. By eligibility, 40 are eligible and 254 await a decision. The two breakdowns overlap.

Checks labelled as conflicting statements include repeat comparisons and contextual studies. They do not count independent errors.

| Current report status | Records with checks | Claim checks | Checks flagging a conflict |
|---|---:|---:|---:|
| Partial | 294 | 1,647 | 344 |
| Fully audited | 103 | 2,699 | 423 |
| Inaccessible | 1 | 1 | 0 |
| Excluded | 12 | 90 | 20 |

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

## Sources and boundaries

This [tracking decision](plan.txt) follows the six December 16 research packets. The first tracker also includes the diagnosis packet's [context](../analyses/2026-12-16-emc-diagnosis/additions/context.csv) and [citing reports](../analyses/2026-12-16-emc-diagnosis/additions/liu.csv). Six records in candidates.csv reconcile four earlier linked keys and two [forward citations](../analyses/2026-12-16-emc-safety/margin/passages.csv). Run `python -B identifiers.py /path/to/receipts` in this directory on the three external files named by key in [sources.json](sources.json) to replay those metadata lookups. Candidate lists can include an abstract, later report, linked notice or contextual control. Other citation lists remain discovery leads until reconciled. Further searches and report-level decisions are needed before estimating coverage of the full literature.
