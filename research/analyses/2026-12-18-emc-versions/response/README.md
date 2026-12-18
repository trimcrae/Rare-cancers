---
id: DOC-EMC-RESP34-20261218
title: Which survival figures can be traced to a clinical series?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Verify the waist example and survival denominators and test alternative explanations for treatment findings.
scope: Four clinical reports, including three with only indexed or preview text. AI review only.
audience: [external reviewers, maintainers]
---

# Which survival figures can be traced to a clinical series?

The [shoulder report](https://doi.org/10.7860/jcdr/2021/47753.15319) gives 65–85% at ten years and 58% at fifteen years without a citation on those sentences. The preceding reference [repeats both estimates](https://pmc.ncbi.nlm.nih.gov/articles/PMC5011171/) and cites [a treatment report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) and [a fatal case](https://pubmed.ncbi.nlm.nih.gov/21547635/) after its metastasis statement. **Use 65% at ten years and 58% at fifteen years for the Drilon series.** The treatment report points to [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) for the fifteen-year value. The methods give wide excision as time zero. Median follow-up from diagnosis was only 3.6 years. The published curve cannot give this individual patient's prognosis.

The upper endpoint remains unverified. [Another cited paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) gives the range in its introduction to the cohort data and cites Drilon and [Patel](https://pubmed.ncbi.nlm.nih.gov/7900708/). In Patel's eleven, no standard unweighted Kaplan–Meier estimate rounds directly to 85% at the nearest percent. The nearest possible values on either side are 83.33% and 85.71%. Patel's full text was unavailable. This test leaves room for coarse rounding or an indirect literature estimate.

The review's Table 3 gives counts without the event and censoring times needed to reproduce a ten-year rate. [Ogura](https://pubmed.ncbi.nlm.nih.gov/22678528/) reports 84% overall and [Kawaguchi](https://pubmed.ncbi.nlm.nih.gov/12599237/) 88%. [Bishop](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) reports 85% disease-specific survival alongside 66% overall survival at ten years in localized disease. That later study cannot explain the earlier wording. The upper value is unsafe as an exact overall survival ceiling. Reopen attribution if a direct source for the 85% appears. This uncertainty adds no confirmed error.

## The waist reference

[Narhire and colleagues, pp 118–120](https://statperson.com/Journal/ScienceAndTechnology/Article/Volume12Issue1/12_1_30.pdf) confirm a right waist mass in a 40-year-old woman. The [issue index](https://statperson.com/Journal/ScienceAndTechnology/Volume12Issue1.php) gives the full title beginning “Diagnostic role of fine needle aspiration cytology”. This is an incidental untracked clinical lead for the coordinator. The report describes histologic confirmation without a molecular result. No independent eligibility decision here.

This resolves the missing site example in [cases32-35](../../2026-12-18-emc-followup/cases/checks.csv). Retain that packet's full text, images and secondary checks, including the reversed limb proportions and size threshold. Local recurrence timing and microscopic clearance remain unknown. See also [lungcase-11–13](../../2026-12-17-emc-completion/lungcase/checks.csv) and [eleven-23](../../2026-12-16-emc-diagnosis/eleven/checks.csv).

## Three partial reviews

* [Sunitinib abstract 11059](https://api.openalex.org/works/doi:10.1200/JCO.2016.34.15_suppl.11059) updates the [earlier ten cases](https://pubmed.ncbi.nlm.nih.gov/24703573/). Six of eleven had partial responses. Only six profiles were compared. [Later profiling](https://pmc.ncbi.nlm.nih.gov/articles/PMC6766969/) separates tumors by partner without a response field in Table 1. See [markers-01–03](../../2026-12-17-emc-intervals/markers/checks.csv) and the [accession notice](../../2026-12-17-emc-eribulin/cranium/checks.csv). Obtain the journal rendering, attachments, sample key and first-event table before inferring a predictive marker or reconstructing median progression-free survival. Retain [meeting27-12–15 and linked reviews](../../2026-12-18-emc-eligibility/meeting/README.md). Two indexed citations lead to [drug-29–30](../../2026-12-17-emc-intervals/drug/checks.csv) and [GEIS](https://pubmed.ncbi.nlm.nih.gov/34340159/), whose passage remains unavailable.
* The [November preview, entry 2159](https://www.jclinmedcasereports.com/published-case-reports103.html) adds background to the [thoracic wall abstract](https://api.crossref.org/works/10.52768/2379-1039/2159). [Kapoor, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4110079/) supports possible late spread. The institution's [other response report](https://www.iris.unicampus.it/handle/20.500.12610/75823) concerns recurrent shoulder disease. See [interval-12 onward](../../2026-12-17-emc-panels/interval/checks.csv). Neither comparison fills gaps in the [previous review](../../2026-12-18-emc-focus/response/README.md). Recover the full text, regimen, pathology, margins, observation time and references before attributing benefit to hyperthermia.
* [Brown](https://pubmed.ncbi.nlm.nih.gov/35144048/) reports five-year overall survival of 76.5% in 270 registry cases. Adjusted results do not establish a benefit specific to wide excision. The [localized radiation analysis](https://pubmed.ncbi.nlm.nih.gov/27819877/) emphasizes cancer-specific survival in overlapping SEER years. Avoid pooling. Obtain Brown's full article, attachments, histology coding, exclusions, curves and models. Verify site percentages before extending [maxgraft-19](../../2026-12-16-emc-combination/maxgraft/checks.csv).

## Evidence limits

Targeted archive, author institution, journal, DOI and indexed source checks on 18 December 2026. No linked updates returned for Brown or the shoulder report via Crossref. Reused prior notice checks for the other two. Unlinked notices remain possible. Zero status denotes a failed transfer. Access failures and retained originals are documented in [receipts](sources.json). Run `python check.py` offline or supply the raw directory for hash and source checks with PyMuPDF and Beautiful Soup. Human review remains pending. No standalone correction or treatment recommendation follows.
