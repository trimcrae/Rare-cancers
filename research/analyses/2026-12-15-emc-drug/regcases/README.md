---
id: DOC-EMC-REGORAFENIB-OTHER
title: Which patient received regorafenib in a mixed sarcoma cohort?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Recover reported systemic treatment sequences and test whether lung response can be assigned to EMC.
scope: Targeted clinical literature and registry screen outside REGOSARC.
audience: [external reviewers, maintainers]
---

# Following treatment across tables

A paper that mentions both regorafenib and EMC contains **a confirmed pazopanib treatment history for one person with EMC**. Regorafenib appears in a different person's record. This adds an outcome to the treatment history inventory. Keep it outside any analysis of lung response or comparison of drugs.

## One treatment history hidden in a genomic study

The earlier trial inventory flagged [Lopes-Brás and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC9693140/) as a genomic cohort. Their retrospective Portuguese study accepted any disease stage and used a January 2020 to June 2021 window for genomic test results. Those dates do not date the treatment courses.

- [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9693140/#ijms-23-14227-t002) identifies sample 29 as EMC with an EWSR1-NR4A3 fusion. Table 5 lists pazopanib and sunitinib as options. Section 2.2.5 confirms pazopanib use in routine care independent of the sequencing result.
- [Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9693140/#ijms-23-14227-t006) lists pazopanib for seven cycles, doxorubicin for three, gemcitabine for three and trabectedin for four. Each entry ends with disease progression. Regorafenib is in sample 25, a gastrointestinal stromal tumor. Sunitinib use is unconfirmed for the EMC sample.
- The footnote defines the 18 months as overall survival from starting targeted treatment. Seven cycles cannot establish seven months of benefit. Progression at the end of a course leaves open whether tumors shrank or stabilized first. Stage, lung involvement, prior growth, best response, progression site and time to progression are unavailable for this row. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC9693140.1/ijms-23-14227-s001.zip) covers assay genes and accuracy.
- A Portugal and author search found the later [FRONTAL registry analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC12939597/) with 28 sarcomas, overlapping calendar years and a shared author. Its body does not specify EMC or a corresponding drug sequence. Independence is unresolved. Count no second case.

## Other reasons a drug and diagnosis appear together

| Source | What can be assigned |
| --- | --- |
| [MOON](https://pmc.ncbi.nlm.nih.gov/articles/PMC11813443/) | Two EMC cases in the histology table. The sole regorafenib mention in the article text describes the drug generally. |
| [Single-center phase II trial, Table 1 image](https://pmc-oa-opendata.s3.amazonaws.com/PMC7328961.1/medi-99-e20719-g001.jpg) | Seventeen had lung involvement. All 21 have other diagnoses, comprising 13 leiomyosarcomas, five synovial sarcomas, one angiosarcoma and two alveolar soft part sarcomas. |
| [Regorafenib with avelumab](https://pmc.ncbi.nlm.nih.gov/articles/PMC12205094/) | [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12205094.1/41392_2025_2278_MOESM1_ESM.docx) groups nine of 49 as other histologies. The 43 efficacy assessments list diagnoses by response group without naming EMC. Six remain outside that assessment. |
| [Ewing trial](https://clinicaltrials.gov/study/NCT06820957) and [SARC024](https://clinicaltrials.gov/study/NCT02048371) | The former explicitly excludes EMC. The latter names mesenchymal chondrosarcoma, a distinct diagnosis. Neither establishes EMC treatment. |

## Scope and reproducibility

On 15 December 2026 a targeted search failed to confirm an additional regorafenib exposure in EMC beyond the separate REGOSARC investigation. [Exact queries and retrieval receipts](sources.json) and [returned identifiers](search.json) preserve the search. The disease variants and regorafenib synonyms returned 105 PMC records, zero PubMed records and zero ClinicalTrials.gov records. The broader registry search returned 27, including the exclusion above. A drug-title search added coverage of trials and mixed cohorts, including 68 PubMed records. The narrow registry query alone would have missed an explicit exclusion.

Across three PMC searches and five prior leads, the [screen](screen.csv) includes 238 distinct records. It searched XML abstracts, bodies and separate floats, or article HTML, including two earlier archived HTML responses. Of 236 accessible texts, 84 had both broad term types. These include ambiguous abbreviations, reviews and unrelated uses of the gene. Counts guide targeted checks of plausible clinical reports. They cannot establish receipt of a drug. Two texts remained inaccessible and Europe PMC timed out. Images and supplements were checked selectively. AI review only.

Run `python check.py` here for offline consistency checks of the [extraction](extract.json) and search files. With original response files and lxml, `python check.py PATH_TO_CACHE` verifies hashes, regenerates the screen and checks key source rows. The image numbers require visual review. Next, check any expanded histology breakdown from the regorafenib and avelumab trial for the six outside the efficacy assessment before counting further exposures.
