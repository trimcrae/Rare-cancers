---
id: DOC-EMC-RECONCILIATION-TRIALCUT-20261217
title: Which deaths count in the survival analysis?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile the trial survival landmarks with mortality tables, protocol changes and earlier reports.
scope: EZH-202 and linked trial versions. Epithelioid sarcoma evidence is contextual.
audience: [external reviewers, maintainers]
---

# Which deaths count in the survival analysis?

**The trial's public mortality table cannot be used to reconstruct overall survival in any of its eight groups.** A safety count may cover much less follow-up. In the very same study, an FDA document shows how a smaller count can arise. A reader should use the overall survival section to discuss survival and retain the reporting window when quoting the safety table. No specific death, side effect, response or survival estimate for an EMC patient follows from this comparison.

## Why the last group no longer needs a confidence interval assumption

The [previous analysis](../../2026-12-17-emc-comparisons/survreg/README.md) showed the discrepancy in seven groups from rounded survival percentages alone. It left group 5 uncertain without a variance assumption. This is the group of 62 with **epithelioid sarcoma**, distinct from the group containing EMC. Compare [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02601950?tab=results) outcomes 7 and 8 and the [European results](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-002469-41/results), then the adverse event totals.

- Group 5 shows eight deaths from all causes. Reported survival at weeks 24, 32 and 56 was 85.5%, 77.2% and 57.3%. Under ordinary unweighted Kaplan–Meier with fixed entry at first dose, those landmarks require at least eight deaths. A separate integer search here finds no path with seven or fewer. It finds a path with eight even though losing track of so many people early may be unrealistic. The risk sizes at the deaths could be 44, 24, 23, 22 then 21, 19 then 14, 5. This example is a mathematical check only.
- Survival was still above half at week 56. The registry also reports a median at 82.4 weeks. At least one more death was required to reach half. Censoring alone cannot make that step. The count must therefore be at least **nine** over survival follow-up. No interval estimator is needed.
- Groups 6 and 7 also report later medians after more than half survived to week 56. Taking one additional event in each of 5, 6 and 7 brings the earlier conservative minimum of 78 by week 56 to [at least 81 over follow-up](bounds.csv). Even allowing ±0.1 percentage point gives 79. The mortality fields sum to 35. This is one issue across two displays. Do not describe the difference as missing safety deaths. Different individual windows, data cuts and inclusion rules may be responsible.

## An independent example in the same trial

The [2020 FDA review](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/211723Orig1s000MultidisciplineR.pdf) gives three different questions. Use printed page numbers or the links to the corresponding PDF pages.

