---
id: DOC-EMC-OUTCOMES-APAFEN-20261217
title: Interpreting response, follow-up and severe toxicity in the apatinib series
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test how mixed-cohort results relate to the three EMC observations and how later reports used them.
scope: Xie and colleagues, the archived appendix, survival and imaging displays, the registry, comparator studies and citing reports.
audience: [external reviewers, maintainers]
---

# What can the three EMC observations tell us?

[Xie and colleagues](https://doi.org/10.2147/cmar.s253201) identified 40 people treated with apatinib for several different types of chondrosarcoma. They could analyze 33, including three with extraskeletal myxoid chondrosarcoma (EMC). All three had lung involvement. All three had **no previous systemic therapy recorded** in [Appendix Table 1](https://web.archive.org/web/20200627202040id_/https://www.dovepress.com/get_supplementary_file.php?f=253201.docx). Previous local care remains possible. A response to this drug after chemotherapy in EMC cannot be estimated here.

[Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/#F0001) shows one myxoid bar reaching 30% shrinkage. One myxoid partial response appears in the narrative and two in the appendix. There is no key linking measurements to people, confirmation scans or lung lesions. The **chest scans in Figures 5–8 show conventional chondrosarcoma**. None demonstrates shrinkage of an EMC lung metastasis. Pathologists reviewed diagnoses centrally. Individual molecular results are unavailable.

## Severe side effects and the dates of stopping treatment

The [Toxicity section](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/#S0003-S2003) reports 12 of 33 patients with severe loss of appetite. The other severe categories involve nine, three and two patients. Their overlap is unknown. Between 12 and 26 people could account for these four categories. Other severe events may also have occurred. Eleven people withdrew for adverse events or deterioration, accounting for 11 of 28 discontinuations. The two deaths from infection were described as possibly treatment related.

A [later review, paragraph citing reference 117](https://pmc.ncbi.nlm.nih.gov/articles/PMC9697271/) gives 33% for severe events. **At least 36.4%** of the 33 had one based on appetite loss alone. The 33% figure fits withdrawals among all 33. How the review chose the number remains unknown.

The paper says withdrawals occurred after one to eight months, with a median of four. The 11 appendix records coded for deterioration have dates in the progression column 32 to 636 days after starting, median 336. Seven exceed even 8 × 31 days, including both EMC records coded for deterioration at 327 and 636 days. Those dates cannot all be dates of the described withdrawals if the groups correspond. Later observation after stopping treatment is possible. The previously flagged 21.2 months remains unsafe to describe as the duration of response or the time taking the drug in EMC.

## An early death and two survival curves

[Methods and Figures 2–3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf#page=6) use the start of apatinib for both clocks. If death or progression ends progression-free survival and every first death is followed for both outcomes until an event, the first progression-free survival drop must come by the first overall survival drop. The graph instead shows a death at roughly month **1.04** and the first progression-free drop at **2.37**. A censor mark at about **1.06** could reflect ending observation early. The marks cannot be linked to a specific patient. The paper allows follow-up by phone when patients are too ill to attend, making different last scan and last contact dates plausible.

As a sensitivity test, changing only the first progression-free censor to an event would multiply the subsequent curve by 32/33, moving the [earlier conditional six-month reconstruction](../../2026-12-16-emc-survival/curves/README.md) from 75.91% to 73.61%. This illustrates why the event rules matter. Neither figure is a proposed replacement for the published rates.

### Which follow-up calculation fits?

The abstract identifies the central values in Table 2 as quartiles, 14.57, 22.10 and 22.97 months. The table's general note also mentions confidence limits. Four readings give different answers.

| Calculation | Test against the displays |
|---|---|
| Death or last contact for all 33 | Only 16 remain at risk by month 15 in Figure 3. Median at most 15 months. |
| Last contacts among the 23 alive at observation end | By month 21 there are 33 − 14 at risk − 7 deaths = 12 other exits. If all represent last contacts, the median is at most 21. |
| Potential time from start to February 2, 2020 for everyone | Median 21.10 in 30-day months. The three printed values occur as the 12th, 20th and 24th ordered times, which are unconventional quartile ranks among 33. |
| Reverse Kaplan–Meier using the overall survival data | First and second quartiles fit the 12–15 and 21–24 month intervals. The upper quartile must occur between months 27 and 30 under the assumptions below. |

For the last test, read the Figure 3 risk and cumulative event rows at the 17 successive three-month ticks. Assume no delayed entry, ordinary censoring, matching tick conventions and no ambiguous boundary exits. Reverse the roles of deaths and last contacts. In an interval with n people entering, k remaining and d deaths, the multiplier for remaining under observation ranges from k/(n − d) to (k + d)/n. The limits put all deaths before or after the contacts respectively. Multiplying those extremes gives **25.74%–28.27% at month 27**, then **10.30%–11.31% at month 30**. The 25% crossing falls after month 27. The estimator, sample and exact dates remain open. A different population or confidence limits could change the interpretation.

## Source comparisons

- [Table 1 of a subsequent review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10971225/) gives age 44.5, median progression-free survival seven months and 47% at six months in the Xie row for 33. Age 44.5 is the midpoint of 17–72. Mean age was 40.91. Seven months describes the 20 conventional cases. The mixed median was 12.4 months. The 47% matches **dasatinib** in Xie's Table 3. The origin of the mismatch is unknown. The counts of response categories and listed severe events do agree with the main article.
- Xie's discussion attributes increased drug effects to three transporters. [Mi and colleagues, reference 32](https://pmc.ncbi.nlm.nih.gov/articles/PMC2969180/) report no such change for ABCC1. The following clause about the other two is consistent with the source. No clinical benefit follows from this laboratory comparison.
- [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04260113) lists 40 enrolled. Registration followed the analysis cutoff. The retrospective summary and interventional design field should both be retained. In [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/) the separate pazopanib trial in EMC labels its 12-month landmark, and the conventional trial labels 16-week disease control. Neither should be transferred to a six-month outcome.
- [References](references.csv) separates 33 cited sources by access level. [Passages](passages.csv) reconciles Europe PMC, PubMed, Semantic Scholar and OpenCitations leads with the [earlier citing report readings](../../2026-12-16-emc-survival/apatinib/citations.csv). Four sources returned 11, 9, 10 and 11 links respectively, 13 distinct candidates after reconciliation. One apparent reverse edge concerns an earlier osteosarcoma paper. A book chapter lists Xie in bibliography entry 51. No endorsement is inferred from either. Missing passages remain open.
- No correction of the index study was identified in [Crossref updates](https://api.crossref.org/works?filter=updates:10.2147/cmar.s253201&rows=20) or [PubMed links](https://pubmed.ncbi.nlm.nih.gov/32547189/). The [erratum for reference 13](https://doi.org/10.1016/S1470-2045(19)30589-3) and [name correction for reference 33](https://pmc.ncbi.nlm.nih.gov/articles/PMC7132089/) are separate. Index coverage can change.

## Coverage and replay

The [39 checks](checks.csv) extend 60 previous comparisons in [landmark](../../2026-12-16-emc-systematic/landmark/README.md), [pairs](../../2026-12-16-emc-systematic/pairs/README.md), [apatinib](../../2026-12-16-emc-survival/apatinib/README.md), [curves](../../2026-12-16-emc-survival/curves/README.md) and [model](../../2026-12-16-emc-diagnosis/model/README.md). These overlap by issue. [Coverage](coverage.csv) maps the sections, three tables, eight figures, appendix and linked evidence. Public report coverage is complete at the AI stage. Several results await clarification. Independent human verification is pending.

Run `python -B check.py` here to validate the tables and calculations. To repeat the source checks, save the successful downloads under the names in [sources.json](sources.json), then run `python -B check.py /path/to/raw` with python-docx, Pillow, NumPy and Poppler pdfimages. The two [archived](https://web.archive.org/web/20220616050509id_/https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) appendix files agree byte for byte. Failed retrievals are recorded. Full text and patient records are excluded from this packet.

PDF pages 5–7 supply the three plots. For Figure 1 the replay samples 33 bar centers, x = 541 + 120i for i from zero to 32, with zero at y = 1887.5 and 18.5 pixels per percentage point. The closest qualifying bar extends about half a percentage point beyond the threshold. Figures 2 and 3 span x = 436.5 to 4429 over 42 and 48 months respectively. The program tests vertical strokes adjoining the initial plateau, allowing for line thickness. These measurements complement visual review. They cannot establish underlying dates.

**Next human check.** Read Methods, Table 2 and the original early steps in Figures 2–3 together to evaluate death censoring and the follow-up estimator. Then compare the Toxicity paragraph and Appendix Table 1 coding against the response definitions and dates. Resolving those questions would directly affect which EMC durations and safety statements can be quoted.
