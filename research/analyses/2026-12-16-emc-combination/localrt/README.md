---
id: DOC-EMC-COMBINATION-LOCALRT-20261216
title: How much local control can the repeated radiation case establish?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate individual target response, spread elsewhere and time away from chemotherapy and check a microscopy figure and historical radiation claims.
scope: One clinical case, its figures, table, CARE checklist, cited evidence, comparators and public updates.
audience: [external reviewers, maintainers]
---

# New disease appeared on both scans showing local responses

[Timon and colleagues](https://doi.org/10.1159/000548238) describe one person with extraskeletal myxoid chondrosarcoma (EMC). The case documents encouraging local results after stereotactic ablative radiotherapy (SABR). **Seven of eight described targets have dated follow-up in the narrative.** The authors report six complete local responses and one substantial decrease in size. New disease appeared elsewhere on both scans. There is no reported lung target. This case cannot tell us whether radiation delayed the need for chemotherapy.

[Original screen, rank 19](../../2026-12-16-emc-systematic/screening/decisions.csv) had two primary votes. The [full paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12659415/) also includes secondary clinical claims. Keep one report and one case, study key localrt, with related checks grouped by root. Diagnosis changed from undifferentiated epitheliomorphic sarcoma to myxoid chondrosarcoma in recurrent tissue. No molecular confirmation is reported. No separate case emerged from the bounded author and disease search. Neither the ankle primary in the brachytherapy comparison nor the earlier treatment history of the Filannino case matches this thigh case. Patient overlap elsewhere remains unknown.

## Local control, one episode at a time

The [Case Presentation, pp 1489–91](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659415.1/PMC12659415.1.pdf#page=2) puts the 25 mm falciform ligament lesion and suspicious groin node **before** six cycles of epirubicin and ifosfamide. The authors describe a clinical partial response across three sites. May 2021 surgery found abdominal and limb disease, with a negative node. The original nodal diagnosis, magnitude of shrinkage and pathological treatment response remain uncertain. The abstract can refer to later progression, but it compresses this earlier abdominal history. The title's local treatment alone wording fits the later episodes.

|SABR occasion|Targets and courses|Reported local outcome|Other disease|
|---|---|---|---|
|September 2023|Two targets in one course|Smaller at one month, both complete by May 2024|New 12 mm abdominal wall nodule on that scan, excised in June|
|December 2024|Three wall and two cavity nodules in two courses|Four complete in March 2025. Largest wall lesion fell from 16 to 6 mm|Another 10 mm abdominal wall lesion identified on that scan|
|After March 2025 detection|One target in one course|No individual follow-up date or size|Later scans unavailable|

[Figure 3a–c, p 1492](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659415.1/cro-2025-0018-0001-548238_F03.jpg) shows the five December targets. The 62.5% decrease concerns a single diameter in the text. No volumetric or formal overall response can be calculated. [Table 1, p 1493](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659415.1/PMC12659415.1.pdf#page=6) reconciles four courses with three SABR occasions. Described targets could overlap earlier treatment beds. No lesion registry, cumulative dose map or dated last assessment establishes how long each remained controlled. The authors' general statement that all responded and none relapsed could include observations beyond those described. Avoid a complete-case percentage or imputing failure of the last target.

The last chemotherapy preceded May 2021 surgery. The period from that operation to the first SABR spans about 28 months. The first SABR to the last dated CT spans about 18 months, or about 25 months to online publication. **More than four years off chemotherapy is plausible over the full history.** Surgery and the earlier observation interval contribute. The team also considered further systemic treatment unsuitable. The counterfactual restart date is unknown.

Mild transient discomfort was reported. All 23 numerical organ entries in Table 1 are below the selected printed limits. Nine entries are unreported. The third course small bowel maximum is 34.7 Gy against 35 Gy. [CORSAIR Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9600677/#curroncol-29-00552-t001) specifies 0.5 cm³ for that mandatory limit and a separate optimal limit of 30 Gy. Timon omits the bowel volume for the maximum. A point maximum and a dose to 0.5 cm³ may differ. No violation of the optimal volume criterion or guarantee of cumulative safety follows.

## Two labels appear over nearly the same microscopic view

In [Figure 1, p 1490](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659415.1/cro-2025-0018-0001-548238_F01.jpg), the upper panels read **EE 4x** and **EE 20x**. The same tissue landmarks extend almost from edge to edge. Compare the red profile near the right border and the branching features at the left. The two views should be treated as one displayed field pending review. A fivefold difference in displayed enlargement at fixed framing would show a much narrower field. Acquisition at different settings with later resampling or stitching could preserve the field. No scale bar, source slide or processing history resolves the labels.

|Rendered source|Matched features fitting one affine transformation|Horizontal and vertical scale|Grayscale correlation after alignment|Right portion after fitting on the left|
|---|---:|---:|---:|---:|
|PMC Figure 1 JPEG|382 of 382 retained|0.979 and 0.950|0.948|0.942|
|[Published PDF p 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659415.1/PMC12659415.1.pdf#page=3) embedded JPEG|448 of 448 retained|0.979 and 0.950|0.967|0.967|
|[Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659415.1/cro-2025-0018-0001-548238_F02.jpg) upper pair, EE 1x and 10x|Zero retained|No fit|No fit|No fit|

This exploratory comparison followed visual inspection. [The script](register.py) excludes edges and labels, extracts SIFT features, keeps matches with a nearest to second-nearest distance ratio below 0.65 and fits an affine map with a 1.5 pixel inlier threshold. As a sensitivity check it fits only on the left 45% of the first panel and assesses the second panel past 60% of its width, trimming margins. The two files are renditions of one figure. Feature counts are correlated and the comparison pair is illustrative. These checks establish displayed similarity only. They cannot identify an acquisition error, intent or effect on diagnosis. No interpretation of pathology is attempted.

Figure 2's caption mentions AB-PAS staining. Its panels label EE and S100. A stain can be performed without being illustrated. Neither figure gives a Ki67 stain or counting basis to check 10% versus 40% across specimens.

## Two details to correct and several to qualify

* **Earlier treatment reports.** Discussion p 1492 describes a single prior experience of radiation for metastatic EMC, citing [Filannino](https://doi.org/10.4172/clinical-practice.1000433). The paper already cites [Ogura, reference 11](https://pubmed.ncbi.nlm.nih.gov/22678528/) on p 1491. Its abstract describes palliative treatment for metastatic disease in three people. A [2022 report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9044308/) describes brachytherapy at three sites in one person. A defensible replacement is “Several previous reports describe radiation for metastatic EMC. Evidence for repeated abdominal SABR alone remains sparse.” A narrower claim about the precise technique would require a separate search. The [mixed series in reference 13](../../2026-12-15-emc-lung-rt/realrt/README.md) included two EMC patients without linked metastatic indications or outcomes.
* **Keywords.** The [CARE checklist, item 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659415.1/Supplementary_material-Suppl.1-s1.pdf) points to the title page for keywords including “case report.” The title has this phrase. The five listed keywords omit it. This is a small reporting detail with no clinical consequence.
* **Drug activity.** The osteosarcoma citation [5](https://pubmed.ncbi.nlm.nih.gov/37505768/) can serve as an analogy. The [2020 review, reference 59](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) points directly to the [2013 EMC series](https://pubmed.ncbi.nlm.nih.gov/24345066/) with four partial responses among ten evaluable of eleven treated. Timon does not repeat the disputed survival result. In [reference 6, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/), both EMC patients had stable disease on trabectedin. The partial response was in mesenchymal chondrosarcoma. Timon claims sensitivity without specifying partial response. Keep that distinction.
* **Background.** The fifth-decade onset wording appears in the 2020 review. [Reference 1](https://pubmed.ncbi.nlm.nih.gov/10366145/) gives median patient age 52. The endpoint, citation placement and population may differ. The abstract's under 3% share is plausible in [one historical series](https://pubmed.ncbi.nlm.nih.gov/7270148/) with 14 of 603 cases. No universal denominator follows.

## Verification and next step

[Plan](plan.txt) · [Checks and reader guidance](checks.csv) · [Episode data](episodes.csv) · [Coverage](coverage.csv) · [Comparison passages](passages.csv) · [Source receipts](sources.json)

On 16 December 2026 we checked the full report, figures and only listed supplement, using PMC version 1 and the published PDF. The source register retains dates of cached records, PubMed identifiers, exact queries, file hashes and failed routes. The four PubMed results for a narrow radiation terminology search through online publication include a [primary intracranial case](https://pubmed.ncbi.nlm.nih.gov/35665108/) outside the metastatic comparison. The registry condition query returned 23 records, including broad mixed studies. Condition labels do not prove enrollment. The abstract's ongoing-trial identities remain uncertain. The WHO chapter remains unverified beyond catalogue and review support. The [previously verified Filannino chronology](../../2026-12-13-emc-clinical-search/series/README.md) supplements a current Crossref title match after renewed PDF access failed.

No public amendment or citing passage surfaced from the completed PubMed, Crossref, OpenAlex record and OpenCitations checks. Europe PMC, the additional OpenAlex list and direct journal access failed. Recheck at synthesis. The [notice to reference 8](https://pubmed.ncbi.nlm.nih.gov/31579002/) concerns a different report. Its scope remains unverified.

Run `python -B check.py` here for offline calculations and ledger checks. For original file replay put successful receipts in a separate directory under their exact keys and run `python -B check.py /path/to/files`. Live indexes can change. This mode compares 48 hashes, reads primary text, tables and linked sources, and runs the image comparison. The latter can also run alone with `python -B register.py /path/to/files` using only `paper`, `Fig1` and `Fig2`. Tested with Python 3.12, OpenCV 5.1.0 and NumPy 2.3.5. Captions and the image-only checklist require visual verification.

AI audit. Independent human review pending. Ask a pathology reviewer to compare the upper fields in the PDF and determine which acquisition information could explain the labels. Separately have a clinical reviewer assign each response date to each course and look for any post-treatment assessment for the last target. Reopen the fields and outcome entries if original acquisition details or a dated follow-up appear.
