---
id: DOC-EMC-REUSE-CHALLENGE
title: Do the selection differences survive stricter checks?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check all eligible public-file selections through a second computation and test two alternative explanations.
scope: The pinned msk_ch_2023 clinical and mutation files and the frozen portal terminology.
audience: [external reviewers, maintainers]
---

# Do the selection differences survive stricter checks?

**Yes, as a problem in how researchers select records.** This supports a focused database report or request for clarification. It provides no basis to correct an individual diagnosis, the original study's analysis or patient care.

A second AI reviewer read the first implementation and then wrote an independent SQL calculation using the same underlying inputs. This checks arithmetic and selection logic. It provides neither a blinded evaluation nor clinical verification.

## Reproduction

The clinical file contained 42,714 distinct sample keys and 42,714 distinct patient keys. Every sample was in the sequenced list and matched its panel in the matrix. The mutation file contained 30,075 entries across 15,845 distinct samples, all in the sequenced set. We counted a sample only once. Lack of an entry need not mean that the person had no blood-cell clone.

The SQL extraction reproduced every value in the [selection table](../reuse/selections.csv). Of 871 codes whose dictionary names are unique, 187 had at least 20 records selected by either field. Another row, EMCHS, was included for the original question. All 10 EMCHS-coded records were absent from the exact name selection. The empty selection has an undefined fraction with a mutation entry.

- Of 187 terms, 183 changed membership. The exact name found zero records for 144 terms. These term counts are neither numbers of patients nor independent observations.
- Both routes found at least 20 records for 34 terms. They had nonempty overlap in every case. Across those terms the median absolute difference in the percentage with any mutation-file entry was 1.84 percentage points. Nine differences reached 5 points. With a minimum of 100 per route, 6 of 23 differences reached 5 points.

## Challenges

Before the panel check we specified a repeat within the single most common gene panel to test sensitivity to mixing measurements. IMPACT468 covered 30,623 records. There were 33 terms with at least 20 records under both filters and some overlap. Seven differences reached 5 points. The median absolute difference was 2.22 points and the largest was 8.74.

After inspecting those results we added an exploratory check. We kept only the 22,619 records with matching terms plus 12,998 whose code and uniquely resolved label are on separate branches. That excludes differing levels of specificity and uncertain mappings. Then we restricted to IMPACT468 again. Six of 33 comparisons still reached 5 points. The median absolute difference was 1.94 points and the largest was 8.49. Lowercasing ASCII text and trimming ordinary spaces resolved no additional exact disagreements.

These selected comparisons can change composition. They do not estimate prevalence, give a significance test or show that either field is clinically correct. Five points is an illustrative threshold. Restricting to a single panel cannot control for case mix or distinguish intentional grouping from incorrect curation. The historical files show that even fields agreeing with each other may carry very little subtype information. The effective unit for the unusual mapping pattern is one study. Reports, categories and data distributions may overlap.

## Reproduction instructions

Run `python independent.py PACKET RAW CLINICAL` with the parent analysis directory, a folder containing the three original files `data_gene_panel_matrix.txt`, `cases_sequenced.txt` and `data_mutations.txt`, and the clinical file saved as `msk_ch_2023_clinical_sample`. The [pinned download receipts](../reuse/sources.json) identify the inputs. Python uses an in-memory database. It checks input hashes and emits aggregate results only.
