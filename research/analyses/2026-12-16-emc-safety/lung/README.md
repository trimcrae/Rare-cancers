---
id: DOC-EMC-SAFETY-LUNG-20261216
title: Which lung surgery claims transfer to EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check the EMC surgical hypothesis, its clinical context and what later papers repeated.
scope: Diagnosis rank 318, its eight source cohorts and selected linked public reports.
audience: [external reviewers, maintainers]
---

# A documented operation and a much broader hypothesis

The [2009 case report](https://pubmed.ncbi.nlm.nih.gov/19309044/) describes one patient with EMC who had about 20 lung nodules removed a month after an operation for the primary tumor. The authors report no evidence of disease at two postoperative years. The [2025 EMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) preserves that sequence. The original abstract gives histologic support and discusses a gene fusion in general terms. It does not report a fusion test result for this patient. Full case text remains unavailable here.

The [Stamenovic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8107546/) on page 2656 suggests EMC as one of four **possible** diagnoses among patients with 30 or more lung metastases removed. The authors acknowledge the missing attribution. This is a hypothesis. The review required English reports after 1 January 2010 with overall survival and at least 25 people undergoing primary metastasectomy for soft tissue sarcoma. The 2009 case fails both date and size requirements. Table 4 reaches 40, 34 and 52 lesions across three series. [Chudgar's Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5521256/) allow imaging counts when disease proved unresectable or staged bilateral surgery stopped early. A maximum alone cannot prove every lesion was excised. No patient in that high-count group can be assigned EMC from the evidence checked.

## Check the rationale against information available before submission

The suggestion for surgery rests partly on presumed drug insensitivity and a lack of targeted options. The review was received in April 2020. Already published EMC reports included the following observations.

* [Anthracycline regimens in 2013](https://pubmed.ncbi.nlm.nih.gov/24345066/) produced four reported partial responses in ten evaluable patients of eleven treated. This check concerns response alone. It does not resolve time to progression or censoring at surgery.
* [Sunitinib in 2014](https://pubmed.ncbi.nlm.nih.gov/24703573/) had six reported partial responses among ten, with two stable and two progressing. Keep the [earlier two cases](https://pubmed.ncbi.nlm.nih.gov/23058004/) separate to avoid possible duplication.
* [Pazopanib in 2019](https://pubmed.ncbi.nlm.nih.gov/31331701/) had four objective responses among 22 evaluable patients, with 23 meeting the modified analysis criteria and 26 treated. A [published correction](https://pubmed.ncbi.nlm.nih.gov/31579002/) exists. Its scope remains subject to the [notice audit](../../2026-12-16-emc-systematic/notices/README.md).

These reports document activity. A narrower reading could refer to the absence of an approved treatment directed specifically at an EMC target. The data above establish neither regulatory status nor comparative effectiveness against surgery. Responses are whole-patient assessments. Keep them separate from measured change in lung lesions.

The two citations next to this claim need original-edition checks. [Reference 23](https://pubmed.ncbi.nlm.nih.gov/19808770/) covers adjuvant therapy in high-risk sarcoma. Only its abstract was checked. For [reference 24](https://pubmed.ncbi.nlm.nih.gov/19817028/), the [linked archive](https://pmc.ncbi.nlm.nih.gov/articles/PMC5788173/) has a 2005 citation over text including a December 2008 FDA action and 2009 incidence estimates. Its 24 author surnames match the [2010 publication](https://pubmed.ncbi.nlm.nih.gov/20581298/) in order. Seventeen distinct internal page references span 632–674, within that issue's 630–674. Treat this as an archive version problem pending comparison with the two journal originals. The evidence cannot identify which copy the surgical reviewers used.

## What traveled into later reviews

The [earlier count audit](../../2026-12-15-emc-bone/vienna/README.md) found 940 surgical entries within 1,004 reported participants across eight studies. [Nevala](https://pubmed.ncbi.nlm.nih.gov/31134646/) explicitly identifies 56 unoperated patients. Even granting surgery to all eight unaccounted for in [Predina](https://pubmed.ncbi.nlm.nih.gov/21750417/), at most 948 could have had surgery. These are report totals with possible overlap.

* The [2026 uterine sarcoma review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13296568/) at reference 58 on page 14 says more than a thousand underwent surgery. This repeats the 2021 Results error. Keep the two appearances linked to one root. Its other use of reference 58 extends the discussion to liver surgery, outside the cited pulmonary review's selection criteria.
* The 2025 EMC review cites the same DOI as Stamenovic 2020 in its surgery paragraph on PDF page 9. The journal issue is 2021. It describes roughly 50% five-year survival in **sarcoma series** and does not repeat the inflated count there. Two series reach this level. Predina reports 52%. [Lee](https://pmc.ncbi.nlm.nih.gov/articles/PMC5147470/) reports 58.4% in synovial sarcoma, with only five thoracoscopic operations in 51. Treat these as selected series. Survival after thoracoscopy in EMC and the benefit of operating cannot be calculated from them.

## Checks in the underlying mixed or other sarcoma reports

These contextual checks stay outside the EMC error count.

* [Chudgar](https://pmc.ncbi.nlm.nih.gov/articles/PMC5521256/) describes roughly one in ten resections as complete in each approach group while Table 1 records 490 of 539 as complete overall. If both percentages use those patient groups and ordinary rounding, only 37 of 383 open and 12 of 156 minimally invasive cases can fit the **incomplete** total of 49. The implied complete proportions would be 90.3% and 92.3%. Obtain the actual cross-tabulation before substituting either. The accepted manuscript was accessible. Publisher text and supplement attempts did not supply confirmation. The subsequent review also switches denominators within a recurrence cell. See rows 13–15.
* [Lee Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5147470/) allows an operation count cross-check. Five people reached a third operation and two reached a fourth. The one death after the fourth is described as intraoperative in the abstract and on postoperative day one in Results. A separate early progression discrepancy reappears in Stamenovic Table 4. Rows 16–21 preserve both accounts.
* [Sardenberg Figure 1 on page 873](https://pmc.ncbi.nlm.nih.gov/articles/PMC2954738/) helps decide between 34.7% at 90 months in the abstract and 34.7% at five years in Results and Discussion. Both could hold with no intervening deaths. The curve drops, supporting the five-year reading. Median survival near 37 months also agrees. Methods mention tumor-related deaths and multiple time origins. Eighteen people were lost to follow-up. Exact event times, risk sets and all-cause mortality cannot be reconstructed.

## Replay and independent review

Run `python check.py` here for offline arithmetic or `python check.py /path/to/raw` with lxml, NumPy and PyMuPDF for digest checks, text anchors, citation flags and figure remeasurement. [Receipts](sources.json) identify the public URLs, archive keys, failed requests and article links by PMID. [Study rows](cohorts.csv) transcribe Tables 2 and 4 with blank five-year cells for missing or shorter follow-up. The Nevala split uses complete and incomplete surgery in adjacent columns. All eight abstracts were checked for surgery counts. Full primary texts checked here among the eight were Lee, Chudgar and Sardenberg.

The figure check uses the first embedded image on PDF page 3. The horizontal plot borders at rows 107–108 and 970–971 give 100% and 0%. Columns 176–177 and 1302–1304 span 0–140 months. Retain pixels whose green channel exceeds each other channel by more than 30. Within three columns either side of 60 and 90 months the respective vertical spans are 29.7–34.7% and 18.3–22.0%. These readings include steps near the month of interest. They are approximate graphical ranges without statistical uncertainty estimates.

[Citation trace](passages.csv) begins with 46 Semantic Scholar and 35 OpenCitations results, yielding 47 nonempty distinct DOI strings and 35 retrieved PubMed records via identifier lookup and direct PMIDs. Among 24 PMC identifiers, 23 supplied article XML. The check scans explicitly linked references and two body patterns for EMC and the disputed count. Citation ranges, spelling variants and unavailable articles can conceal further instances. Explicit links alone do not demonstrate repetition. Targeted Crossref update lookups are recorded in the receipts. A negative lookup cannot exclude a correction.

AI-assisted checks only. Independent reviewers should first compare the exact review and citing paragraphs, then obtain the original 2005 guideline and the published Chudgar resection counts by technique. Check the time axis and event definition in Sardenberg and adjudicate Lee's operative death and progression threshold before using those examples. No estimate of surgical effectiveness or error prevalence follows from this selected trace.
