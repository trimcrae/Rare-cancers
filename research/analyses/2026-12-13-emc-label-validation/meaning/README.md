---
id: DOC-EMC-LABEL-ORIGIN
title: Do shared study keys support either label?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test alternative explanations for diagnosis names in a fixed cBioPortal collection.
scope: Public staging history, curation instructions and aggregate comparisons within one Datahub release.
audience: [external reviewers, maintainers]
---

# Do shared study keys support either label?

**The discrepancy persists when a second study records the same broad cancer type and the same code under a shared public key.** Among 8,656 such comparisons with MSK-IMPACT 2017, 3,443 detailed names differed. When these disagreements had a code recognized in the portal dictionary, the name in the 2017 file almost always matched the dictionary. This localizes a difference in how the public files label records. It does not resolve individual diagnoses.

## Where the discrepancy first appears

The [June 2024 contribution](https://github.com/cBioPortal/datahub/commit/23a44f95c045d1d40de439ee6426eeaf2595e161) supplied clinical and mutation files, case lists and metadata. It did not include the source clinical system, a transformation script or a rationale for diagnosis grouping. The original clinical file already contained the pattern, as shown in the [earlier comparison](../../2026-12-13-emc-cohort-labels/compare/README.md). Reproduction in the portal cannot serve as independent validation.

The [contemporaneous curation instructions](https://github.com/cBioPortal/datahub-study-curation-tools/blob/1b655873cd37e6eeaeb0a939aedf80cac11c823d/internal_data_curation_automation/README.md) describe filling missing fields. The [lookup](https://github.com/cBioPortal/datahub-study-curation-tools/blob/1b655873cd37e6eeaeb0a939aedf80cac11c823d/internal_data_curation_automation/generate_ct_ctd.py#L50-L66) pairs each code with a main type and the node's own name. The [assignment logic](https://github.com/cBioPortal/datahub-study-curation-tools/blob/1b655873cd37e6eeaeb0a939aedf80cac11c823d/internal_data_curation_automation/generate_ct_ctd.py#L138-L153) preserves an existing populated name unless replacement is requested. The [formatter in that version](https://github.com/cBioPortal/datahub-study-curation-tools/blob/1b655873cd37e6eeaeb0a939aedf80cac11c823d/internal_data_curation_automation/generate_ct_ctd.py#L77-L84) appears to append only separators. This is evidence of the intended field definitions. We have no evidence that this code successfully generated these study files.

Of 42,302 usable triples of broad type, code and detailed name, seven of 508 codes occurred with multiple names. A rule assigning just one name per code must differ from at least seven rows. A rule assigning one name per broad type must differ from at least 17 rows across 16 of 71 types. We counted all rows outside the most frequent name for each key. Thus neither simple rule exactly reproduces the data. Both fit most rows. In an exploratory check of the 17 exceptions to the broad grouping rule, 15 names matched their code's dictionary name. A deliberate grouping with exceptions, a change between coding systems, upstream data handling and a mapping problem all remain possible. No inspected source says a detailed diagnosis was substituted for privacy.

## Within-release check

We compared de-identified key strings in clinical tables from [one distribution](https://github.com/cBioPortal/datahub/tree/d5f07cdbc33a25089222f91c6ec07a972da783a4/public). The index was msk_ch_2023 (Stonestrom et al.). We selected MSK comparison files from the earlier EMC screen and the earlier clonal hematopoiesis study. Each comparator used a separate join to the index. No patient-level data are supplied here. We did not use mutation profiles, dates or information outside Datahub to link records.

| Comparator | Shared key strings | Single distinct diagnosis triple in each file | Same broad name / both given | Same code / both given | Same detailed name / both given |
|---|---:|---:|---:|---:|---:|
| [MSK-IMPACT 2017, Zehir et al.](https://www.cbioportal.org/study/summary?id=msk_impact_2017) | 9,602 | 9,519 | 9,226 / 9,519 | 8,819 / 9,519 | 5,384 / 9,383 |
| [MSK sarcomas, Nacev et al.](https://www.cbioportal.org/study/summary?id=sarcoma_mskcc_2022) | 2,045 | 2,045 | 1,965 / 2,045 | No code column | 678 / 2,045 |
| [Earlier clonal hematopoiesis study](https://www.cbioportal.org/study/summary?id=msk_ch_2020) | 23,198 | 23,198 | 22,029 / 23,097 | 3,125 / 23,097 | 2,192 / 22,877 |

The first comparison uses 10,336 distinct keys in the other study. The second uses 2,138 and the third 24,146. We excluded 83 ambiguous comparisons in the first row. Counts are specific to each field and must not be added across studies. Matching public keys are useful consistency checks. There is no verified cross-study patient crosswalk or proof of shared specimens. Different tumors, collection times or coding updates could also contribute.

As a check against completely unrelated keys, the expected broad-name matches under random reassignment preserving each file's broad-name totals were 638.25, 730.16 and 1,633.94 respectively. We summed the products of each broad category's two marginal counts and divided by the number of jointly observed broad names. This is a descriptive comparison. It cannot establish identity.

## Which side agrees with the vocabulary?

Following the initial comparison, we restricted to unambiguous pairs with all six fields supplied and identical broad name and code. Among 3,443 different detailed names in the 2017 comparison, the portal dictionary resolved the shared code for 3,326 pairs. The 2017 name matched the code's dictionary name in 3,263, the index name in zero and neither in 63. This is directional evidence of vocabulary mismatch, subject to version and naming differences.

In the earlier clonal hematopoiesis comparison, 3,102 pairs met the same-code and broad-name restriction. Names differed in 1,170. All 1,055 with recognized codes favored the older name by that criterion. **Most comparisons in this earlier study failed the same-code condition.** A consistent label and code can both reflect a grouped category. Selecting a replacement automatically would be unjustified.

## Scope and reproduction

The [Datahub license](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/README.md#license) and [portal FAQ](https://docs.cbioportal.org/user-guide/faq/) describe public reuse under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/) unless otherwise specified. The aggregate table is available under that license. The three comparisons use only co-distributed MSK clinical tables. The Foundation Medicine sarcoma series uses a different source. We omitted MSK-MET from joining because its study metadata lists separate reuse terms. Data were checked on 13 December 2026.

[Aggregate results](paired.csv) · [Source receipts](sources.json) · [Computation](check.py)

Run `python check.py` for internal checks, `python check.py --fetch` to verify the public file hashes and recompute, or supply a local directory containing the pinned files by receipt key. The script compares strings after trimming and excludes blanks, NA, N/A, Unknown, UNK, Not Available and Not Applicable. It retains one diagnosis triple per key when repeated rows all have the same triple. It retains the comparison in memory and exports only counts.
