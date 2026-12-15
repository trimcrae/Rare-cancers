---
id: DOC-EMC-REGOSARC-MARKERS
title: Can the REGOSARC tissue study identify the trial's soft tissue chondrosarcoma?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Resolve whether the named diagnosis and the lung counts can be linked to a regorafenib outcome.
scope: The REGOSARC pathology table, tissue study, quality-adjusted analysis and COREGO pooled report.
audience: [external reviewers, maintainers]
---

# Can the tissue study identify the trial's soft tissue chondrosarcoma?

**Keep this case unresolved.** The [Mir appendix, printed p. 5](https://ars.els-cdn.com/content/image/1-s2.0-S1470204516305071-mmc1.pdf) lists one “Soft tissue chondrosarcoma” in the regorafenib arm and zero in the placebo arm. [Brodowicz et al., Table 1, first footnote](https://pmc.ncbi.nlm.nih.gov/articles/PMC7763753/) explicitly list **both** extraskeletal myxoid chondrosarcoma (EMC) and mesenchymal chondrosarcoma of soft tissue as eligible. The broad label alone cannot choose between them. Even an arm assignment does not establish an individual dose, scan result or best response.

The [earlier reread](../../2026-12-13-emc-validation/reread/assessments.csv) should be interpreted narrowly. EMC occurs once in the tissue paper, in the eligibility list. Appendix A requires documented progression within six months before entry. This gives no dated growth measurements for an EMC lung lesion. Tissue was available for 134 of 182 participants. The paper does not establish whether the person with the broad diagnosis was among the 34 in tissue cohort D. [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7763753.1/cancers-12-03746-s001.pdf) gives marker counts for that group together. Its checksum matches the [earlier attachment screen](../../2026-12-13-emc-validation/attachments/files.csv).

## What the lung numbers establish

The [quality-adjusted survival paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5485075/) reuses REGOSARC. [COREGO, Figure 1 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12152544/) pools 218 REGOSARC and 121 REGOBONE participants. Its 41 chondrosarcomas fall under **bone** sarcoma. The [efficacy appendix, Table A.2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12152544.1/mmc1.docx) retains 40 bone chondrosarcomas and all 67 “other” soft tissue sarcomas. These reports overlap. Never sum them as independent cohorts.

| Population | Reported lung count | Other soft tissue sarcomas | Possible overlap within that table |
|---|---:|---:|---:|
| Tissue study | 94 of 134 | 34 | 0–34 |
| COREGO full | 255 of 339 | 67 | 0–67 |
| COREGO efficacy | 235 of 289 | 67 | 13–67 |

These are bounds on **baseline lung involvement** using only each table's counts by arm. In the efficacy subset, only 54 of 289 fall outside the 235 recorded lung cases. At least 13 of the 67 must therefore be among the lung cases, at least four on regorafenib and nine on placebo by assignment. No particular diagnosis or tumor change follows. The three intervals describe separate calculations and need not be jointly attainable.

The two COREGO tables print 83% and 88.0% for lung. Dividing by everyone in the respective populations gives 75.2% and 81.3%. A smaller set with known site data could explain this. Avoid treating the printed percentages as full-cohort rates or silently changing them. A separate apparent typo in Table 1 is verifiable in PDF and XML. The male row prints 547% while 182/339 agrees with 53.7% in the text. Neither issue establishes an EMC outcome.

## Verification and next step

The [receipts](sources.json) record source URLs, timestamps, hashes and failures. A PubMed search by trial name or registration returned eight records. The narrower full-text PMC search adding myxoid chondrosarcoma or NR4A3 returned 18 title leads, including the tissue study. The GEO DataSets, BioProject and SRA trial-name/registration searches, Zenodo and DataCite trial-name searches and Figshare article-DOI query yielded no matching deposit. Europe PMC calls timed out. These limited searches can miss unlabelled data. AI-assisted extraction and figure text checks await human review.

Run `python check.py` for the [arm-level calculations](margins.csv), or `python check.py /path/to/cache` with Poppler and source files named by successful receipt keys to verify the original bytes and repeat the table checks. In the tissue rows zero bone cases reflects the soft tissue design. Reopen if a public histology breakdown resolves the broad diagnosis. Only then look for linked dosing, pretreatment scans, on-treatment lung changes and the separate overall response assessment.
