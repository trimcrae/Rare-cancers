---
id: DOC-EMC-LUNG-RETRIEVAL-METHODS
title: Checking targeted reference recovery and historical screening
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Document selections, controls, sources and remaining checks for the lung retrieval analysis.
scope: Retrospective study-level retrieval on saved public evidence.
audience: [external reviewers, maintainers]
---

# Reproducing the comparison

Run `node check.cjs` with Node 18 or newer from this directory in a checkout of the repository. No downloads or additional packages are needed. The program reads the earlier studies' extracts, reconstructs all five output tables in memory and compares them to the saved files. The [input manifest](inputs.json) identifies the source revision and Git blob IDs. See the [exploratory rationale](plan.txt), [results](README.md) and [program](check.cjs). The plan records a sequence of exploratory questions. It was assembled during the analysis, after preliminary results were visible.

## How the reference check works

Use the [study rows](../2026-12-15-emc-bone/rad/crosswalk.csv) and [published articles](../2026-12-15-emc-bone/rad/references.csv). The 53 displayed rows and the 58 included publications are different populations. The original [data checks](../2026-12-15-emc-bone/rad/check.py) and [source log](../2026-12-15-emc-bone/rad/sources.json) document the table extraction, publication list, PubMed verification and XML identifiers. This analysis reuses those checks. No current publisher version check was possible here.

For each selection, collect the distinct PMIDs obtained from the printed numbers. Count how many belong to the set of PMIDs matching the study names. This credits a correct paper even when it was found under the wrong name. In [leads.csv](leads.csv) the column `also_found_by_row_in_18` shows which selected row leads to the intended paper by number. An empty cell means no printed number in the selection gets there. The direct match column of [scores.csv](scores.csv) requires that the number be correct on the same row. Nobody's actual search behavior was observed.

### Check against other selections of the same size

The difference between 52 of 53 and 7 of 18 might just reflect how many rows are followed. To test this, draw an arrow from each row to the row named by its printed number. Numbers on each side are unique. The result is a path of 42 rows whose last number points outside the table, a cycle of seven rows and four rows pointing to themselves. Recovery counts arrows with both ends selected. A self-match needs only one row.

- In a uniform selection of 18 rows, the expected number recovered is 4 × 18/53 + 48 × 18 × 17/(53 × 52), or 6.688.
- We also held the treatment mix fixed, selecting nine of the 38 surgery-only rows, eight of the 11 radiation-only rows and one of the four rows with both. This gives 107,587,682,400 possibilities. These labels are derived solely from the displayed treatment columns.
- The program counts selections by stepping along each component. It retains the number selected in each group, the recovery count and whether the first and preceding rows were selected. It counts the last link back to the first only for cycles. The totals agree with the binomial counts. A brute-force check on 13 rows includes a path, a cycle and a self-match. See [all counts](controls.csv). These are descriptive comparisons conditional on this table, without a model of clinical effects or a statistical significance claim.

## Screening checks and limits

The [historical search](../2026-12-13-emc-lung-outcomes/search/README.md) and [title repair](../2026-12-13-emc-clinical-search/titles/README.md) supply all 646 title fields. We used the later title only if missing. Additional means absent by PMCID from the historical lung decisions. It does not mean unseen across the entire project. We kept the separate [trial question](../2026-12-13-emc-trials/survey/README.md) distinct. In the 945-record trial inventory the 659 core papers and supplemental searches overlap.

For the file comparison, match on PMCID and require equal, nonempty SHA-256 values for the article. The published record, the table, the supplement, the patient and the outcome remain different units. Equal fingerprints establish agreement of the stored receipts. They do not mean a fresh download or an independent source. The [expanded scan](../2026-12-15-emc-bone/mixedbone/sources.json) shares cached files with the [Bologna](../2026-12-15-emc-bone/tetta/sources.json) and [Novikov](../2026-12-15-emc-bone/sabr/sources.json) checks.

**Verification scope.** Work began 15 December 2026 at 04:58 UTC on the online repository. The coordinator and three AI reviewers checked the study set, historical overlap, treatment columns and exact controls. A separate attempt to access primary reports could not start. The limit was seven slots. Model and effort were inherited. Usage was unavailable. The analysis took about 11 minutes before staging. The program ran in V8 with a file reader backed by the GitHub content at the recorded revision. Mutated reference numbers, XML identifiers, source fingerprints and output tables failed the checks as expected. These are computational checks, with no independent human review.

**Handoff.** The local shell was unavailable. Before integration, compare this research branch with current main, run the Node command on disk, then run the ordinary repository preflight. No full publication verification was attempted. This check evaluates retrieval and preserves all pending leads. It does not adjudicate the primary clinical eligibility of all 18 studies. No manuscript change.
