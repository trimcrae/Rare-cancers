---
id: DOC-EMC-LUNG-RADIATION-OUTCOMES
title: What lung radiation studies can tell us about EMC
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check lung-specific treatment outcomes, repeated patient groups and the units underlying local control estimates.
scope: Nine lung radiation leads, the Warsaw report and attachments, related cohorts and two review audits.
audience: [external reviewers, maintainers]
---

# What happened to the treated tumors?

**We found no additional report linking a confirmed EMC diagnosis to a measured lung response after focused radiation.** We did find an important distinction in the evidence used to describe control of lung metastases across sarcomas. One study measured the outcome per person and per tumor. A review used the patient result in a range described as per tumor.

## What to verify first

[Lee et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10105948/) recorded eight local failures in six people. One person had three. At three years, control was **73.6% per tumor** and **78.1% per patient**. The [2026 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) reports a per-metastasis range starting at 78.1%. Its [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx) reproduces Lee's patient values at both two and three years.

The abstract calls 87.8% a weighted median and mentions 15 radiation studies. The supplement gives five three-year values. Their average rounds to 87.8%. Their median is 88.0%, including when weighted by the reported number of people or tumors. Other calculations also round to 87.8%. The published record cannot establish the exact method. See [the reconstruction and alternative explanations](control/README.md).

**Prioritize human verification of Lee's units alongside the [reference numbering issue](../2026-12-15-emc-bone/rad/README.md).** Ask for the contributing studies and calculation at each time point if the discrepancy is confirmed. These results do not show that one treatment is better or that the survival analysis is wrong. The mixed-sarcoma percentages cannot be applied directly to extraskeletal myxoid chondrosarcoma (EMC).

## Evidence specific to EMC

- [Longhi](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/#cancers-16-03593-t002) lists five people with EMC treated for lung metastases. [Novikov](https://pmc.ncbi.nlm.nih.gov/articles/PMC10073839/) lists one. Neither gives a patient-level lung response for those entries. Both were [identified previously](../2026-12-15-emc-lung-retrieval/README.md).
- **[The Warsaw study](realrt/README.md)** includes two people with EMC among 141 treated patients. We checked all 13 supplements. The 133 lung procedures do not identify who had EMC. Two local failures occurred after lung treatments. One is labeled chondrosarcoma without a subtype, the other a different sarcoma. Neither identifies an EMC lung outcome. [The medication records](bridge/README.md) constrain but cannot settle conflicting treatment group labels. Do not add the two Warsaw patients to a lung count.
- **[A case with dated scans](poland/README.md)** shows why the distinction matters. After focused radiation the authors described four treated abdominal nodules as having completely responded. A fifth measured 16 mm before treatment and 6 mm afterward. They also reported a progressing 10 mm abdominal wall nodule. These are abdominal findings in a single report of EMC. They cannot establish overall response or the likely effect on lung disease.
- [The Florida follow-up](lee/README.md) places an EMC patient in the surgery-only group. Its starting population includes an earlier radiation cohort. The same name appearing across reports cannot establish a second treated patient.

## All nine radiation leads

We screened every row with a radiation arm in the [18-paper chondrosarcoma list](../2026-12-15-emc-lung-retrieval/leads.csv). This is coverage of the leads. Several full reports or attachments remain unavailable, and broad chondrosarcoma labels do not establish EMC.

| Papers | Evidence and remaining limits |
|---|---|
| Longhi 2024 | [Full report](../2026-12-15-emc-bone/mixedbone/README.md) and [comparison table](italy/README.md). Each of five external references in Table 5 points one paper too early. |
| Frakulli 2015 | [Primary abstract, two conference records and possible Bologna overlap](salvi/README.md). The abstract gives 17 months of follow-up after radiation. The later review gives 49 without a clear matching time origin. |
| Sambri 2020 and Navarria 2022 | [Primary abstracts and registry comparison](italy/README.md). Bone tumor indexing for Sambri. The possible Navarria registry link remains uncertain. Eligibility and enrollment are separate. |
| Baumann 2016, Baumann 2020 and Asha 2023 | [Primary abstracts and meeting checks](us/README.md). The two Baumann series may overlap. No individual EMC treatment outcome verified. |
| Lee 2023 and Lindsay 2018 | [Full reports and treatment counts](lee/README.md). The Lindsay abstract appears to conflate 12 people and 20 new nodules. Control at previously treated sites can coexist with spread elsewhere. |

A [separate 2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/) gives different upper limits for severe toxicity in the abstract and Results. Figure 3 lists 14 rows versus 13 studies in the text. [The numerical test](toxicity/README.md) is conditional on the model. A revised estimate of risk would require the actual counts, zero-event handling and study identities.

## Decision and next step

Keep the six-month clinical letter unchanged and the standalone retrieval paper shelved. These are study checks, with no new independently verified EMC lung efficacy result. Human review is pending. Do not pool overlapping cohorts.

For the next public-data search, investigate the [pazopanib exposure study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9231369/) and the REGOSARC parent report from the [expanded screen](../2026-12-15-emc-lung-retrieval/flags.csv). Check whether patient tables connect a confirmed diagnosis to an actual drug exposure, pretreatment growth and dated measurements of the same lung lesions. Preserve unlinked enrollment and whole-patient outcomes separately.

## Reproduction and coverage

Run `python -B replay.py` here for all nine sections. Add the cache root to check original files where supported. The medication analysis shares the Warsaw source folder and the toxicity calculation uses the US study table. See section receipts for links, hashes and unavailable sources, plus [additional PubMed metadata](pubmed.json). Large source files stay outside the repository. Replay requires the related analyses in this checkout. Run `node ../2026-12-15-emc-lung-retrieval/check.cjs` to verify the preceding retrieval study.

The [initial question](plan.txt) began at 08:00 UTC on 15 December 2026 at 98dc112b8e. We restored the preceding GitHub checkpoint 0297e0d276 and ran its program on disk. Seven slots covered coordination, Warsaw, Polish follow-up, conference records, other Italian cohorts, US cohorts and the Lee and Lindsay reports. Follow-up checks tested drug timing, possible statistical explanations and independent reproduction of local control. AI reviewers used the inherited model and effort. Usage was unavailable. Research and integration took about 13 minutes before repository checks. This was a targeted investigation with unverified study overlap and missing full texts. No human adjudication or publication verification is implied.
