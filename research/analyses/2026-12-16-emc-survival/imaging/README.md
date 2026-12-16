---
id: DOC-EMC-SURVIVAL-IMAGING-20261216
title: When did spread occur and how long were 13 people with EMC observed?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test time origins, follow-up, event counts and transmission of imaging findings in a clinical EMC series.
scope: Recurrence screen rank 61 and selected related papers. AI reconstruction pending human verification.
audience: [external reviewers, maintainers]
---

# How to read the 13-person imaging series

**Seven months is the median of the 12 recorded intervals from diagnosis to metastasis anywhere.** Five are zero. Seven have a positive interval and their median is 40 months. Neither measure predicts the timing of new lung metastases after surgery. A second headline figure, 40.5 months of follow-up, needs a definition before it can be reused as a mean.

[Kapoor et al.](https://doi.org/10.2478/raon-2014-0005) report a single-center retrospective series at a tertiary referral institution, with Dana-Farber and Brigham and Women's affiliations. Cases were evaluated between August 1995 and December 2011. The paper reports no exclusions among pathology-confirmed cases. Some patients first had care elsewhere. [Publisher PDF](https://reference-global.com/pdf/10.2478/raon-2014-0005) and [PMC PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC4110079.1/PMC4110079.1.pdf) have identical extracted text after whitespace normalization. We also read the [structured article](https://pmc.ncbi.nlm.nih.gov/articles/PMC4110079/). These are versions of one report.

[Plan](plan.txt) · [Comparison ledger](checks.csv) · [Selected Table 1 fields](series.csv) · [Citing passages](citing.csv) · [Receipts](sources.json)

## Follow-up and deaths

Results p. 237 gives average follow-up of 40.5 months, range 7–194. Nine patients were alive, three had died, one was lost. Table 1 p. 238 has three survival entries. The text independently identifies two deaths at 18 and 81 months. Treating the third entry at 143 months as the third death is an inference. Cause of death is unspecified.

**Conditional test.** Suppose follow-up runs from diagnosis, lasts at least through each recorded event, the three survival entries end at death, and all times use one clock. Give each row the largest of seven months, its observed event times and its death time where applicable. That yields 471 months in total even ignoring the additional follow-up detail for case 12. Somebody needs 194 months. The largest lower bound among possible survivors is 72. Adding at least 122 gives **593 months, a mean of at least 45.62**. Allowing half-month rounding for every entry does not close the gap.

* The [2016 review, Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5011171/) lists 12 followed and calls 40.5 the mean. Excluding any one nondeath as lost still gives at least 543/12 or 45.25 months.
* Case 12 was alive at about 43 months. Incorporating that detail gives at least 629/13. Even letting the 143-month row extend to 194 as a censored observation gives at least 558/13.
* Follow-up might start at first institutional imaging or referral. An average might denote a median. Using synthetic end times consistent with the printed lower bounds, 40.5 is feasible as a median with 13 observations allowing fractional months or with 12 complete cases in whole months. These possibilities leave the intended quantity open.

The three tabulated survival entries occur 8, 81 and 50 months after each person's recorded metastatic interval, assuming a shared diagnostic clock. Those entries cannot estimate survival after spread. No full censoring schedule or survival curve is provided. The five- and ten-year survival numbers of 100% and 88% in the Discussion come from [Kawaguchi's separate Japanese series](https://pubmed.ncbi.nlm.nih.gov/12599237/). That abstract also confirms 42 patients and 7.4 years of average follow-up. It does not supply the quoted metastatic numerator of 13. Using Kapoor's own comparison, 12 of 13 is a higher **proportion** than 13 of 42 but a smaller count. The referral setting limits interpretation.

## Do the other clinical conclusions survive?

| Check | Interpretation |
|---|---|
| Age and size | The ages in Table 1 total 716, averaging 55.08 years against 54 in the text. Sizes total 124.9 cm, averaging 9.61 against 9.3. The latter could reflect unrounded data, particularly for eight integer sizes. As a sensitivity analysis, only dropping case 6 among 13 single deletions reproduces both rounded means. That would also change the sex counts. Keep all 13. The 2016 review repeats both figures. |
| Recurrence | Cases 9, 12 and 13 had local recurrence after 81, 4 and 72 months. The mean 52.3 checks out. The paper does not specify the recurrence clock. At least one person died before two of those intervals elapsed if the clocks agree. The three events cannot determine cumulative incidence without observation times. |
| Competing events | In a **synthetic** example with the same event bounds, treating death before local recurrence as censoring gives a recurrence estimate at 72 months higher by 4/91 than treating it as a competing event. This illustrates dependence on the method and invented times only. The actual patient-level incidence cannot be reconstructed. |
| Tumor size and spread | Across the 12 complete pairs, Spearman correlation is −0.134 (approximate two-sided p = 0.677). Excluding zero months gives +0.288 (p = 0.531). Neither supports a clear association. These analyses omit one person with no interval recorded. They do not test risk of developing metastasis. |
| Primary site | Exact rank comparisons support the absence of a clear extremity versus torso distinction in size and interval. The authors omitted recurrence-free and survival interval analyses. A binary recurrence comparison would be a different test. |
| Imaging sites | Table 2 p. 239 combines pleura and lung parenchyma. Figure 3B shows both in one case. A lung measurement is available for 11 and one was too small to measure. Biopsy confirmed at least one site per metastatic patient, with additional sites assigned clinically. Separate organ counts and first lung dates remain open. |
| Treatment and growth | Eleven people had wide excision. The two without surgery had pulmonary metastases at presentation. The three PET cases were selected for progression and trial participation. The two-month visual change in Figure 3C–D does not identify a treatment-free interval. |
| Density and prognosis | The Results p. 239 call 41.0 Hounsfield units (HU) metastatic in case 12. Table 3 p. 240 gives 41.0 for recurrence and 37.3 for lung. Table 4 uses the highest value across **all** sites. In case 5, uptake 7.4 is illustrated in bone while peak density is in lung. Keep the proposed association exploratory. |

The [earlier imaging check](../../2026-12-14-emc-nagoya/mri/README.md) identified seven months, the density median and the nodal count discrepancy. We reproduced them and expanded the analysis. Table 3 lists three people with mediastinal node measurements against one in Table 2. The reported 31.2 HU median is reproducible over all 26 cells, compared with 29.4 over 21 metastatic cells. Some cells average multiple lesions. A single numerical match cannot establish what was analyzed. These repeated tests are linked to the same study.

## Citation use and possible overlap

Europe PMC returned 21 citing records including two preprints. All 13 PubMed Citedin records were among them. Eleven article texts could be checked for actual passages. Two publisher previews exposed references only for this purpose, and eight other routes did not yield usable text. OpenAlex reported 37 citations but its list query was rate limited. Two preprints resemble subsequent publications and remain unverified. These findings cannot establish exhaustive downstream use.

* [Balanzá et al., printed pp. 98–99](https://pmc-oa-opendata.s3.amazonaws.com/PMC5011171.1/PMC5011171.1.pdf) provide a direct reuse of the disputed summaries. Link each occurrence to the same root. Their five metastatic at diagnosis match five zero-month intervals. Their six other metastases match summed site counts, with overlap unresolved.
* The [breast case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4492482/) preserves the tentative nature of the density claim. A [report on extraskeletal osteosarcoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC12605497/) cites Kapoor with another source about a different tumor. This is a contextual reference issue only.
* Joint affiliation and disease queries yielded 11 Europe PMC and 13 PubMed results including the source. The [30-person Massachusetts General Hospital series](https://pubmed.ncbi.nlm.nih.gov/39256245/) has different institutional affiliations. The [publisher abstract](https://doi.org/10.1007/s00256-024-04800-6) rounds invasion in 11/16 to 68.9%, compared with 68.8% from the counts. Its 28 outcome classifications sum correctly. The [intra-articular study](https://pubmed.ncbi.nlm.nih.gov/27028835/) includes three EMC cases among knee tumors and a shared institutional affiliation. Kapoor lists no knee primary explicitly. [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) draws from New York and London. No individual linkage or independence established. Do not add cases across reports.

The archived article listing showed no separately named supplement. PubMed, Europe PMC and Crossref metadata searches found no linked public repair for Kapoor. Notices outside these sources remain possible. Run `python -B check.py` with SciPy or pass the directory of originals named by receipt keys for file checks, XML table reconstruction and publisher PDF comparison with Poppler. These are AI readings and computations only. Ask an independent reader to verify Table 1 against the Results and check the source clock and risk sets before assigning a replacement follow-up value.
