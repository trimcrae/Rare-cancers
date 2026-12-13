---
id: DOC-EMC-LABEL-VALIDATION
title: Does the choice of diagnosis field still matter after expanding a search?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test alternative explanations and measure how often diagnosis filters change the samples used for research.
scope: cBioPortal Datahub public release, separate live checks, and archived OncoTree vocabularies.
audience: [external reviewers, maintainers]
---

# Does expanding a diagnosis search restore missing records?

**For extraskeletal myxoid chondrosarcoma (EMC), the difference persists.** The [blood sequencing file](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/msk_ch_2023/data_clinical_sample.txt) gives ten samples the code EMCHS and the detailed name Ewing Sarcoma. Searching the detailed field for EMC's full dictionary name yields zero. These samples cannot provide lung tumor response measurements. Their labels show how a researcher could miss a whole coded group or include it in a different research cohort. No pathology error or effect on the source study has been established.

## Could historical names, synonyms or broad categories account for the difference?

- [Vocabulary history](history/README.md) places the two diagnoses on separate branches in all 27 dated OncoTree versions checked. Of 42,714 rows, 38,570 resolved under both the stable release listed at deposit and the portal dictionary. In this common subset, 12,997 remain on different branches under both vocabularies. One changed classification. Another 1,789 records resolved only with the older vocabulary. All were in the glioma group.
- [Other terms](aliases/README.md) include eight additional records with the generic MYCHS code in this file. We found no basis to reclassify these as EMC. In all 466 fixed study files we found 105 EMCHS codes and 107 matching full names, with just 94 records shared. Ten coded records have the Ewing name, one cell-line record lacks a detailed name, and thirteen names lack a code. In the 41 separately checked live studies the 15 coded records matched by name. Some files may describe the same people.
- [Source meaning](meaning/README.md) matters. The data specification allows grouping. Among 8,656 unambiguous public-key comparisons with the same broad cancer type and code across two MSK exports, 3,443 have different detailed names. For 3,326 of these the vocabulary recognizes the code. It gives the name in the 2017 file in 3,263 cases, the name in the index file in zero, and neither in 63. Shared strings cannot prove patient identity. This comparison establishes vocabulary alignment only.
- [Portal software](portal/README.md) can pass either field to a filter. The offline check used the released query construction code. We did not test a deployed interface, infer the frequency of either choice or infer the diagnoses.

## Broader matching helps in some comparisons

The [plan](PLAN.md) fixed the broader search before this calculation, after seeing [exact-filter results](../2026-12-13-emc-cohort-labels/reuse/README.md). We tested all 871 dictionary terms with a unique name. Exact selection uses either the code or its corresponding detailed name. Expanded selection includes each narrower term underneath it. The code side accepts any recognized descendant code. The name side requires an unambiguous dictionary name. We counted each sample at most once per filter and term.

We tested a measurable consequence by holding the binary outcome fixed. Does the sample have at least one entry in the public blood mutation file? A gap is the absolute difference in the two percentages, in percentage points. We calculated gaps only when both filters returned at least 20 samples. An empty filter has no defined percentage. The five-point threshold is illustrative. A file entry cannot establish tumor mutation status or a clinical outcome.

| Rule | Terms with ≥20 by either filter | Different membership | No name hits | ≥20 by both | Median gap | Maximum | Gaps ≥5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Exact | 187 | 183 | 144 | 34 | 1.84 | 12.42 | 9 |
| Expanded | 255 | 232 | 154 | 85 | 0.47 | 21.79 | 13 |
| Same 34, exact | 34 | 30 | 0 | 34 | 1.84 | 12.42 | 9 |
| Same 34, expanded | 34 | 30 | 0 | 34 | 1.61 | 12.42 | 9 |
| Newly eligible by both, expanded | 51 | 32 | 0 | 51 | 0.10 | 21.79 | 4 |
| No narrower terms, exact | 152 | 148 | 116 | 29 | 1.80 | 12.42 | 8 |

No eligible term was empty by code. Expanding the search brought in many broad categories with small gaps. The maximum expanded gap came from the organ category Eye. Its code-based search selected 208 samples with 60 entries at sample level. The name-based search selected 85 with six. The largest exact difference came from thymic carcinoma, with 11 of 25 versus 24 of 76. Both examples were identified after inspection. The term sets overlap and their mix changes under expansion. Among the 702 uniquely named terms with no children, the eligible sets were unchanged. EMC and Ewing sarcoma have no narrower terms. EMC remains too small for the gap comparison.

