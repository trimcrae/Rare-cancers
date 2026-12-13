---
id: DOC-EMC-COHORT-SELECTION
title: When a rare cancer disappears from a diagnosis search
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Determine how choosing a diagnosis field changes public research cohorts and the results computed from them.
scope: An EMC example, a fixed cBioPortal release, complementary public API observations and tests of research reuse.
audience: [external reviewers, maintainers]
---

# When a rare cancer disappears from a diagnosis search

**In one public blood sequencing study, a researcher searching for extraskeletal myxoid chondrosarcoma (EMC) by name would find zero records. Searching by its code finds ten.** The same ten records carry the detailed name “Ewing Sarcoma.” This is a discrepancy between fields used to select research samples. We have no evidence that a patient was misdiagnosed or that the published clinical study drew the wrong conclusions.

The problem came up while searching public studies for treatment observations in EMC. [Stonestrom and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10875331/) studied blood cell clones in people with solid cancers. Their data are unsuitable for measuring lung tumor shrinkage. They do allow a direct test of whether the choice of diagnosis field changes the research sample and a summary calculated from it.

## What a researcher would get

The [public file](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/msk_ch_2023/data_clinical_sample.txt) gives both a short code and a detailed diagnosis name. We used the portal dictionary to look up the corresponding name for each code. Each filter ran against the same 42,714 rows.

| Cancer searched | By code | By detailed name | Same records in both |
|---|---:|---:|---:|
| Extraskeletal myxoid chondrosarcoma | 10 | 0 | 0 |
| Ewing sarcoma | 118 | 452 | 118 |
| Sclerosing epithelioid fibrosarcoma | 12 | 1,769 | 12 |

Among 38,570 rows with a recognized code and an unambiguous name, 12,998 pointed to terms where neither was a more specific version of the other. The [original file, later release and live API](labels/README.md) agree on the index study's fields. They distribute the same source data. None independently establishes the correct diagnosis.

**It matters even when the researcher keeps the rest of the analysis identical.** Among 187 dictionary terms where either filter found 20 or more samples, the two filters selected different records for 183. Just 34 terms yielded 20 or more samples both ways. For nine of those, switching filters changed the fraction with an entry in the public blood mutation file by at least five percentage points. This threshold is illustrative. The [full calculation](reuse/README.md) and [second implementation](reviewer/README.md) describe the denominators and restrictions. Even with a single sequencing panel and stricter terminology rules, six of 33 comparisons crossed five points.

## How far the finding extends

- **Study files.** We verified 466 of 507 public sample files in a fixed release. The [broad group comparison](scope/README.md) found 32 categories in the index study with multiple codes sharing one detailed name. No other verified file showed that exact pattern after excluding missing-value labels. The original whole-file test found no positive study. We added the within-category test after seeing early results.
- **Other studies.** The [live checks](api/README.md) covered the remaining 41 study IDs separately. Two additional groups shared one name across codes. Both have plausible grouping explanations. All 15 records coded EMCHS in this second set carried the expected name. Studies can overlap. These figures must not be added as independent patients.
- **Counterexamples.** The [hierarchy comparison](contrast/README.md) flagged ten other release files. A [lung study](lusc/README.md) had different-branch terms for all 108 records. A [bladder study](bladder/README.md) gives eight upper-tract records under each selection, with just one shared. All the differing records in that example are experimental models. Even perfectly matching counts can hide a different set of samples.
- **Scope.** [Software and controls](compare/README.md) show why the detailed name matters and why code agreement alone cannot prove accuracy. [Prior work and repository history](priority/README.md) include a recent analysis of this same blood study. Its comparison of broad names across studies differs from testing alternative selection fields inside the same file.

## What to do with a public cohort

Before estimating anything for a rare cancer, report the exact study version, sample source, vocabulary and selection fields. Compare both membership and counts. Check the discordant records against original study definitions. Keep models separate from patient tissue and blood separate from tumor. If no source can adjudicate the discrepancy, carry both definitions through the analysis or mark the cohort indeterminate. A [local file checker](contrast/README.md) is provided. It requires no upload.

## Research decision

**Continue toward a paper on reproducible cohort selection.** The useful result is the size of a difference in research summaries under realistic alternative filters, confirmed by a separate calculation. A paper on the efficacy of a treatment or the prevalence of clinical errors is unsupported. No analysis here identifies which patients should receive any treatment.

Before submission, seek clarification of intended grouping and vocabulary versions from maintainers if authorized. A documented transformation that explains the fields would change the interpretation and the recommended filter. It would leave the measured difference between the two exported selections intact. The next scientific check is to evaluate an independent release or historical vocabulary with rules fixed before reading the results. Retain any findings that reduce or explain the disagreement. If these checks leave only a known and documented distinction without a useful consequence for analysis, retain the dataset note and shelve the standalone manuscript.

## Reproduction and review

Run `python replay.py` with Python 3.12 to check the saved aggregate tables offline. It does not redownload source data. Each section describes additional checks against raw public sources. The [data file retrieval script](scope/download.py) checks hashes and requires a cache outside the repository. The original study workbook check uses openpyxl. No individual sample or patient keys are in the distributed analysis tables.

This was an exploratory investigation on December 13, 2026. The work started at revision `228ea4f903`. The lead coordinated up to six parallel checks within seven available slots. The source audit, comparisons, literature search, adverse examples and second implementation used Codex. The SQL reviewer saw the first implementation. Computational agreement is separate from independent human or pathology review. No GPU or paid external analysis was used.
