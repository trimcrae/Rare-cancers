---
id: DOC-EMC-KAPOOR-MRI
title: What does seven months mean in an EMC imaging cohort?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether external imaging series link primary MRI enhancement to later detection of lung metastases.
scope: Case reconstruction and exploratory checks of timing, site and scan measurements in Kapoor et al., with a targeted search for other cohorts.
audience: [external reviewers, maintainers]
---

# What does seven months mean in an EMC imaging cohort?

**Seven months is the median of the 12 reported intervals to metastasis anywhere.** Applying it to how long patients typically have before lung spread would be misleading. Five entries are zero. The seven positive intervals have a median of 40 months. This second number also cannot guide an individual patient's surveillance. It only describes the people with a recorded positive time in this selected hospital series.

The [Toronto study](https://pubmed.ncbi.nlm.nih.gov/41074947/) found an association between solid enhancement of the primary tumor on MRI (over 80%) and metastatic disease. Our [question](plan.txt) was whether a separate clinical series could test that finding specifically for **new lung disease after surgery**. We found no usable comparison in the sources checked below. The audit of the earlier imaging paper arose during this search.

## Reconstructing the 13 cases

[Kapoor et al., 2014](https://doi.org/10.2478/raon-2014-0005) reviewed cases seen from August 1995 to December 2011. See the [journal PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC4110079.1/PMC4110079.1.pdf), pp. 236–240, [article text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4110079/) and [case rows](kapoor.csv). Table 1 measures months from diagnosis. The Results on p. 238 use initial presentation as the starting point and describe seven months as the average. These starting points could differ.

| Table 1 interval to metastases | Case numbers | Observations |
|---|---|---|
| Zero months | 4, 6, 7, 8, 11 | Exact dates and first site unavailable |
| Positive, sorted by interval | 12, 5, 1, 2, 3, 13, 9 | 4, 10, 25, 40, 50, 50, 93 months |
| Blank | 10 | No interval assigned |

- The 12 intervals sum to 272 months. The arithmetic mean is 22.67 months. The middle two are 4 and 10. Even the maximum of 93 alone exceeds the total possible for 12 nonnegative intervals averaging seven months rounded to the nearest whole month. The local recurrence mean of 52.3 reproduces from 81, 4 and 72. “Average” could refer to the median. Clarify the intended statistic and starting point before alleging an error.
- All 12 metastatic patients had lung involvement at some point. Table 2 groups pleural and parenchymal disease. Two people who did not have surgery explicitly had pulmonary disease at presentation (p. 240). Matching those two to specific rows, assuming all five zeros were pulmonary at presentation, or treating each positive time as the first lung scan showing disease goes beyond the report. Staging schedules varied. Biopsy confirmed at least one metastatic site per patient, without confirming every lesion.
- Four patients had primary MRI. All four had peripheral/septal enhancement (pp. 237, 240). The paper gives no percentage of tumor enhancing. Figure 1A–E links a primary MRI to multiple lung metastases. Case 7 is a strong inferred match by unique age 64, absent PET uptake and 81-month survival (Tables 1 and 4 and p. 239). Its interval was zero. The other three MRI recipients remain unidentified. Across all 220 choices of three from the remaining 12, zero to three of the four could have positive intervals and three to four could ever have lung disease. These are conditional possibilities using only those constraints. They give no probability or evidence of a prognostic effect.

## Two further checks on the scan tables

**Site.** Table 2 on p. 239 counts one person with mediastinal lymph node disease. Table 3 on p. 240 lists measurements under that heading for three distinct patients (5, 7, 11). Both the PDF and XML have that pattern. The table heading, counting rule or underlying site coding needs clarification. Retain both versions. A measurement table can omit involved sites. For example, there are two bone measurements versus three people with bone involvement. A lung measurement is available for eleven of the twelve metastatic cases. The footnote mentions a patient with lesions too small to measure.

**Measurement.** The Results on p. 239 give a median of 31.2 Hounsfield units (HU, a CT density measure) for metastatic lesions. We tried the following sets of nonblank Table 3 cells.

| Included cells | Number | Median HU |
|---|---:|---:|
| Lung column alone | 11 | 20.3 |
| All distant sites | 21 | 29.4 |
| Distant sites plus local recurrence | 24 | 32.3 |
| Every site including primary tumors | 26 | 31.2 |

All three sets containing every distant site share the reported range 8.2–82.9. The last row reproduces the median but cannot establish the calculation used. Some cells average several lesions. Patients contribute uneven numbers of cells. The authors flag artifact affecting one recurrence measurement. For multiple studies they selected the scan with the largest burden. These measurements cannot stand in for pretreatment MRI enhancement or serial response.

## Other evidence and limitations

- [Zhang 2018, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6011095/) gives case-level MRI patterns. Eight rows have contrast readings, five with enhancing septa, two heterogeneous and one rim. One history already mentions surgery. Follow-up describes one lung-associated death without a case number or first pulmonary date. See the [prior timing audit](../../2026-12-14-emc-series/clinical/README.md).
- [Tateishi 2006](https://pubmed.ncbi.nlm.nih.gov/16220270/) describes 19 tumors, with peripheral enhancement more frequent in the EWS-CHN group. Invasion of adjacent structures and fusion status cannot substitute for distant lung events. [Kandoussi 2025](https://pubmed.ncbi.nlm.nih.gov/39256245/) describes 30 patients, 17 with preoperative imaging, 14 in the T2 summary and 28 with outcome counts. These abstracts and the [Shao preview](../../2026-12-14-emc-series/shao/README.md) do not give the needed linkage. The two Springer PDF routes returned HTML. Access to full tables remains unresolved.
- The [five-case variant series](https://pubmed.ncbi.nlm.nih.gov/41755350/) reports no distant events. [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) and [Chiusole](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) have clinical outcomes without the required paired MRI comparison. [Starostin, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10726336/) shows peripheral and septal enhancement without central enhancement in a patient whose lung disease had already led to investigation of the primary. Subsequent growth at 29 months is progression of known lung disease. See the [case timeline](../../2026-12-14-emc-interferon/origin/README.md). No cohorts were pooled or assumed independent.

[Search receipts](sources.json) give exact URLs, retrieval times, hashes and failures. Three PubMed searches used disease synonyms and imaging terms (89, 30 and 138 hits, 161 distinct). Europe PMC citing records for Kapoor, Tateishi, Kandoussi and Zhang added 26 distinct PubMed IDs. Three preprint IDs were kept separate and excluded from the PubMed analysis. The [screen](screen.csv) records membership for 187 IDs. For 71 retrieved PMC XML files a text search across body paragraphs and figure captions flagged 28 containing both “enhanc” and “lung” or “pulmonary” anywhere. This is a broad filter with targeted reading of candidate reports. It can miss tables, nonindexed reports and alternative wording. OpenAlex citation requests were rate limited. The Shao citation request timed out.

A separate [PubMed correction check](https://pubmed.ncbi.nlm.nih.gov/25177237/) returned the original record only, with no linked comments or corrections in that record. Crossref update and relation queries on its DOI returned zero. Crossmark had no status available. Corrections outside those indexes remain possible.

Run `python -B check.py` offline or `python -B check.py DIRECTORY` with lxml, PyMuPDF and the original successful downloads named by receipt key. The second mode checks hashes, searches, XML rows and selected PDF columns. These are AI-assisted checks on two representations of one paper. Human review is pending. Have a reader check pp. 238–240 against the row file before proposing any editorial query. Seek the Kandoussi imaging table or supplement for a denominator of initially lung-negative patients with preoperative contrast MRI, dated postoperative chest scans and an explicit extent of enhancement. Keep all three exploratory discrepancies outside the frozen paper counts.