| Question for cohort 5 | Evidence | What can be inferred |
|---|---|---|
| How many deaths were counted near treatment? | [pp126–129, safety and Table 37](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/211723Orig1s000MultidisciplineR.pdf#page=127) give seven among 62 through 30 days after last dose, with a September 2018 safety cut. | The reviewer ascribed all seven to disease progression and acknowledged some different initial attributions. |
| How many deaths contributed to the displayed overall survival analysis? | [Figure 28, left inset](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/211723Orig1s000MultidisciplineR.pdf#page=178) shows 16 of 29 and 14 of 30. These are disjoint exposure groups. The right plot is progression-free survival. | At least 30 deaths among the 62 by the time of this analysis, since the 59 are a subset. The totals cannot identify when the other deaths occurred. No identical cut is assumed. |
| How many does the later registry list under all-cause mortality? | Eight among 62. This is also the European fatal adverse event count. | The similarity to seven is only a lead. No record examined establishes that these eight came from the same 30-day summary. |

[42 CFR 11.48(a)(4)](https://www.govinfo.gov/content/pkg/CFR-2024-title42-vol1/pdf/CFR-2024-title42-vol1-sec11-48.pdf) specifies time frame and all-cause reporting in the adverse event section. The [rule explanation on p65096](https://www.govinfo.gov/content/pkg/FR-2016-09-21/pdf/2016-22129.pdf#page=115) describes a separate aggregate. [European validation rules §5.8.2.6–7](https://eudract.ema.europa.eu/docs/userGuides/EudraCT%20V10.4.0.0%20Results%20Validation%20Rules%20Supplementary%20Specification.pdf#page=33) constrain the fatal adverse event count to be at most the all-cause count. Equality is not required. These documents help interpret field meanings. They cannot establish what the sponsor submitted, regulatory applicability or a violation. The maximum window of 5.75 years cannot by itself establish equal individual follow-up. This qualifies the interpretation of the earlier printed conflict. No clinical evidence here establishes unreported toxicity.

## Study overlap and apparent discrepancies

1. The [original design abstract](https://web.archive.org/web/20221024110146id_/http://ascopubs.org/doi/10.1200/JCO.2016.34.15_suppl.TPS11071) names three groups, eligibility from age 16 and epithelioid disease within group 3. [FDA Table 21](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/211723Orig1s000MultidisciplineR.pdf#page=108) documents six transfers to group 5. Treat the description as a design stage. It does not establish EMC enrollment or an extra six participants. The design reports no phase II response outcomes.
2. The [2020 conference table](https://web.archive.org/web/20220616215610id_/https://ascopubs.org/doi/10.1200/JCO.2020.38.15_suppl.11564) includes the 44 people in cohort 6 as of July 2019 plus 62 in cohort 5. Nine and five responses yield 14/106, matching [FDA Table 26](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/211723Orig1s000MultidisciplineR.pdf#page=114). The final trial record has 69 in cohort 6, with 11 responses. Never add successive snapshots.
3. For cohort 5, the table implies 13/62 with disease control and reports 3.7 months median progression-free survival. The [journal summary](https://pubmed.ncbi.nlm.nih.gov/33035459/) gives 16/62 and 5.5 months. The registry gives 16/62 at 32 weeks and 23.7 weeks median progression-free survival. FDA Table 58 yields 13 people with control in a 59-person exposure analysis. Table 55 shows investigator and independent review both give nine responses but differ on how many were complete. These observations make the assessor worth verifying. The numbers alone cannot establish the exact source of the disagreement.
4. The FDA report itself has internal conflicts. Compare p174, describing three people below age 16, with pp86 and 145 and [the contemporaneous label §8.4](https://www.accessdata.fda.gov/drugsatfda_docs/label/2020/211723s000lbl.pdf#page=8) specifying three age 16. The legend to Figure 26 mentions a different drug and regimen. The p176 lower exposure denominator differs from Table 58 and the Figure 28 inset. These concern the linked regulatory analysis of epithelioid sarcoma. Keep them separate from the EMC literature error count. No dosing error in patient care is established.

## Limits and reproducibility

[Checks](checks.csv) include the interim safety and efficacy arithmetic, treatment durations and controls. The two abstracts are retained as trial evidence and excluded as EMC reports. Neither specifically describes EMC. The original design names several examples and allows other tumor types. The later analysis covers only epithelioid sarcoma. The complete units for the two meeting abstracts are the archived published abstracts, including the single data table in 11564. The [journal archive](https://web.archive.org/web/20221207094020id_/https://www.thelancet.com/journals/lanonc/article/PIIS1470-2045(20)30451-4/fulltext) stopped at a purchase screen. The full paper and FDA review remain partial. The OUP archive returned a journal home page. The US historical requests yielded no usable older results. No public correction resolving the mortality issue was identified. Source receipts include failed and uninformative pages. Current US result fields matched the earlier export.

[Source keys](sources.json) include all 199 Europe PMC trial identifier hits, plus 370 forward links to the comparator article screened for direct leads using the title terms in check.py. All 59 matching titles, including potential treatment or disease links, were crosswalked along with eight Crossref results. The remaining 311 indirect links to that non-EMC report remain available for a full-text search refresh. That relevance filter does not exclude any candidate already on the ledger. Original versions, identifiers and public sources are retained in the [discovery table](../additions/discovery.csv).

Run check.py for the bound search, response counts and exact intervals. Add the raw archive folder to compare source fields, public abstracts and the FDA printed pages. The latter also uses Poppler and Tesseract with English recognition for the left inset after visual transcription. No OCR result substitutes for human verification. Recheck the actual individual cutoff rules for each public table, request no patient identifiers and verify the archived control-rate footnote and investigator vs committee attribution before publication.
