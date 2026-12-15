---
id: DOC-EMC-MASTER-EUROPE
title: Can molecular board recommendations be connected to actual EMC treatment?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Distinguish diagnostic reevaluation, suggested treatment and recorded treatment in European sarcoma studies.
scope: Targeted public study and supplement checks centered on the German MASTER cohort.
audience: [external reviewers, maintainers]
---

# Can molecular board recommendations be connected to actual EMC treatment?

**We found two strong leads in the German MASTER program, one filed under “Bone” and one under “Soft Tissue Other.”** Both have evidence of an NR4A3 fusion and a recommendation to consider a tyrosine kinase inhibitor. The records do not establish which treatment either person received or how lung disease changed. A [separate pazopanib supplement and reanalysis](PEP.md) recovers outcomes across diagnoses without resolving their treatment.

## What survives a check across tables

[Horak et al.](https://pubmed.ncbi.nlm.nih.gov/34112699/) describe a molecular review program for people with advanced cancers. In the [published workbook](https://doi.org/10.1158/2159-8290.22540588.v1) ([direct download](https://ndownloader.figshare.com/files/40003939)), Table S5 contains 8,033 rows for 1,310 people. Selecting every row with the morphology code 9231 or biomarker NR4A3 gives four people and 18 rows. All four have site code C49, for connective and soft tissue. The [coding review](../../2026-12-15-emc-bone/codes/README.md) explains why 9231 alone cannot confirm extraskeletal myxoid chondrosarcoma (EMC). The board's subcohort field cannot stand in for the primary site or a metastasis.

| Workbook key | Subcohort | Evidence |
|---|---|---|
| P691 | Soft Tissue Other | Table S3 gives the original diagnosis as myxofibrosarcoma. It explicitly pairs EWSR1–NR4A3 with EMC under **differential diagnosis**. In S5 the fusion rows sit among six biomarker rows for a priority-one tyrosine kinase option. |
| P848 | Bone | S5 gives NR4A3 and EWSR1 fusion entries with the same priority-one tyrosine kinase recommendation. Separate gene rows do not independently identify the fusion partner pair. No S3 reevaluation entry. |
| P653 and P1164 | Bone | Same site and morphology codes. Neither has an NR4A3 fusion row in this recommendation table. This cannot determine whether testing was negative. |

**The patient keys vary in padding.** A literal search for P691 misses P0691 in S3. Exact string matching against S5 joins only 13 of 58 histology reviews (S3) and 7 of 30 exceptional benefit cases (S7). Comparing the numeric suffix after checking the prefix and uniqueness joins all entries, with all 30 S7 subcohorts in agreement. This correction applies within this workbook only. None of the four people above appears in S7. The sparse list cannot establish lack of benefit.

S1 distinguishes 1,138 treatment recommendations, 362 people with treatment implemented, 300 with evaluable progression-free survival ratios, 251 with a best response on the subsequent treatment and 181 with comparable best responses. [Figure S8](https://doi.org/10.1158/2159-8290.22540594.v1) gives 30 Soft Tissue Other and 7 Bone in the 181, and 46 and 17 in the 300. No individual links are shown. The [registry](https://clinicaltrials.gov/study/NCT05852522) had no posted results in the retrieved record.

## Independent and potentially overlapping leads

| Evidence checked | Decision |
|---|---|
| [Ulm molecular board report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13691023/), Figure 1, Tables S4–S5 in attachments 7–8 | Of 125 discussed, 71 had recommendations, 41 started treatment and 29 had paired intervals. Seven were labeled chondrosarcoma. Two paired cases, P88 and P108, are coded bone sarcoma, and both have progressive disease at first assessment. P88's rationale mentions a proposed mTOR combination but the therapy column gives pazopanib with gemcitabine. One further treated chondrosarcoma was excluded from the paired comparison. No EMC assignment. Five patients had MASTER profiling. Other data are restricted. |
| [Munich, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10590320/) | Nine broad chondrosarcomas including two treated with ivosidenib. Five of 92 patients were presented to MASTER. Additional data by request. No individual EMC identification. |
| [ProfiLER, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7509228/) and [pooled MOSCATO and ProfiLER study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8268242/) | The former categorizes chondrosarcoma with bone sarcomas and gives a stable case on sorafenib. The pooled supplement gives eight broad chondrosarcomas. Individual datasets by request. Do not assign the response to EMC or count these studies independently. |
| [MULTISARC protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC8570026/) and [registry](https://clinicaltrials.gov/study/NCT03784014) | Supplementary checklist and study group, no posted registry results. A 2024 meeting record was located by title, with no abstract in the Crossref record. Its contents remain unresolved. |
| [Dutch whole-genome study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8773512/) | The supplementary genomic tables and diagnostic revision materials yielded no explicit case link in the text search. Complete genomic data require Hartwig access. |

## Coverage and reproduction

The [search log and receipts](sources.json) include four PubMed searches returning 219 unique IDs in total, a PMC query with 51 records (45 XML copies retrieved through the tested route), registry lookups, publication metadata and downloads on 15 December 2026. PubMed warned about the quoted NCT/DKTK MASTER phrase in q2. The author and program query q3 provides a separate route. These are discovery counts. The named reports above were evaluated for the stated fields. Other search hits, companion material and unexamined attachment content remain pending. Publisher main texts for the two MASTER papers were inaccessible here. The review cannot exclude additional cases or establish independence of the programs.

[Plan](plan.txt) · [MASTER rows summarized by person](board.csv) · [score analysis](PEP.md). Run `python -B check.py` for offline checks with NumPy and SciPy. With `python -B check.py PATH_TO_CACHE`, openpyxl and Poppler's pdftotext, verify downloaded file hashes and extract the main workbook, Ulm labels and pazopanib tables again. Figure readings and clinical interpretation require human review. The data do not support a new EMC efficacy paper. Next seek a publicly released MASTER outcome table with explicit diagnostic labels and matching study keys. Check the MULTISARC meeting results and full report before promoting a negative conclusion.
