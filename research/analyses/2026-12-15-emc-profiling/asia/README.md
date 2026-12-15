---
id: DOC-EMC-PROFILING-CLASSIFICATION-ASIA
title: The two cases initially called EMC and the three ultimately called EMC were different people
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Trace changes in histology across molecular studies and separate recorded outcomes from treatment options.
scope: Chinese sarcoma cohorts and linked KIT cases, with a Korean methylation cohort and a bounded discovery screen.
audience: [external reviewers, maintainers]
---

# Which diagnosis belongs in the treatment record?

**In one Chinese study, following only the original EMC labels would miss all three final cases and include two other people.** Even a study reporting nearly the same number before and after review can identify different people. Carry the initial diagnosis and the reviewed diagnosis separately when looking for outcomes. Keep the reason for any revision. A negative fusion result alone cannot rule out EMC.

## Reconstructing the 788-person cohort

[Jin et al., Figure 2, PDF p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC12076812.1/PMC12076812.1.pdf#page=4), [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12076812/), [supplementary methods](https://doi.org/10.6084/m9.figshare.29079538.v1) and [workbook, Tables S4–S5](https://doi.org/10.6084/m9.figshare.29079541.v1). The three centers were Zhejiang Cancer Hospital, Zhejiang Provincial People's Hospital and Peking University Cancer Hospital, November 2011 through September 2019. S5 lists two people with extraskeletal myxoid chondrosarcoma (EMC). That count matches the initial column of S4. The article body search misses this example entirely.

| S4 spreadsheet row | Initial label | Reported finding | Final label | People |
|---|---|---|---|---:|
| 16 | Chondrosarcoma | TAF15–NR4A3 | EMC | 1 |
| 23 | EMC | Negative | Sarcoma, unclassified | 2 |
| 62 | Myxoid liposarcoma | EWSR1–NR4A3 | EMC | 1 |
| 105 | Sarcoma, not otherwise specified | EWSR1–NR4A3 | EMC | 1 |

**Checks on competing interpretations.** The initial and final columns of panel B each show two EMC cases. S4 resolves the ambiguity. The initial two move to the unclassified group and both final cases in B enter from other diagnoses. Panel C adds one from the separate group of 150 initially unspecified sarcomas. The 43 cases ending as unclassified and the 150 initially unspecified serve different roles. There are five people whose histories need distinguishing, three with final EMC diagnoses. Treat the final group as the study's integrated diagnosis, without assuming independent confirmation of each molecular result. No clinical course, individual drug exposure or lung endpoint for these three could be recovered.

All 118 rows of [the reconstruction](flows.csv) respect the merged blocks in both diagnosis columns. Sum the **n** column once per row. The initial and final block counts repeat across their component lines. Totals reconcile to 788 in each column and the 37 initial group sizes agree with the distribution in S5. The reported 94/788 reclassifications match the 61 changes with a positive fusion outside the unspecified group plus 33 within it. Comparing labels after normalizing capitalization and spaces also identifies 45 changes with negative results. These include 43 moves to unclassified and two from alveolar to unspecified rhabdomyosarcoma. The two original EMC cases are among the 43. This broader count uses a different definition and is not a correction of 94.

## Where an apparent treatment link stops

- [Hu et al., Figure 6, printed p. 1851](https://pmc.ncbi.nlm.nih.gov/articles/PMC9128172/) and [Tables S2 and S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC9128172.1/CAS-113-1843-s003.docx). Both EMC cases keep their diagnosis after review in this Guangzhou series. Both have TAF15–NR4A3 and no second test recorded in S5. Each has a check mark under Diagnosis and an empty Treatment cell. All nine Treatment marks in the 53 fusion records are in ALK or NTRK rows. The Discussion describes possible second-line therapies. Neither a tick nor a blank establishes receipt. The recruitment settings differ from Jin. Patient overlap is unknown and no totals are pooled.
- [Kim et al., cohort flow and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11124674/). One EMC appears among 34 Korean sarcoma patients. The 39 specimens include five normal samples. The methylation comparisons cannot supply an individual drug response.
- [Wang et al., Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC9052449/) explicitly say their Chinese case with EWSR1–NR4A3 and a KIT exon 13 change did **not** receive sunitinib. The roughly ten months refer to follow-up. Check the two separate exon 11 cases cited there. [Urbini et al., Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6073125/) report a prolonged response to sunitinib and no imatinib. [Jennings et al., Investigations and Outcome](https://pmc.ncbi.nlm.nih.gov/articles/PMC8395296/) report NR4A3 rearrangement, bilateral lung metastases and three years of stable disease on imatinib. That is an overall observation without pretreatment growth or serial lung measurements. Retain this previously known case once. Do not infer that KIT predicts drug sensitivity.
- [Xia et al., case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9827227/) describe chemotherapy and radiotherapy after excision, with no clinical signs of EMC or mass at the two-year assessment. The account cannot isolate the contribution of either treatment or show a metastatic response.

## Coverage and repeatability

This is a targeted retrospective check. The [plan](plan.txt) predates the findings. [Receipts](sources.json) include query URLs and dates, hashes and failed requests. The two PubMed searches returned 99 genomic profiling and 32 disease-related records. A PMC search returned 45 articles. The searches used Chinese, Korean or Taiwanese affiliations. Affiliation alone cannot locate a cohort. After deduplication the [screen](screen.csv) covers 125 PMC accessions, including 107 XML bodies and 17 HTML articles, with one inaccessible full text. The HTML text can include the abstract or references. The 57 disease, abbreviation or gene hits are discovery flags. Neither of the two main studies above can be fully interpreted from these flags. We reused archived copies where available, including Xia after a failed repeat request.

We followed Jin's references to Hu and [Gan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9636498/). The latter's four supplementary text extracts did not yield a named EMC link. Both Jin attachments were identical by SHA-256 between Figshare and PMC. BioStudies returned no record for the Jin DOI and a PMC-linked study for Hu. Crossref update searches showed no linked amendments to Jin, Hu or the three KIT papers. DataCite searches timed out. Jin reports restrictions on some individual data. [He et al.](../../2026-12-14-emc-japan/asian/README.md) and the [Henan treatment series](../../2026-12-13-emc-trials/retrospective/README.md) have separate verified analyses.

Run `python -B check.py` with lxml and openpyxl for offline consistency checks. Add a directory of the original files, named as in the receipts, to verify hashes, repeat the main article screen, read S4's merged ranges, check S5 and verify key source statements. The two figures were inspected visually by AI. Human review is pending. Other broad search hits, papers without PMC copies, image-only labels and additional supplements remain incompletely assessed. **Next step** is to inspect the supplementary tables of [the genomic profiling series cited as reference 10 by Jin](https://doi.org/10.1038/s41467-022-30496-0) for both initial and reviewed labels before joining to treatment outcomes. This targeted check supplies no new lung response or basis to change a clinical manuscript.

Use the [existing identity audit](../../../manuscripts/foundation/source-identity-correspondence.md) to check export identifiers before attributing a treatment.
