---
id: DOC-EMC-HAN-CITATIONS
title: What the Han citation trail adds to historical EMC treatment evidence
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test for longer follow-up and examine the older response reports cited alongside Han.
scope: Han, Shao and linked treatment and survival claims, with complete accounting of the 16-person McGrory series.
audience: [external reviewers, maintainers]
---

# What happened to the patients who had lung metastases at diagnosis?

**The recovered 2001 paper describes one remission among three people who started with lung metastases.** All three received chemotherapy and surgery to the primary tumor. The study does not give paired measurements of the lung tumors. Two descriptions of the six chemotherapy recipients disagree on survival, so matching a particular drug response to the person in remission would be unsafe.

## What the full paper adds

[McGrory et al., original](https://doi.org/10.1097/00003086-200101000-00025) · [archived journal text](https://web.archive.org/web/20231205072048/https://journals.lww.com/clinorthop/fulltext/2001/01000/extraskeletal_myxoid_chondrosarcoma.25.aspx) · [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/11153986/)

The [earlier check](../../2026-12-13-emc-lung-outcomes/history/README.md) lacked this text. The publisher archive includes methods, results, figure captions and discussion. We used the text, without reading values from curves. The authors reviewed pathology in 16 consecutive patients treated in 1970–94. The report does not establish molecular confirmation for each person.

Read Results under Staging, Treatment, Outcome and Stage III together. All three initially metastatic cases had pulmonary disease. One underwent debulking of the primary tumor and two had delayed primary surgery. At last follow-up one was in complete remission, one was living with metastases and one had died of disease nine months after diagnosis. The other 13 initially had localized disease. Six developed metastases later, without a breakdown by site. The following counts reconstruct the prose under a common follow-up cutoff.

| At diagnosis | Total | Alive without disease | Alive with disease | Died of disease | Received systemic chemotherapy | Deaths among recipients by stage |
|---|---:|---:|---:|---:|---:|---:|
| Localized | 13 | 7 | 2 | 4 | 3 | 3 |
| Pulmonary metastases | 3 | 1 | 1 | 1 | 3 | 1 |
| Total | 16 | 8 | 3 | 5 | 6 | 4 |

The paragraph beginning “Among the 13” covers all 13 despite its narrower stage subheading. Five remained disease free and two with local recurrences alone were alive without disease. Two declined further treatment and lived with disease. Of the four who died, one refused systemic chemotherapy and three received it. The overall totals agree with Outcome.

**Response to Chemotherapy** describes four nonresponders who died, one partial responder who relapsed and died, and one complete responder free of disease six years after metastases. That implies five deaths among six treated people. The stage account gives four. A different follow-up date, treatment classification or wording could explain the gap. The paper does not resolve it. Keep both descriptions. Do not allocate the six-year observation to the pulmonary subgroup or count a lung-specific chemotherapy response. No paired pretreatment lung growth, chemotherapy regimen or standardized response criterion was identified for these cases.

## Two citation issues uncovered while tracing Han

1. [Remiszewski et al. 2025, PDF p. 13](https://link.springer.com/content/pdf/10.1007/s00432-025-06316-5.pdf) calls survival after metastasis approximately **45 months median**. McGrory calls it the **mean** in the abstract, Outcome and Discussion. The mean and the point when estimated survival reaches 50% can differ. No separate median is reported in the recovered prose. The authors mention Kaplan–Meier methods without enough detail to reconstruct how they calculated this mean. The nearby 43% and 14% event-free estimates concern 13 initially localized cases. Outcome and the Figure 2 caption also restrict the 87% and 63% survival estimates to initially localized patients. None estimates survival specifically from lung spread.
2. [Stacchiotti et al. 2013, PDF pp. 4 and 6](https://link.springer.com/content/pdf/10.1186/2045-3329-3-16.pdf) correctly cites McGrory as reference 13 for two responses and Han as 19. The next lines cite 11 and 13 for no objective responses, then 13 for the 1995 MD Anderson report. **Reference 12** matches [Patel 1995](https://pubmed.ncbi.nlm.nih.gov/7900708/), with ten chemotherapy recipients and no objective response. Reference 11 is [Drilon](https://pubmed.ncbi.nlm.nih.gov/18951519/). The same paragraph cites 12 for Ogura. **Reference 15** matches [Ogura](https://pubmed.ncbi.nlm.nih.gov/22678528/), whose abstract gives 23 patients, 22 primary surgeries and four ifosfamide-based treatments without objective response. The 2013 wording gives 22 for the series. [Stacchiotti 2012, PDF pp. 4 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) separately links MD Anderson to Patel (23), McGrory (21), Drilon (20) and Han (24). These are local citation issues. They do not alter the 2013 cohort itself.

## Did the adolescent have a later report?

[Han 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) describes local MRI clearance near the tailbone after prior excision, biopsy and four chemotherapy cycles. Treatment gives six months of remission and the abstract says more than six. The 2025 review on p. 14 repeats the latter and specifies a daily ifosfamide amount where the original states an amount and a three-day infusion without explicitly saying whether that amount applied each day. Preserve the uncertainty. This is neither a new observation nor a basis for treatment instructions.

[Shao 2016](https://pubmed.ncbi.nlm.nih.gov/27402218/) has Han at position 22 of 58 in its Crossref reference list. That link establishes awareness of the report. The bylines and affiliations differ, although referral could connect institutions. No explicit link to the adolescent, longer observation or lung endpoint was identified here. Do not combine or count the cases as independent.

## Search limits and verification

The [plan](plan.txt) targeted Han. The historical discrepancies arose in the linked papers and are exploratory. Four PubMed searches combined disease or gene terms with team names, affiliations or anatomic site, plus a broader team and hospital sarcoma search. They returned 4, 17, 14 and 19 records respectively, 51 distinct. Titles and selected abstracts cannot exclude unindexed or unnamed overlap. Semantic Scholar returned 13 citation candidates, including all ten OpenCitations and six PubMed links. Seven had relevant text available here or in the [prior pediatric check](../../2026-12-14-emc-pediatric/report/README.md). For Paioli, pazopanib, Batsis, Saraggi, Shao and the plantar case, only metadata, references or abstracts were used in this branch. Crossmark marked the 2025 review current and lacked 2013 status. This was an AI-assisted review without independent human verification.

Run `python -B check.py` for offline counting and reference consistency. [Receipts](sources.json) record URLs, timestamps, hashes, query IDs and extractions. Save successful downloads by receipt key in a directory and run `python -B check.py DIRECTORY` with lxml and PyMuPDF to compare bytes and selected source passages. Live metadata and HTML can change. The original saved bytes passed this test.

**Next step.** Have a second reader check the archived stage and chemotherapy paragraphs together against the journal version before proposing a correction. The useful missing information is a common follow-up date and treatment-by-status breakdown for all six recipients, with separate lung assessments where available.
