---
id: DOC-EMC-OUTCOMES-JICOURSE-20261217
title: What the pelvic and groin cases show about treatment and follow-up
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test reported treatment effects, course lengths and source attribution against the original cases.
scope: Three case reports, their historical comparisons and selected citing passages.
audience: [external reviewers, maintainers]
---

# What the pelvic and groin cases show about treatment and follow-up

All three reports describe extraskeletal myxoid chondrosarcoma (EMC). Their outcomes answer different questions.

| Published claim | Best supported reading | What a reader should verify |
|---|---|---|
| [Honda, Summary and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/) describes more than seven years of complete response. | Marked local shrinkage without surgery. The authors report no metastases on systemic CT at year seven. | Their Outcome section still describes around 2 cm at month 24. Trace tissue could represent inactive disease. No complete response definition, start or confirmation date establishes the duration. Figures 6–7 are dated six years from diagnosis while the text cites them for seven years from treatment. |
| [Ji, Discussion, ref 20](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2023.1249928/full) says radiation lowers postoperative complications from 41% to 20%. | The [cited sunitinib abstract](https://pubmed.ncbi.nlm.nih.gov/24703573/) describes ten patients with progressive metastatic disease and one operation after drug treatment. No such comparison appears there. | A source for the surgical harm claim is needed before using it in counseling. The full cited discussion was unavailable. |
| [Jennings, title and Learning points](https://pmc.ncbi.nlm.nih.gov/articles/PMC8395296/) describe a sustained response to imatinib. | The Abstract and Outcome describe three years of stability with minimal gastrointestinal effects. | Bilateral lung metastases were reported at presentation. There are no serial lung measurements, pretreatment growth estimate or documented objective response. The [functional study in ref 14](https://pubmed.ncbi.nlm.nih.gov/9797363/) concerns a deletion at codon 579. It cannot validate the predicted effect of the substitution at 557 in this patient. |

## The percentages have a plausible alternative meaning

[Drilon, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) has 10 distant relapses in 51 surgical patients without radiation (20%) and 9 in 22 with radiation (41%). This is a different endpoint and the order runs the other way. Selection of higher-risk patients for radiation is possible. Two-sided Fisher exact P = .081 using those margins. Honda reproduces these strata correctly in the treatment discussion despite the separate aggregate discrepancy in courses-20. The numerical coincidence cannot establish where Ji obtained the pair. The [localized registry study Ji cites next](https://pubmed.ncbi.nlm.nih.gov/27819877/) assesses cancer-specific survival.

Honda also gives 31 combined-treatment patients in the [Bishop series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/). Table 1 has 23 preoperative and 10 postoperative, yielding **33**, plus eight treated by surgery alone. The one combined-treatment relapse occurred at 143 months, compatible with 100% control at ten years. The [earlier 117-case abstract](https://pubmed.ncbi.nlm.nih.gov/10366145/) reports 40/83 local and 35/76 distant events among differently evaluable subsets. It lists proximal extremity or limb girdle as adverse in the multivariable summary where Honda says trunk. Verify the original model and reference categories.

## Inspect the treatment chart

[Honda, Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4841/9890794/4d286800d416/bcr-2022-250218f05.jpg) shows five filled cisplatin arrows and **20 hollow carboplatin arrows**. The Treatment and Discussion both give **19** carboplatin courses. The chart does not define a marker as one delivered dose. Nineteen or twenty administrations over 29 months can both fit increasing intervals. Retain 19 as reported and verify against the administration log before changing the count. The replay checks pairs of vertical edges in three rows of the original 646 by 230 image. Two AI readings agreed after recounting. Human verification remains pending.

- Radiation was 36 Gy in ten fractions then 30.8 Gy equivalent in eleven. Preserve the equivalent qualifier. Cisplatin was scheduled at 120 mg per patient per course. Grade 4 thrombocytopenia followed two courses. The reduction to 100 mg per patient is described after three. See the separate rtcases comparison for later changes in reporting.
- The chart changes month spacing early. The first plotted volume below half is 173 from 401 cubic centimeters, about a 57% reduction. The final label 4 near month 50 is just below 1% using rounded values. The graph does not extend to seven years. This qualifies the abstract-level reading in reviewfig-60.

## Reconstruct the historical table

[Ji, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10756670/) includes five prior male cases. The current woman is absent despite the caption. Her 18 months without reported recurrence or metastasis follow extensive surgery and postoperative anlotinib. Figure 4 shows local imaging. The [2018 pelvic case](https://pubmed.ncbi.nlm.nih.gov/30325000/) and Honda predate even the [March 2023 title-matched version](https://doi.org/10.21203/rs.3.rs-2660921/v1). Keep that version separate pending text comparison. Prior pelvic involvement is clear. Priority for the narrower combination with destructive invasion from the buttock is unresolved.

[History](history.csv) preserves every printed row and code. [Zhang, Case 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3961448/) matches age, site and dimensions but ends with pathology. Review of both cases and the discussion found no patient-specific recurrence or metastasis follow-up for that man. Keep these outcomes unknown as in drugcourse-22. Only two rows with paired negatives carry follow-up times. Full older reports for refs 4–7 would help verify the other cells.

## Verification and next steps

[Checks](checks.csv) include agreements, unresolved claims and conflicts. [Coverage](coverage.csv) documents the whole-report reading. [References](references.csv) identifies each citation, where to look and which comparisons depend on abstracts or are still unavailable. Prior checks are linked without treating repetition as independent evidence. Human review is pending. No correction notice appeared in PubMed linked comments or Crossref update searches for the three main articles. These searches cannot exclude other notices.

The [site search](search.csv) reconciles all 202 Europe PMC results for the disease phrase and buttock, gluteal or pelvic terms to existing candidates. The [forward links](passages.csv) combine PubMed cited-in and OpenCitations. Europe PMC citation requests failed. For the three main reports, four of five distinct citing pairs have interpretable passages. Other edges are inventory leads only. Next retrieve the missing [pathology citing report](https://pubmed.ncbi.nlm.nih.gov/36948401/) and verify which variant and outcome it describes. Separate scope leads include the [mixed treatment comparison](https://pubmed.ncbi.nlm.nih.gov/32864096/), [genomic report with three listed workbooks](https://pubmed.ncbi.nlm.nih.gov/39086683/) and [1992 abdominal wall report](https://pubmed.ncbi.nlm.nih.gov/1531226/). The last yielded an abstract only.

Run `python -B check.py` here for the ledgers and arithmetic. Add a directory of receipts matching [sources.json](sources.json) for full hash checks and tests on the original tables, chart and source passages with lxml and Pillow. These checks verify transcriptions and calculations, leaving diagnosis, image interpretation and unpublished records outside their reach.