## What did each detailed name actually select?

**In all 34 exact comparisons, the name search included every record selected by code.** We tested whether the detailed name behaved like the broad cancer category. For each name, all of its records belonged to one broad category. Each of the 34 names mapped to a different category. For 25 the detailed name selected the entire category. For the other nine it missed just one record each.

This check followed a separate computational review. It supplies a concrete alternative explanation. Comparing the codes to the corresponding broad categories yielded the same nine gaps of at least five percentage points. The median absolute gap was 1.70 points. The detailed fields behave much like broad groups in these comparisons. We do not know whether grouping was deliberate. No pathology records were used.

- Of the 34 original comparisons, expanding the two selection rules changed just four. All nine differences that reached five points still did so. The 51 additional terms do not describe a change within those original 34 terms. The 85 expanded comparisons yielded 83 distinct pairs of sets. AMPCA and AMPULLA_OF_VATER gave the same pair, as did GBC and ICPN. Each term still contributes once to the term-level analysis.
- Among the original 34, the 30 with different membership illustrate what happens when the name filter adds records to the code filter. Some percentages rise and others fall. The file-entry check is a demonstration of cohort sensitivity. It cannot address the benefits or harms of treatment.
- The [catalog description](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/msk_ch_2023/meta_study.txt) mentions 47,532 samples. We used the 42,714 samples shared by the distributed sample table, sequencing list and panel matrix. We did not infer a reason for the difference.
- [Table of 34 selections](grouping.csv) and [reproduction](grouping.py). The final column counts additions to the two expanded filters summed across filters. It does not deduplicate additions across the two. Run `python grouping.py --fetch` for a new calculation using both original files. The local replay checks set inclusion, category membership, the saved entry counts against bounds and differences in all three comparisons. A separate implementation using sets and the same public files produced the same counts, thresholds and median gaps.

## What a simple count check would miss

[All study and term comparisons](editor/README.md) show 1,085 unequal counts and 3,291 equal sets in the fixed files. Only two more comparisons gave equal counts with different rows. Both reflect the same exchange of labels among experimental models in one bladder study. There was no such example among the 41 separate live checks. Missing fields can also make counts unequal. [Other files with different branches](../2026-12-13-emc-cohort-labels/contrast/README.md) show why a count discrepancy alone cannot diagnose its cause.

## Research decision

Keep a methods report for private author review. The new evidence is the change in membership and in a fixed research summary under alternative filters. The EMC example motivated this audit. The outcome comparison is across other terms, not an EMC treatment result. [Prior work](../2026-12-13-emc-cohort-labels/priority/README.md) and the [revised preprint](editor/README.md) limit broader novelty claims. This checkpoint also corrects the earlier preprint citation to the first author on its published byline.

Report both selection fields, study and vocabulary versions, the number in common, and the sample source before analyzing a rare cohort. Check disagreement against source definitions. If no reference can resolve it, repeat with both definitions and withhold diagnosis-dependent conclusions. A maintainer's mapping rule or documented purpose for grouping could resolve the cause and change the recommended selection. No use of these records for care decisions is supported.

## Reproduction

Run `python replay.py` with Python 3.12 to reconcile this study and the [original evidence](../2026-12-13-emc-cohort-labels/README.md) offline. Run `python descendants.py --fetch` to recompute the [expanded table](descendants.csv) directly from the clinical and mutation files verified against [SHA-256 receipts](../2026-12-13-emc-cohort-labels/reuse/sources.json). Alternatively pass `--raw DIR [DIR ...]` with files named by their receipt keys. Counts of samples with entries are omitted for selections below ten. The prior analysis separately verifies the sequenced list, panel assignments and a second SQL calculation. Each linked folder explains additional raw checks.

The cBioPortal Datahub and original study authors supplied public data. Consult the [Datahub license and exceptions](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/README.md#license). Aggregate Datahub-derived tables here are provided under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/) where applicable. We distribute no sample or patient keys.

One lead worked from 55811a9e21 with six concurrent Codex checks of history, aliases, interpretation, software, comparative methods and the [clinical alternative](../2026-12-13-emc-survival/README.md). The seven available slots included the lead. This is reuse of public data with computational cross-checks. The studies, historical snapshots, agents and alternate analyses do not constitute independent clinical replications.
