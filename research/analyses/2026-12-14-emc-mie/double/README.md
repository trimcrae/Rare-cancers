---
id: DOC-EMC-MIE-DOUBLING
title: Can the Mie lung growth studies supply an EMC doubling time?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check whether serial CT findings can be assigned to EMC and audit conflicting survival outcomes.
scope: Two overlapping sarcoma reports and selected citing studies on lung metastases.
audience: [external reviewers, maintainers]
---

# Can the Mie lung growth studies supply an EMC doubling time?

**No EMC-specific scan pair could be verified.** Three people in the 2017 series have a diagnosis broad enough to warrant checking, but their precise subtype and individual growth measurements are missing. The same article gives materially different survival results in its text and graph. Keep the series out of quantitative EMC estimates. A reporting discrepancy in a mixed cohort does not establish an EMC treatment effect or an error in anyone's care.

## What the lung scans support

- **[Nakamura 2011](https://pubmed.ncbi.nlm.nih.gov/21805254/)**, [Springer record](https://doi.org/10.1007/s10585-011-9413-9). The abstract describes 40 people with at least two sequential chest CTs at least 14 days apart. Median volume doubling times were 21.5 days overall, 26 for 29 soft-tissue sarcomas and 13 for 11 bone sarcomas. It provides no EMC-specific observations. The publisher's PDF route returned a subscription preview. CiNii and ISTEX identified the record, with institutional sign-in at the ISTEX file. OpenAlex and Semantic Scholar marked the paper closed. **Tables remain unresolved.**
- **[Nakamura 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5293497/)**, [journal PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC5293497.1/PMC5293497.1.pdf), pp. 560–561. Of 56 patients, seven lacked a second CT and one had chemotherapy-associated disappearance of initial lung lesions. **27 of 48** included patients had been reviewed in the earlier study (Methods, reference 8). The cohorts overlap. Median volume doubling time was 35 days across 48 patients selected for surgery and/or radiofrequency ablation, range 10–506. All had CTs at least 14 days apart before treatment without chemotherapy in that interval. Table 1 counts 25 treated with chemotherapy for lung metastases at some point. Whole-course treatment histories cannot be inferred from the measurement window.
- The Results separately list three “extraskeletal chondrosarcoma”, two “chondrosarcoma”, two myxoid liposarcomas and four other tumors. The first two labels do not specify myxoid histology. Myxoid liposarcoma is a different disease. Neither the four tables nor the two figures link a confirmed EMC diagnosis to the same lesion across scans. No supplementary-material element appears in the archived XML. The 3-to-6 and 5-to-10 mm examples in the Discussion are projections. At constant exponential growth, doubling a sphere's diameter takes three volume doublings. The paper's wording for V1 and V2 is ambiguous, and there are no paired inputs here to test its actual implementation.

## Three discrepancies within the 2017 report

| Outcome | Published accounts | Check |
|---|---|---|
| Last follow-up | Abstract p. 559 and [PubMed](https://pubmed.ncbi.nlm.nih.gov/28203089/) give 5 without evidence of disease, 3 alive with disease and 32 dead. Results p. 561 give 15, 3 and 30. | The totals are 40 and 48. The body lists 25 lung-related deaths and five other causes with one death each. This favors its internal accounting without resolving the underlying records. |
| Survival at 3 and 5 years | Abstract, Results and Discussion give 32% and 16.8%. [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5293497.1/ott-10-559Fig1.jpg) labels all 48 and plots higher survival at both times. | The 60-month segment sits near one-third, about twice the printed 16.8%. Methods start the survival clock at initial lung treatment. There is no second explicit time origin to explain the discrepancy. |
| Number of lung metastases | Abstract and Results give P < 0.001 for the univariate Cox analysis. Table 2 p. 562 gives 0.008 for the same predictor, hazard ratio 1.125 and interval 1.031–1.227. | Both meet the stated 0.05 threshold. The association with completeness of treatment elsewhere in the article is a different test. See the [main analysis](../README.md). |

The first two checks address different quantities. Deaths by last contact cannot determine a survival curve when people have different follow-up lengths. The graph could be the wrong version, the prose could use another analysis, or either could have a transcription problem. No replacement estimate is warranted. A PubMed title-word or DOI search found only the article and Crossref returned zero updates linked to its DOI. These checks can miss notices. Direct publisher access failed.

### Reproducing the graph check

On the 577 × 402 pixel source image, measure rightward and downward from the upper left, starting at zero. The tick centers for months 0 and 150 are approximately x = 97 and 525. Survival 0 and 1 are at y = 316 and 24. Linearly interpolate months and convert y to survival by (316 − y) / 292. Vary each tick independently by ±2 pixels, round x to the nearest column, and inspect all those columns between rows 16 and 301 inclusive. Retain every gray value below 160 on the 0–255 scale, including marker edges. Use a wider row range around those marks as a sensitivity check.

| Month | Columns | Dark rows, outer limits | Wider rows tested | Survival envelope |
|---:|---:|---:|---:|---:|
| 36 | 198–202 | 178–205 | 175–210 | 35.6–49.0% |
| 60 | 266–270 | 220–221 | 216–226 | 30.1–34.9% |

These are analyst-chosen graphical tolerances, not statistical confidence intervals. Both printed rates fall below even the wider bands. No individual event times were reconstructed. [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC5293497.1/ott-10-559Fig2.jpg) stratifies by doubling time and completeness of treatment. It cannot identify an EMC curve or recover pooled survival without follow-up information.

## Linked material and limits

The [search plan](plan.txt) and [source receipts](sources.json) cover this focused follow-up. OpenAlex forward citation lists had 21 and 23 records, 42 distinct work IDs. All 15 Europe PMC citations checked for the 2011 report occurred in its OpenAlex set. Title screening prioritized serial CT studies and related cohorts. DOI queries in DataCite and Figshare returned no linked data. This was a bounded screen, with no claim of exhaustive coverage of conference proceedings or datasets.

| Linked source | What was accessible |
|---|---|
| [Isidro 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7548352/) | Serial CT modeling in 95 people. The subtype table lists five chondrosarcomas without specifying EMC. Treatment could occur between scans. Supplementary Material 1 is cited for modeling and could not be verified. The PMC file link returned a download interstitial and the Europe PMC request timed out. |
| [Ahn](https://pubmed.ncbi.nlm.nih.gov/34730372/) and [Omura](https://pubmed.ncbi.nlm.nih.gov/34743302/) | Abstracts report 40 patients with two preoperative CTs and 37 undergoing metastasectomy, respectively. No EMC-linked growth measurement in either abstract. Ahn full and supplement routes denied access. Omura preview only. |
| [Nakamura 2015](https://pubmed.ncbi.nlm.nih.gov/25913621/) and [2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8590959/) | The 71-person biomarker abstract offers no EMC scan pair. The multicenter report lists four extra-skeletal chondrosarcomas among 92 people with soft-tissue sarcoma, again without a specific myxoid designation. No assumption of independent patients or person-level linkage. |

**Decision.** Reopen the growth question on a legally available 2011 histology table or a supplement linking explicit EMC pathology to scan dates, paired lesion dimensions and intervening treatment. Before raising a correction, have a human check pp. 559–562 and confirm the Figure 1 version, population and time origin. Keep this as a mixed-sarcoma audit separate from any count of EMC-specific corrections.

**Reproduction.** From this folder run `python check.py` for offline arithmetic and graph sensitivity using the recorded landmarks. With Pillow installed, `python check.py --fetch` also checks hashes, XML text and source pixels for the 2017 paper. Alternatively supply the path to a folder containing `PMC5293497` and `PMC5293497_1.jpg` matching the receipts. Interpretation and image inspection were AI-assisted. Human verification remains pending.
