---
id: DOC-EMC-RUSH-LUNG-TIMING
title: When did the two deaths after lung spread at presentation occur?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Reconcile the published accounts of two deaths and identify which observations can be used in lung and treatment research.
scope: All 15 histologically diagnosed patients in the 1992–2019 Rush series.
audience: [external reviewers, maintainers]
---

# A death after two years in a series reporting both deaths within 17 months

**The two graphs, the individual table and the survival calculations all support a later death at about 26 months.** In [Fice et al., PDF pp. 5–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC8891938.1/PMC8891938.1.pdf#page=5), two people presented with lung metastases. The Outcomes paragraph says both died within 17 months. Table 2 gives 10.5 months for case 8 and 26 months for case 5, a 9-year-old. The [previous check](../../2026-12-13-emc-audit/lung/README.md) flagged the disagreement. [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8891938.1/10.1177_20363613221079754-fig3.jpg) now helps distinguish the alternatives. None of these checks verifies original patient records.

The [Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/) start at diagnosis or first presentation at the center. Lung disease was present at presentation in both cases. The paper does not establish that the survival clock starts on the date lung disease was first detected. The 15-person survival figures cannot estimate prognosis from lung metastasis.

## How the table predicts both curves

Replaying [all rows](timing.csv), two people died of concurrent cancers at five and seven months. The two deaths attributed to extraskeletal myxoid chondrosarcoma (EMC) came next. The other 11 were alive at last contact. The disease-specific calculation censors the two other deaths. The paper's percentages, including confidence limits, are reproduced at each year shown.

| Calculation | At risk at successive deaths counted | One year (95% interval) | Five and ten years (95% interval) |
|---|---|---|---|
| Overall survival | 15, 14, 13, 10 | 80.0% (59.8–100) | 72.0% (48.5–95.5) |
| Disease-specific survival | 13, 10 | 92.3% (77.8–100) | 83.1% (61.5–100) |

For a single death with n still under observation, Kaplan–Meier survival is multiplied by (n−1)/n. The intervals use survival times the square root of the sum of 1/[n(n−1)] for the standard error (Greenwood), with 1.96 standard errors each way and an upper limit of 100%.

After month 12 the overall curve needs a final multiplier of 72/80 = 0.90. Disease-specific survival needs the same factor. Together the rounded estimates require exactly ten at risk given the remaining single death and the stated follow-up. Two people left follow-up at 21 and 24 months. A third left at 28 months. The death must come between these withdrawals, allowing ties according to convention. **At 17 months, 12 would still be at risk** and the two final estimates would be 73.3% and 84.6%. A second EMC death by one year would instead conflict with the one-year numbers.

As a check independent of the percentages, both curves' last drops lie around column 170 in the 712-pixel figure, with columns 118 and 692 at zero and 24 years. This gives approximately 26.1 months. Allowing two pixels of uncertainty in each position still excludes 17. Figure readings can constrain event timing without identifying which person died then. Case assignment depends on Table 2. A different start date, a transcription problem or different source records remain possible. Mean follow-up from the printed rows is 61.57 months versus the reported 61.5. Rounding of the inputs or truncation could account for that small difference.

## Why clinical attribution remains limited

- The only subsequent metastasis appears in case 10 with 286 months total follow-up. The narrative describes isolated lung disease at the fourth local recurrence, surgery and four years disease-free. The first local relapse occurred after 11 years. Neither 286 months nor the first recurrence time is a survival duration from lung spread.
- The [individual table, p. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/#table2-20363613221079754) marks both synchronous cases N for the combined NR4A3/EWSR1 rearrangement field and the later case N/A. None of the three is documented as molecularly positive. The column contains nine Y, four N and two N/A. Table 1 lists nine NR4A3 and four EWSR1, while the Discussion reports only four specific to NR4A3. The authors raise older testing limitations. Retain the histologic diagnoses with this uncertainty. Do not use the genotype counts as verified fusion results.
- Cases 4 and 5, aged under 20, are marked for chemotherapy before and after surgery. Case 8 is also marked for chemotherapy afterward. The study describes two younger recipients and one palliative course without surgery. Yet Table 2 shows surgery for both people presenting with metastases and 13 overall, while the prose describes 12 and says one presenting with extensive metastasis received palliative radiation and chemotherapy instead. The only later lung case is marked negative for both radiation columns despite the recurrence description within the radiation group. The only living case with active disease (case 15) is marked for surgery without radiation, unlike the narrative. These differences preclude assigning a drug effect, a radiation subgroup comparison or a specific surgical pathway. No serial lung measurements or regimen-specific outcomes could be extracted.

## External checks and decision

The versioned [article archive](https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC8891938.) listed no separate supplement. [Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1177%2F20363613221079754) marked the report current. Two searches in [PubMed](https://pubmed.ncbi.nlm.nih.gov/35251555/) combining disease names with institution or author yielded five distinct records. Three others concern skeletal disease or laboratory material. [Gusho et al.](https://pubmed.ncbi.nlm.nih.gov/35962783/) analyzed 60 people in a US collaborative database, with a shared author and overlapping years. The abstract cannot establish case overlap or reconcile the dates.

Europe PMC identified 12 citing papers. We checked their PubMed records and citation contexts in eight available archived full texts. A Semantic Scholar citation search added two case reports on localized disease, checked at abstract level. We could not confirm any linked clarification of the 17 months. The [2025 review, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#Tab1) groups references to Shao, Fice and Wagner beside several survival claims. The five-year range of 82–90% does not cover Fice's 72% or [Shao's 71%](https://pubmed.ncbi.nlm.nih.gov/27402218/). This grouping cannot establish which source supports each number. OpenAlex showed 18 citations, but its list request was rate-limited. Other reports, unpublished links and different author names remain gaps.

Retain this as a candidate for a human source check. Request the start date definition, confirmation of the two event times and clarification of treatment coding before using these cases in a quantitative analysis. The [plan](plan.txt) and [receipts](sources.json) identify the test, source versions and limitations. Run `python -B check.py` offline, or add a directory containing the downloaded files under their receipt keys to verify the hashes, PDF, XML, graph and record counts with PyMuPDF and Pillow. The transcription preserves the letters b and c in Table 2 for radiation given for metastasis and disease present at presentation. Checks are AI-assisted. Human review remains pending.
