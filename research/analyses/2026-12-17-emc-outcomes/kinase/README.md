---
id: DOC-EMC-OUTCOMES-KINASE-20261217
title: What do the kinase inhibitor papers support?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Trace patient groups, actual response and the units of treatment evidence.
scope: Two full public report audits plus selected comparisons in ten other reports.
audience: [external reviewers, maintainers]
---

# What do the kinase inhibitor papers support?

## A gene name in the UK guidelines

[Printed Table 2, targeted therapies](https://www.nature.com/articles/s41416-024-02674-y/tables/5) says **EWSR1-NR3A3**. The [publisher version](https://link.springer.com/article/10.1038/s41416-024-02674-y/tables/5), [PMC text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724041/#Tab2) and PDF agree. The web path ends in 5 because several unnumbered recommendation boxes intervene. Online object 2 leads to referral guidance.

Read **EWSR1-NR4A3** for the common fusion. The [review cited as 222, Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) also shows TAF15-NR4A3. [Trial 221](https://pubmed.ncbi.nlm.nih.gov/31331701/) required NR4A3 translocation. The [sunitinib cohort](https://pubmed.ncbi.nlm.nih.gov/24703573/) names both partners. An exact search using the printed form can miss the relevant literature. This check is limited to a guideline entry. It does not establish diagnostic harm, require a particular partner or change the drug evidence. No public correction located through the checked relations.

## Two different sorafenib trials

[SWOG S0505](https://pmc.ncbi.nlm.nih.gov/articles/PMC3576704/) includes a single EMC treatment observation in its **discussion of another study**. [Maki, Appendix Table A3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/) lists one EMC with stable disease at the six-month threshold, alongside a separate conventional chondrosarcoma. Count that observation once. SWOG's own 37 treated patients belonged to three other groups. The 21 participants with lung or pleural metastases give no EMC lung response estimate.

| Best response in S0505 | Results text | Table 2 and [registry results](https://clinicaltrials.gov/study/NCT00217620?tab=results) |
|---|---:|---:|
| Confirmed complete or partial | 0 | 0 |
| Unconfirmed partial | 1 | 2 |
| Stable | 14 | 15 |
| Progressive | 16 | 16 |
| Assessment inadequate | 4 | 4 |
| Accounted for | 35 | 37 |

The text's stable subtotals themselves sum to 15. The additional unconfirmed response in the table is vascular. Five stable plus one unconfirmed response can explain six of eight with disease control in the abstract. Only about three of eight were progression-free at 24 weeks. The two sources represent the same patients. The negative confirmed response conclusion survives. Discrepancies in the reported dose-change percentage, the historical survival estimates, the toxicity comparison and citations are separate. See [checks 04–25](checks.csv).

## Sunitinib with nivolumab

[Martin-Broto, Figures 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) and [the supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf) support one partial response among four enrolled EMC patients. Four time bars are present, three ending without observed progression. The waterfall does not establish the disease-specific denominator for radiological evaluation. Eligibility required previous progression. A patient's pretreatment lung growth rate cannot be reconstructed from that rule.

| Population | What can be used |
|---|---|
| 16 phase Ib | Three bone sarcomas. Fourteen response evaluations, 12 in soft tissue. |
| 52 phase II | Enrollment and safety. 33 fatigue and 23 neutropenia of any grade. Six grade 3 neutropenia. |
| 49 phase II | Per protocol after removing three who never received nivolumab. Central six-month progression-free estimate 48%. |
| 46 phase II | Six RECIST responses (13%). Forty patients assessed by Choi criteria. |
| 58 across phases | Twelve responses among evaluable soft tissue cases (21%). |
| 28 tissue samples | Gene expression comparisons across both phases. Two EMC labels in Figure S1, one per cluster. No mapping to the responding patient. |

Use [the earlier bar reconstruction](../../2026-12-14-emc-lung-growth/precision/README.md) and [previous checks](../../2026-12-16-emc-tables/response/checks.csv). With 20 events then a censor, one event then a censor and four more events before six months, the Kaplan–Meier product is (29/49) × (27/28) × (22/26) = 48.29%. The Greenwood standard error is 7.23 percentage points. Conventional 95% intervals are around 34–62% or 34–61% depending on transformation. The reported 41–55% spans roughly one standard error each way. Even one standard error around the reconstructed estimate rounds to 41–56%. The original computation remains unknown. Keep the reported limits flagged pending event times and method.

At least five later articles explicitly link to that estimate and reproduce both endpoints of the interval. [39245737](https://pmc.ncbi.nlm.nih.gov/articles/PMC11382402/) and [41020828](https://pmc.ncbi.nlm.nih.gov/articles/PMC12468834/) preserve the severe toxicity qualifier. [36686827](https://pmc.ncbi.nlm.nih.gov/articles/PMC9853527/) drops it, making 11.5% neutropenia look like an all-grade rate when that rate was 44.2%. This review and [35800372](https://pmc.ncbi.nlm.nih.gov/articles/PMC9255245/) bring two-phase response and single-phase survival together. [40927310](https://pmc.ncbi.nlm.nih.gov/articles/PMC12416487/) links expression to increased response where Table 3 reports survival associations. Follow these as separate changes to meaning. The interval itself has one origin. [37745839](https://pmc.ncbi.nlm.nih.gov/articles/PMC10515522/) preserves the one EMC partial response.

### Gene expression and data access

The initial differential expression analysis reports no hits after adjustment for multiple tests. The later analysis selected 102 immune genes using survival in these data. Of the 84 published contrasts in supplemental Table 2, 59 clear the reported Bonferroni threshold. The 70 negative and 14 positive differences fit the narrative for a group 1 minus group 2 comparison. All 84 statistic and probability pairs fit a two-sided t calculation with 26 degrees of freedom within print precision. The code checks the adjusted columns using 102 tests and a conservative 1.1% relative tolerance for rounded values, with the displayed ordered subset for the step-up calculation. This is an arithmetic check only. It neither reproduces the original expression modeling nor validates selection on the same outcomes. Plasma IL-16 has a separate interval issue in ten phase Ib participants.

The paper points to GEO without an accession in the examined text. PubMed links to GEO, SRA and BioProject, direct GEO searches and broader text leads did not establish the raw matrix. Missing links can reflect indexing or access. Revisit on a sample accession, author data record or a later correlative paper.

## How to check

[Coverage](coverage.csv) refers to the examined public versions, including the S0505 author manuscript. [References](references.csv) records 61 printed bibliography entries, of which 59 link by PubMed ID. [Forward links](forward.csv) records 115 and 64 PubMed cited-in edges, 176 distinct citing records in total. Of these, 155 had usable XML. On 137 of 179 edges a paragraph cross-reference matched a reference containing the PMID or DOI. Empty paragraph fields can reflect tables, figure captions or unsupported markup. No inference of agreement. The interval search requires a linked paragraph, 48, the 41 to 55 range and clinical terms. It can miss paraphrases. Paragraph positions count all XML body p elements in document order, starting at one. An article without a matched passage may still cite or reuse a claim.

Run `python -B check.py` or add the section's external source directory for a [hash](sources.json), full XML crosswalk, registry, PDF text and published arithmetic replay with SciPy, lxml and Poppler. See [NCT03277924](https://clinicaltrials.gov/study/NCT03277924) for the broader study record. No posted results in the captured record. Preserve later disease-specific studies separately. Linked notice checks are bounded by metadata. All findings require human verification. Next obtain the original interval definition, gene sample map and phase II growth-index denominators, and complete the guideline and review audits.
