---
id: DOC-EMC-COMPLETION-SCANS-20261217
title: How often did the scans actually show calcium?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check the diagnostic descriptions against the imaging table and subsequent use.
scope: Full audit of the 2018 imaging study and selected linked statements.
audience: [external reviewers, maintainers]
---

# The 13-case study cannot establish that most tumors show calcium

[Zhang et al., 2018, Table 1 on page 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC6011095.1/PMC6011095.1.pdf#page=3) lists CT findings for seven of the thirteen patients with extraskeletal myxoid chondrosarcoma (EMC). Only rows 4 and 12 explicitly mention calcium. Both describe moderate enhancement. **Neither row documents the full combination of low density, calcium and little or no enhancement.** Absence of a label cannot rule out a finding.

The [Background of a 2021 imatinib report, reference 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8395296/#R2), attributes the combination to a majority. This wording mirrors the generalization in the [2018 abstract](https://pubmed.ncbi.nlm.nih.gov/29977924/) and Conclusion. Even the highest count of three divided by the smallest stated CT group of six yields 50%. That is an upper bound on fractions constructed from these published counts. It gives no population estimate. Some readers might apply “majority” only to low density. The table labels three masses low, two isodense and two uneven, with no consistent reference tissue given. The distinct 2021 treatment account is outside this check.

| Comparison | Best-supported use | Remaining question |
| --- | --- | --- |
| 2018 abstract, sections 2.2 and 3.2, Figure 4, Discussion | Six, seven and nine appear as CT counts. Seven matches the table and the overlap with MRI. The text describes two centrally streaked tumors and elsewhere three with varying forms of calcium. | Could the third be a histologic finding or a different appearance? The two CT panels illustrate one mass. |
| [Ji et al., Discussion, reference 12](https://pmc.ncbi.nlm.nih.gov/articles/PMC10756670/#B12) | Three of thirteen repeats the narrative count with the whole series as denominator. See prior bleed-47. | No independent resolution of scan availability. Treat scans-08 and scans-24 as linked to bleed-37 and bleed-47 when synthesizing. |
| 2018 Discussion p. 7 on other diagnoses | [A mediastinal myxoid liposarcoma](https://pubmed.ncbi.nlm.nih.gov/10195015/) had calcified septa. [An intramuscular myxoma, Case Report and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4728099/) had partial calcification. An absolute exclusion based on calcium is unsafe. | The first source is an abstract and the second describes prior surgery. A [treated myxoid/round-cell liposarcoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC3999575/) is a weaker comparison. None estimates frequency in untreated limb lesions. |
| 2018 Results, sections 3.2–3.5 | Four patients have both modalities. Only two have entries for both contrast studies. Seven of ten have explicit lobulated high T2 signal. Four of nine with reported follow-up recurred locally. | No crosswalk ties the two conspicuous recurrent CT examples to particular rows, the one lung death or assessment times. The series cannot establish diagnostic accuracy, time-specific risks or response. |

## Check the study links before pooling

[Reference 22, Cases 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3961448/) matches successive Table 1 rows 8–9 in age, sex, side and anatomical site, history duration, first two dimensions and reported imaging modalities, in order. Its Figure 2 caption also gives about 23 HU within the later 23–28 range. The 2018 authors explicitly cite the earlier CT description in the Discussion but provide no crosswalk to those rows.

The reports have different author lists and affiliations in Yantai versus Guangzhou and Ningbo. Section 2.1 of the later study says it collected cases at two hospitals and describes surgery at the authors' hospital. The earlier text describes low T1 signal where both later rows say isointense with dark septa. Case-level recruitment dates and referral paths are missing. Retain the thirteen rows and link the earlier report as **possible overlap**. The shared features cannot identify patients, prove reuse or justify subtracting two from either denominator.

The published images also warrant care. The [earlier Figure 2](https://www.spandidos-publications.com/article_images/ol/7/4/OL-07-04-1289-g01.jpg) and [page 1290 with caption](https://pmc-oa-opendata.s3.amazonaws.com/PMC3961448.1/PMC3961448.1.pdf#page=2) label A as CT, B as T1 and C as T2. C visually has a bright cortical outline and B a bright mass, raising a question about panel order. This is an AI observation pending specialist review. Treat the 23 HU value as reported text. The later Figure 3c uses similar spoke language but shows a different view and its caption describes a different case. No visual identity established.

As controls, the older right knee examples [here](https://pubmed.ncbi.nlm.nih.gov/10450885/) and [here](https://pubmed.ncbi.nlm.nih.gov/19968226/) differ in sex and duration from row 9. The [nasopharynx case](https://pubmed.ncbi.nlm.nih.gov/29657686/) differs from row 6 in age, sex and history. The [later thigh case](https://pubmed.ncbi.nlm.nih.gov/42781245/) shares age and sex with row 12 but differs in distribution and history. City and site searches in the source register supported targeted checks only.

## Preserve useful evidence

[Reference 4](https://pubmed.ncbi.nlm.nih.gov/24703573/) supports reported activity of sunitinib in ten patients with progressive metastatic EMC. Six partial responses, two stable and two progressive sum to ten. The abstract supplies no comparative survival-to-discharge endpoint or lung-specific response. The imaging paper's prognosis statements remain subject to [the previous audit](../../2026-12-16-emc-safety/bleed/README.md). A [liver report, Discussion reference 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7642565/#B5) repeats the background recurrence and metastasis percentages under the broader heading of extraskeletal chondrosarcomas. Preserve the myxoid scope.

The [28 reference comparisons](references.csv) cover title, author, disease, treatment, size, prognosis and imaging evidence. The [24 forward leads](passages.csv) combine 22 OpenAlex hits with an additional PubMed report and a title-only identity from Semantic Scholar. An alternate sellar listing appears to duplicate a title. OpenCitations, PubMed and Semantic Scholar overlap. Access gaps and a probable spurious solar-cell link remain visible. A citation alone has no verdict. The [2018 Crossref updates query](https://api.crossref.org/works?filter=updates:10.1155/2018/9684268), the equivalent 2021 query and linked PubMed records yielded no affirmative public correction. PubMed ignored the exact-title clause of the separate identifier search, so that result covers the article number only.

## Reproduce and review

[Coverage](coverage.csv) traces all sections, Table 1, twenty panels across seven figures and [available assets](https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC6011095.1/). It reuses 22 earlier checks on the index report, bleed-28 through bleed-50 except the downstream bleed-47. [New checks](checks.csv) add 23 on the index report and one downstream. Group related findings before synthesis. Whole-report coverage applies only to the 2018 article. Some external claims remain unresolved. Human review pending.

Run `python -B check.py` here. For source verification add the directory containing raw files named by keys in [the receipt register](sources.json). Source replay checks hashes, extracts the table anew and verifies selected passages. Images require separate review. [Features](features.csv) records maxima in mm. A dash indicates a slash in the table. CT uses low, isodense or uneven (L/I/U), contrast minimal or moderate (m/M). T1 uses low, iso, high or mixed (L/I/H/X). T2 uses lobulated bright, high or iso (B/H/I). MR contrast uses septal, heterogeneous or rim (S/H/R). Mineral and dark septa flags count explicit labels only. The symptom sensitivity calculation provisionally substitutes carpal for brachial canal and groups rows 5, 6, 7 and 13, with 118 mm across four versus 628 mm across nine. This cannot establish a nerve-compression subgroup.

Next, ask independent reviewers to reconstruct the denominators and enhancement categories before reading scans-24 and to compare both publications' case descriptions and Figure 2 panel labels before pooling. The most useful additional evidence would be a public case-to-source crosswalk and explicit radiologic versus microscopic calcium counts.
