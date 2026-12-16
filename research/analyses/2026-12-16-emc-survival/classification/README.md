---
id: DOC-EMC-SURVIVAL-CLASSIFICATION-20261216
title: Which diagnosis owns the seven years of follow-up?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve two screening disagreements and prevent inappropriate assignment of patient outcomes to EMC.
scope: Vasella and Dermawan reports with their references and citing articles as context.
audience: [external reviewers, maintainers]
---

# Which diagnosis owns the seven years of follow-up?

**An EMC diagnosis changed after the tumor was tested again.** A later review lists this same case. Count the diagnostic revision once. Keep the years without recurrence out of EMC outcome estimates. In the second paper, reporting a gene associated with EMC leaves the diagnosis open.

## How the first case changed

[Vasella et al.](https://doi.org/10.1007/s00428-021-03160-z) describe an initial diagnosis of extraskeletal myxoid chondrosarcoma (EMC) by exclusion. On [page 1108](https://pmc.ncbi.nlm.nih.gov/articles/PMC9033707/), they say a test for rearrangement of the NR4A3 gene was unavailable at the time. The negative EWSR1 finding on page 1111 addresses another gene. Later testing detected an RGAG1-BCOR fusion in the tumor. The authors conclude on page 1113 that this was a BCOR-rearranged sarcoma. Their account is a transparent revision. Preserve this first-hand diagnostic history as a reclassification control and remove the case from final-diagnosis EMC analyses, including molecular material. There is no molecularly confirmed EMC sample here.

The patient had surgery and radiotherapy. The later nodal spread and immunotherapy relate to a separate melanoma. The [BCOR review](https://doi.org/10.1097/MPH.0000000000002480) links Table 2 directly to Vasella in reference 41. Its follow-up of 84 months without disease is consistent with converting the abstract’s seven years to months. Use the original case history’s more precise 87 months from sarcoma diagnosis. Exact rounding practice is unknown. A [second citing report](https://doi.org/10.3390/cancers15030898) uses this finding as evidence for the fusion partner in its Introduction and Discussion, reference 18.

**Retain the correct molecular count.** Results and Discussion on page 1111, Figure 3 and [supplements 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9033707/#associated-data) support two products in each direction across the two genes. The first analysis reported three products and additional work found a fourth. The slides show two BCOR-first diagrams and one RGAG1-first diagram, with the fourth product represented in the main article. These all concern one tumor. Functional interpretation remains predictive.

**Small corrections concern the differential diagnosis and background.** The PDF and XML use DDTI3 three times in the fluorescence testing passages on pages 1109 and 1111. The approved symbol for CHOP is [DDIT3](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:2726), consistent with the rest of the report. No evidence here establishes that the wrong gene was tested. Page 1108 repeats one citation and one fusion partner. [Reference 11](https://doi.org/10.1097/PAS.0000000000000591) supports the MAML3 and ZC3H7B pairings. For KMT2D use [reference 9](https://doi.org/10.1097/PAS.0000000000000965), which describes that pairing explicitly. These are contextual reporting issues outside the direct EMC error count.

## What remains open in the mixed series

The [Dermawan et al. abstract](https://pubmed.ncbi.nlm.nih.gov/33147323/) names NR4A3 among genes with multiple partners. Its 45% figure checks out for 64 of 142 cases sequenced across diagnoses. Two of those findings were polymorphic variants. The abstract gives 147 patients tested but leaves the relationship to 142 cases unexplained. Keep the clinical and molecular assessments pending. The number of EMC diagnoses, if any, remains unknown.

The [publisher](https://aplm.kglmeridian.com/view/journals/arpa/145/7/article-p851.xml), [DOI](https://doi.org/10.5858/arpa.2020-0336-oa) and PDF routes returned HTTP 403 here. OpenAlex points back to the publisher. The six accessible PMC-linked citations in [the ledger](checks.csv) address methods, sequencing generally or USP6. Three additional PubMed-linked records had no clear diagnostic answer in their abstracts and their citation passages remain unchecked. Neither these citations nor an open-access label can replace the tables.

## Limits and verification

This targeted AI check followed screening disagreement. The original votes stand. The [ledger](checks.csv) keys downstream comparisons to the source under review. Two citing texts for Vasella and six for Dermawan came from PubMed links to PMC. Neither PubMed correction links nor Crossref relation and update fields yielded a correction in this check. Coverage is incomplete. No source-level measurement, specimen identity verification or independent human review was possible. No EMC survival curve follows from these records.

Run `python -B check.py` for the recorded counts and structure or `python -B check.py ../raw` with archived [receipt-keyed sources](sources.json) for hashes and selected text checks. Human reviewers should compare the original page 1108 with Table 2 of the BCOR review, verify the gene names on pages 1109 and 1111, and obtain Dermawan pages 851 onward and any supplements. Match each NR4A3 entry to its final histology and patient or specimen unit before counting, then reconcile 147 with 142.
