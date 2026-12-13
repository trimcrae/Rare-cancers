---
id: DOC-EMC-MSK-LABEL-PRIOR-WORK
title: Prior work on cancer labels and cohort selection
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test whether the within-file label discrepancy has an existing explanation and identify the threshold for a useful report.
scope: Public Datahub history, targeted literature searches and selected precedents.
audience: [maintainers, external reviewers]
---

# Prior work on cancer labels and cohort selection

**A recent preprint discusses the same study and inconsistent labels. Its comparison concerns a different field and analysis.** A defensible contribution would quantify how choosing a code or a detailed name changes cohort membership within the same files. The public sources checked do not establish who first noticed this issue.

## Closest overlap

[Zhi and colleagues, medRxiv version 1, Methods and Figure 2B](https://www.medrxiv.org/content/10.64898/2026.10.10.26365222v1.full) studied how pooling specimens by patient could assign blood-derived variants to solid tumors. The analysis included `msk_ch_2023`. [Supplementary Table S6, page 6](https://www.medrxiv.org/content/medrxiv/early/2026/10/12/2026.10.10.26365222/DC1/embed/media-1.pdf) heads its first column **cancer_type label**. It compares spellings of broad names such as “Non-Small Cell Lung Cancer” and “Non Small Cell Lung Cancer” across different study mixes. Table S8, page 8, lists `cancer_type` and `oncotree_code` for the representative tumor record, separately from the blood source of a variant. We found neither an explicit use of `CANCER_TYPE_DETAILED` nor code establishing the raw source of each label. There is no evidence here of an effect on the preprint's results.

## Was this already corrected?

- A GitHub search for the exact study ID in cBioPortal/datahub matched zero issues and five pull requests. [The initial contribution](https://github.com/cBioPortal/datahub/pull/2038), [publication metadata](https://github.com/cBioPortal/datahub/pull/2041) and [sequencing platform](https://github.com/cBioPortal/datahub/pull/2089) do not supply an explanation.
- [Proposal 2232](https://github.com/cBioPortal/datahub/pull/2232) and [proposal 2293](https://github.com/cBioPortal/datahub/pull/2293) concern glioma coding. Both closed without merging. The two proposed files each still have ten EMCHS rows labeled Ewing Sarcoma. These are versions of one study, never independent confirmations.
- [Issue 264](https://github.com/cBioPortal/datahub/issues/264) discusses code maintenance and normalization. [Issue 774](https://github.com/cBioPortal/datahub/issues/774) concerns a misspelled column header in another study. Both predate this dataset.

## What would warrant a paper?

[Peran and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC13652106/) showed that restricting TCGA pancreatic cases by tissue and histology could change published survival associations. [An updated glioma classification](https://pmc.ncbi.nlm.nih.gov/articles/PMC9820617/) examined whether biomarkers retained their performance. [Another group](https://pmc.ncbi.nlm.nih.gov/articles/PMC12137945/) released reproducible classification methods. These studies have evidence beyond discordant strings. [GENIE quality assurance](https://pmc.ncbi.nlm.nih.gov/articles/PMC8863125/) illustrates the role of comparison with source records.

Prioritize a private query to the data maintainers with aggregate examples and version information, subject to author approval. Ask whether grouping was deliberate, which field researchers should use and whether underlying analyses used the distributed labels. For a methods paper, freeze a comparison population and quantify the consequences of changing fields, including stable examples and negative controls. Avoid alleging misdiagnosis, an erroneous published analysis or measured patient harm.

[Search and source receipts](sources.json) include public GitHub searches, PubMed, Europe PMC, PMC and OpenAlex citing works. Searches relied on indexed terms and selected primary reports. Two broader Europe PMC requests timed out. Code outside the linked materials, unindexed discussions and alternate identifiers remain gaps. Run `python check.py` for saved states or add `--download` to recalculate selected aggregate counts in memory.
