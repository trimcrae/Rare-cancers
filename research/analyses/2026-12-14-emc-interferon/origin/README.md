---
id: DOC-EMC-LUNG-FIRST
title: What a lung-first presentation changes in the evidence search
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether first detection in the chest identifies the primary and whether two pazopanib reports could overlap.
scope: The historical interferon citation chain, clinical comparisons and an exploratory search for missing reports.
audience: [external reviewers, maintainers]
---

# When the first scan shows disease in the lungs

**A lung finding can precede discovery of the original tumor by years.** This matters both for classifying the [interferon case](../chest/README.md) and for finding reports of treatment in other patients. A clinical report may describe several lung tumors before its authors know what disease caused them.

## What can overturn an initial impression

- [D’Ambrosio et al., 1986, abstract](https://pubmed.ncbi.nlm.nih.gov/3731040/) report two patients whose lung metastases were recognized **ten and two years** before their respective lower-limb primaries were discovered. These intervals measure recognition. Neither indicates how long the primary had existed. The 1995 [Rubinger reference list](https://api.crossref.org/works/10.1378/chest.108.1.281) cites them at position three. Their histories do not identify the origin in Rubinger's patient.
- [Masrouha et al., case 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7492874/) describe lung nodules detected during preparation for an unrelated procedure. Evaluation revealed an unnoticed thigh mass. The patient had no local or systemic treatment, with slow progression in the lungs and no reported pulmonary symptoms over 70 months of follow-up. The other two patients presented with a gluteal or ankle mass. All three had lung disease and no systemic treatment. This series illustrates why stability alone cannot establish drug benefit.
- [Starostin et al., pp. 1–3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10726336.1/PMC10726336.1.pdf) considered a lung primary before finding matching histology in an apparently cystic hip lesion. The authors favored the hip as primary. At four months the dominant lung mass had grown slightly while smaller nodules remained unchanged. The initial 3 cm in the text and 33 mm in Figure 1 are descriptions of the initial finding. They are not serial measurements. Wedge resection intervened. After groin surgery CT showed stable lung disease at 5, 12 and 18 months, then mild growth at month 29. The new **2 cm** finding was in the groin. The interval from last stable scan to observed growth spans 11 months. No date of onset follows. [The correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801126/) adds disclosures rather than a revised clinical history. The report describes EWSR1 rearrangement and illustrates a fusion in Figure 3D. The method for a patient-specific fusion result is unclear.
- Other authors have favored primary pulmonary EMC, including [a woman followed for 32 months](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487864/) and [a man followed for six months after surgery](https://pmc.ncbi.nlm.nih.gov/articles/PMC5011171/). Retain the authors' classifications. EWSR1 rearrangement alone cannot distinguish EMC from all [other pulmonary myxoid tumors](https://pmc.ncbi.nlm.nih.gov/articles/PMC10904531/). [Ogata et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9527174/) report molecularly supported disease of the pleura following a knee tumor. The lining of the chest and the lung tissue are separate sites for extraction.

## Two reports of pazopanib use could describe the same episode

The [earlier review](../../2026-12-14-emc-lung-growth/series/README.md) included Murshed. The search for lung presentations added **Elarabi**.

| Finding | [Elarabi et al., 2021, pp. 1–3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8339337.1/PMC8339337.1.pdf) | [Murshed et al., 2022, pp. 1–3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9263521.1/PMC9263521.1.pdf) |
|---|---|---|
| Presentation | Age 80, acute pancreatitis, incidental bilateral nodules. Prior chest film two years earlier and a single CT range of 5–30 mm. | Age 82, acute pancreatitis, incidental bilateral lung findings. |
| Diagnosis | Lung biopsy with EWSR1 rearrangement. Pelvic uptake led to a biopsy at the penile base consistent with extraskeletal chondrosarcoma. | Lung and penile biopsies with similar morphology. EWSR1 rearranged, no specific fusion detected by sequencing. The 8 cm dimension is the primary. |
| After starting pazopanib | Case text reports remission for the following year. Discussion specifies stable lung nodules and partial metabolic response at the penile base. | Stable lung lesions, minimal partial metabolic response at the primary. Toxicities, a two-month interruption and restart. The three-month figure is the visit schedule. |

Both come from Hamad Medical Corporation in Doha. The unusual presentation, anatomical sites, biopsy findings, drug and detailed PET outcomes support **probable overlap**. Different ages at presentation, different author groups, differences in how the pelvic mass was found, no cross-citation and no matching dated scans leave two separate cases possible. The figures show different views. No personal linkage was attempted. A [younger patient's unrelated report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7784739/) cited by Elarabi concerned a palpable mass and a different clinical course.

Keep the reports separate in extraction. Do not add two independent successes, transfer the treatment interruption between reports or assign the year of remission to lung control. Metabolic change describes tracer uptake. Neither paper supplies a paired lung size, a formal overall response, a dated PET interval, a pretreatment growth rate or a confirmed NR4A3 fusion. A second AI reading of the two PDFs agreed on the site distinction and unresolved overlap.

## What the search terms change

Neither case report belongs in the [fixed trial comparison](../../2026-12-13-emc-validation/README.md). This is a post hoc test. We reused the first two disease queries from the [earlier comparison](../../2026-12-13-emc-clinical-search/search/README.md) and applied the same new PMC filters to all four alternatives. The filters require a drug term (pazopanib, Votrient or GW786034) and a lung term (lung, lungs or pulmonary).

| Disease search | Records | Elarabi | Murshed |
|---|---:|---|---|
| Standard quoted disease name | 171 | No | Yes |
| Expanded terms including NR4A3 | 213 | No | Yes |
| Require myxoid and chondrosarcoma anywhere | 359 | Yes | Yes |
| Extraskeletal or extraosseous chondrosarcoma as short phrases | 21 | Yes | No |

The [385 distinct IDs](terms.csv) include **172 beyond the expanded search**. We checked all [21 short-phrase matches](../phrase/README.md), including 11 additions, and [161 further records](../separate/README.md) from the separate words. Aiba's supplement holds a possible second missed history with unresolved histology. The comparison evaluates search membership and screens additional records. It does not adjudicate all 213 existing matches. Indexing, plural forms and incidental mentions matter. Drug and disease words in a single paper need not refer to the same person.

## Coverage and reproduction

[Plan](plan.txt) · [119 bibliographic records](screen.csv) · [Queries, dates, failures and source hashes](sources.json). Four PubMed searches on 14 December 2026 identified 85 unique records. Three searches on institution, anatomical site or authors identified 25. Europe PMC returned ten citations to D’Ambrosio and OpenCitations returned 19 links including 17 with PMIDs, covering those ten. Two other links concerned broad pathology chapters. Two PubMed phrase warnings and a retried rate-limited request are preserved. The clinical screen used title and abstract information followed by targeted comparison, with 27 article texts retrieved from the initial searches. The ledger records retrieval only. It does not claim full assessment of every report. Neither citation index identified a follow-up for either Doha report in the checked responses.

The [July 1995 Chest issue](https://archive.org/details/sim_chest_1995-07_108_1) exists on microfilm. The scanned pages and text are access-restricted. Wiley and archive checks for D’Ambrosio did not yield full text. Primary images, any clinical reclassification and longer follow-up remain missing for the historical reports. Terminology and incomplete abstract indexing may conceal further cases. Seek dated imaging or an explicit published link before combining the Doha histories.

Run `python -B check.py` for the ledger and search arithmetic. Add a saved response directory with files named by source key for lxml and PyMuPDF verification against source bytes. Image hashes identify files, without establishing the accuracy of readings. Human review is pending.
