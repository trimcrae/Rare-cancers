---
id: DOC-EMC-US-LUNG-RT
title: Who contributed to the lung radiation safety estimate?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test overlapping US sarcoma cohorts, subtype identification and patient counts behind a published safety estimate.
scope: Three US reports, three meeting records and the five main forest plots of a separate systematic review.
audience: [external reviewers, maintainers]
---

# A safety estimate needs its underlying counts

**The US reports establish lung irradiation for sarcoma. The accessible records do not link a confirmed extraskeletal myxoid chondrosarcoma (EMC) diagnosis to a treated lesion's course.** While checking the histologies we found conflicting safety information in a separate [2025 review by Singh et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/).

## The three treatment reports

| Primary source | People and lung metastases | Clinical limit |
|---|---|---|
| [Baumann 2016](https://pubmed.ncbi.nlm.nih.gov/27111504/) | 30 people, 39 lesions, 2011–15 | Local control at two years was 86% across histologies. |
| [Baumann 2020](https://pubmed.ncbi.nlm.nih.gov/32588468/) | 44 people, 56 lesions, 2011–16 | Local control at two years was 90% across histologies. |
| [Asha 2023](https://pubmed.ncbi.nlm.nih.gov/36914598/) | 50 people, 109 lesions, 2005–21 | One-year local control was 96%. New metastases were the main pattern of failure. |

Local control can include a lesion that never shrank. No abstract provided an EMC-specific trajectory, dated pretreatment growth or a patient-level response for EMC. [Singh Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#T1) lists three chondrosarcoma patients each for Baumann 2020 and Asha. That broad label cannot establish EMC or exclude EMC among cases grouped as other.

All 11 authors of Baumann 2016 recur by surname and initials in Baumann 2020. The two reports share Pennsylvania affiliations, nested years, a 0.5–8.1 cm lesion range and median follow-up of 16 months. The later study cites the earlier one and identifies Massachusetts General and Pennsylvania. The earlier abstract names two university hospitals without identifying them in Methods. **Overlap is plausible, its extent unknown.** The [2014](https://doi.org/10.1016/j.ijrobp.2014.05.553), [2018](https://doi.org/10.1016/j.ijrobp.2018.06.207) and [2022](https://doi.org/10.1016/j.ijrobp.2022.07.1572) meeting bylines are each subsets by surname of the corresponding journal bylines. Treat these as possible precursors. Do not add their participants.

## What the review figures show

The review says 13 reports, 533 patients and 940 lung lesions. The [transcription](table.csv) distinguishes blank cells for missing study rows from displayed zeros. Local control uses lesions and survival uses people. These sums reconstruct the review's reported counts, without deduplicating people or assuming full follow-up.

| Endpoint | Text | Figure and arithmetic |
|---|---|---|
| Local control at one and two years | 13 and 12 reports, 940 and 831 lesions | [Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#F1) and [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#F2) agree on membership. Removing Asha's 109 reproduces 831. |
| Grade 3–5 toxicity | 13 reports, 533 people | [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#F3) has 14 rows. Both Gutkin 2022 and 2023 appear. Table 1 contains only 2023. |
| One-year survival | 12 reports, 494 people | [Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#F4) shows 11. Its rows omit Gutkin and Mehta, leaving 478 using the treatment column. |
| Two-year survival | 11 reports, 444 people | [Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#F5) restores Mehta and drops Asha. Its 11 rows give 444. |

The 13 listed populations total 550. Replacing Dhakal's 52 with the 14 marked treated gives 512. Subtracting Gutkin's 18 gives 494, then removing Asha's 50 gives 444. [Dhakal's abstract](https://pubmed.ncbi.nlm.nih.gov/21277105/) actually reports **15** treated for 74 lesions, which would yield 513 in this reconstruction. These are denominator checks. Neither 512 nor 513 establishes the total used. The [2022 Gutkin paper](https://pubmed.ncbi.nlm.nih.gov/35643255/) reports 217 people and 88 irradiated lesions across sites. The figure label alone cannot show that this was its source or that it added 21 people. [Gutkin 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9976442/) concerns lung metastases.

**Asha needs separate checks for any toxicity and severe toxicity.** The [original abstract](https://pubmed.ncbi.nlm.nih.gov/36914598/) gives 16% overall, or eight of 50, and 25%, 20% and 14% in groups of 10, 24 and 16. None fits whole patient counts rounded to the nearest percent with those three denominators. Allowing smaller evaluable groups and eight patients with toxicity gives one possible solution, 2/8, 4/20 and 2/14. This is a hypothetical reconciliation. The denominators are unverified.

The review's Table 1 says no grade 3 or higher events for Asha. Figure 3 displays 0.02. The review gives 0.1% pooled severe toxicity with a 95% interval ending at 0.5% in the abstract and 0.1% in Results. The eight patients above cannot resolve this severity question. No revised pooled estimate is justified. Table 1 also gives 63.3% at two years for Lindsay while Figure 5 gives 82%, agreeing with [Lindsay's abstract](https://pubmed.ncbi.nlm.nih.gov/29808081/).

## Checks and decision

[Plan](plan.txt) · [Source receipts](sources.json) · [Meeting and journal records](reports.json). Run `python -B check.py` here. Supply the downloaded file directory as an argument to check hashes, article data and image row counts using lxml, Pillow and NumPy. The program counts bands of printed estimates, excluding headers and the pooled estimate. Figure values were read visually by AI. A second AI checked the toxicity row count and key discrepancies. Human verification remains pending.

Targeted PubMed, PMC, OpenAlex and Crossref searches and citation checks used author, disease, radiation and lung terms. The journal abstracts and the 2025 review were accessible. OpenAlex provided no open copy of the three US primary reports or their meeting records. Publisher requests were blocked or payment-restricted. Supplements and individual outcomes remain unresolved. Crossref update checks for the three journal articles returned zero. Before a correction, verify the figures against the authors' extraction sheet, especially Gutkin 2022, the grade counts for Asha, the Dhakal subgroup and the denominator for each endpoint. Keep this question separate from EMC efficacy.
