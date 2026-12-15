---
id: DOC-EMC-PROFILING-20261215
title: Lung growth before treatment and a documented rapamycin course in EMC
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Recover treatment histories from profiling studies and verify which observations belong to EMC.
scope: Dated clinical histories, treatment cohorts, genomic labels and an independent set of table searches.
audience: [external reviewers, maintainers]
---

# Lung growth before treatment and a documented rapamycin course in EMC

**We found a published example of a person with metastatic extraskeletal myxoid chondrosarcoma (EMC) receiving an mTOR inhibitor.** This corrects the [August assessment](../../manuscripts/dependency/emc-tsc-mtor-route.md). It also gives us a dated history of lung growth before and at the end of treatment. The evidence cannot tell us whether treatment slowed growth.

## Three lung observations worth retaining

| Source | What the report lets us say | Missing evidence |
|---|---|---|
| [Davis, MO-1381](michigan/README.md) | Lung biopsy confirmed spread in 2008. A September 2009 chest scan showed growth. Cyclophosphamide and rapamycin began in November. Lung growth prompted stopping rapamycin in June 2014. [The published dates and 55-month duration agree](mtor/README.md). | No matched nodule measurements, first date of progression on treatment, or evidence that a TSC finding guided treatment. Time on treatment is different from time with disease under control. |
| [Davis, MO-1088](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/oncotarget-08-21770-s002.docx) | A scan during surveillance described roughly 40% growth of several existing lung nodules without new nodules. | No baseline scan date, individual sizes or method for combining nodules. A growth rate cannot be calculated. |
| [Parsai, metastatic patient 3](rapasearch/README.md) | Lung disease was present at diagnosis. After radiation and surgery to the primary tumor, the team waited for progression before systemic treatment. Lung progression eight months after local therapy prompted sunitinib. | The linkage relies on one matching histology in the series. The supplement uses a shorter name. There is no molecular confirmation or post-sunitinib lung outcome. |

The **two Michigan trial participants** with EMC identified in [a blood-marker study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3342254/) are an additional source of enrollment evidence. [The trial comparison](mtor/README.md) cannot establish whether the detailed case is one of those two. Do not add these reports together. [A cancer of unknown primary with a characteristic fusion](differential/README.md) remains an unresolved lead for another mTOR drug. The [checkpoint treatment poster](poster/README.md) remains unavailable.

## Which findings change the research record?

- **Correct the absence claim.** The [original report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/) was already in the repository's literature survey. Its treatment table and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/oncotarget-08-21770-s002.docx) answer a question the abstract missed. The reopening criterion is met for evidence review. Keep the TSC paper on hold because a biomarker-linked benefit remains unestablished. The [independent US audit](us/README.md) also identifies a tumor with conflicting diagnoses that supplied the sole earlier comparison for single-copy loss. The original one-in-75 mutation count remains unchanged.
- **Verify the Michigan discrepancies with a human reader.** For MO-1582 the table gives two months of pazopanib. The history's dates are 14 months apart. The sources also raise questions about biopsy site and the survival duration for MO-1088. [All six histories and alternative explanations](michigan/README.md). Keep the printed values and flag the conflicts.
- **Narrow what we can say about first-line chemotherapy.** [All 121 possible assignments](firstline/README.md) imply at least two partial responders received the initial combination, including at least one person with lung metastases. Every partial responder with lung involvement also had another listed disease site. Figure 1's drug labels disagree and the scans concern other sites. The [2020 series](linecheck/README.md) raises a separate question about who was included in its survival comparison.
- **Keep the six-month letter focused.** This run does not resolve its historical survival estimate or change the [five trial groups](../2026-12-13-emc-validation/README.md) with assignable best overall response. The treatment timelines strengthen the case for looking inside attachments. Defer a standalone retrieval paper until a defined comparison has independent human adjudication. No clinical recommendation follows.

## Other checks that affect interpretation

| Evidence | Finding |
|---|---|
| [Held-out PMC search](validation/README.md) | Of 551 additional articles, 512 had readable versions. Nine passed the numbered-row rule. One lists EMC only as an initial diagnosis before revision. The broader set and inaccessible records remain incomplete. |
| [Asian profiling cohorts](asia/README.md) | In one 788-sample study, both original EMC labels changed and three different tumors were ultimately classified as EMC. Treatment options require separate verification. |
| [Portugal](frontal/README.md) and [related panels, including Japan](panels/README.md) | No second confirmed Portuguese case. The Japanese graph supports 31.8% at a year across the evaluated group, while the caption says 14.3%. The clock begins at genetic testing. |
| [German molecular review](boards/README.md) and [pazopanib score](boards/PEP.md) | Recommendations do not prove receipt. The published score association reproduces across mixed diagnoses but is uncertain in a comparison within the same diagnoses. No EMC-specific prediction follows. |
| [KIT reports](kit/README.md) | Overall stability was reported for three years in an imatinib-treated patient with lung disease. There are no corresponding lung measurements. |

## Handoff and verification

**Next question.** Is there a follow-up of the primary-tumor radiation cohort reporting what happened to the lung lesions after sunitinib? Start with the Parsai author group, later series and supplements. Also check longer follow-up from the Michigan trial for published histology-specific outcomes. Require case or study linkage from the source. Verify scan dates and measurements before claiming that growth changed. Do not infer identity from similar dates or age.

Run `python -B replay.py` for offline checks and add the cache root to check the original files in each section's raw directory. Python 3.12 with NumPy, SciPy and lxml was used. Source checks also use PDF and office file readers, including pdftotext, Pillow, openpyxl and xlrd. [Additional PubMed metadata](pubmed.json) and section receipts record retrieval and access limits. Large source files stay outside the repository. A replay checks extracted data, specified fields and calculations. Human review of figures, histology and clinical context remains pending.

The [plan](plan.txt) was recorded on 15 December 2026 at 14:03 UTC on 87d82c1153, following the [previous handoff](../2026-12-15-emc-drug/README.md) and the new first-line note. Seven slots covered coordination, Portugal, German cohorts, US records, East Asian studies and two first-line investigations. Subsequent checks followed contrary findings on mTOR treatment, patient labels, timing and model assumptions. Two AI calculations independently reproduced the pooled and within-diagnosis score comparisons. AI reviewers inherited model and effort. Usage unavailable. Research and integration took approximately 18 minutes before repository checks. This is a targeted evidence checkpoint with gaps detailed in the sections.
