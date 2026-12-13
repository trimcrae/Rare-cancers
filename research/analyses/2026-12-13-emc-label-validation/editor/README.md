---
id: DOC-EMC-COHORT-COUNT-CHALLENGE
title: When do matching counts hide a change of samples?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test whether equal totals generally imply identical selections across the previously frozen studies.
scope: 466 study files and a separate set of 41 API checks.
audience: [external reviewers, maintainers]
---

# When do matching counts hide a change of samples?

**Equal counts hid a difference in just one study.** Both examples come from the same exchange of labels among [bladder cancer models](../../2026-12-13-emc-cohort-labels/bladder/README.md). These examples demonstrate a possible failure of count checks. They give little evidence that this particular failure is widespread.

| Source | Studies | Terms within studies with unequal counts | Equal counts and same records | Equal counts but different records |
|---|---:|---:|---:|---:|
| Frozen files | 466 | 1,085 | 3,291 | 2 |
| Separate API checks | 41 | 9 | 908 | 0 |

Each comparison is one dictionary term in one study. We counted all codes with a unique corresponding name where either filter returned a record, ignoring case and differences in whitespace. The two sets may overlap, coincide, or contain one another. We compared the number of rows with each value and the number containing both. A term absent by both filters contributes nothing. Separate terms may share rows. These counts do not represent independent studies or patients.

A missing field or broader label can cause unequal counts. Restricting to studies with at least one [recognized code and unique detailed name on the same row](../../2026-12-13-emc-cohort-labels/contrast/studies.csv) leaves 410 files and 39 API checks. Unequal counts fall to 647 and 7, respectively. Both equal-count columns remain unchanged. This restriction does not ensure complete coding within each study. Matching fields can still be incorrect.

## Editorial assessment

A short methodological report could demonstrate why researchers should record both the search field and the overlap. The [lung squamous study](../../2026-12-13-emc-cohort-labels/lusc/README.md) has the strongest published independent support for interpreting a discrepancy. The [EMC study](../../2026-12-13-emc-cohort-labels/labels/README.md) illustrates disappearance from a name search but cannot tell us which individual diagnoses are correct. The bladder example shows the limit of an easy safeguard. It cannot establish biological differences.

[Zhi and colleagues, version 2](https://www.medrxiv.org/content/10.64898/2026.10.10.26365222v2.full) analyze a different mechanism, combining blood and tumor calls on patient keys. Their comparison of differently spelled broad labels across study mixes limits novelty. Their account of the software contains placeholder repository links. We cannot establish which underlying fields their code used or claim an effect on their results. A defensible contribution here is the measured consequence of alternative filters applied to identical sample records, including where the filters agree. The occurrence of inconsistent names alone is already known.

## Verification

The [plan](plan.txt) predates this enumeration but follows observation of the bladder example. Run `python check.py` to verify [saved counts](selections.csv). Add `--raw DIR [DIR ...]` with the [466 checked files](../../2026-12-13-emc-cohort-labels/scope/README.md) to recompute them, reusing the [API table](../../2026-12-13-emc-cohort-labels/api/counts.csv) and [dictionary and parser](../../2026-12-13-emc-cohort-labels/contrast/check.py). This is an additional analysis under the same rules, without new clinical adjudication. [Other source receipts](sources.json).
