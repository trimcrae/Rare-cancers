---
id: DOC-EMC-SABR-PETROV
title: A delivered course of radiation for lung metastases in an immune monitoring study
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Determine which patient outcomes can be recovered from the Petrov radiation report.
scope: The clinical article, four supplements, related reports and relevance to a systematic review.
audience: [external reviewers, maintainers]
---

# One patient with EMC received targeted radiation to the lung

**Treatment was delivered. The public report does not say whether the lung tumor shrank, remained controlled or caused symptoms.** [Novikov et al., 2023, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10073839/) lists one patient with extraskeletal myxoid chondrosarcoma (EMC) under the irradiated lung column. The study followed people having stereotactic ablative radiotherapy (SABR) at the Petrov center from September 2018 to July 2021. This was a prospective observational study of immune changes around treatment.

## What was measured

- [Journal PDF, p. 24](https://pmc-oa-opendata.s3.amazonaws.com/PMC10073839.1/PMC10073839.1.pdf) and XML agree. [All diagnosis rows](sites.csv) sum to 46 treated people, 29 in the liver group and 17 in the lung group. Of those 17, two had leiomyosarcoma and one had EMC. The zero in the liver column describes which site was irradiated. It cannot establish that the person never had liver disease.
- Methods require a morphological diagnosis. No individual fusion test, baseline lung growth rate, number of lesions, specific treatment schedule or bone status is linked to the EMC row. The study's limit of fewer than four lesions and its restrictions on systemic treatment describe eligibility. They do not establish the individual's full clinical course.
- The four supplementary tables summarize blood measurements [overall](https://pmc-oa-opendata.s3.amazonaws.com/PMC10073839.1/roj-2022-00521-suppl1.pdf), [by dose group](https://pmc-oa-opendata.s3.amazonaws.com/PMC10073839.1/roj-2022-00521-suppl2.pdf), [by number of lesions](https://pmc-oa-opendata.s3.amazonaws.com/PMC10073839.1/roj-2022-00521-suppl3.pdf) and [by treated organ](https://pmc-oa-opendata.s3.amazonaws.com/PMC10073839.1/roj-2022-00521-suppl4.pdf). All 18 lung rows in S4 show 17 observations, covering six measures at baseline and 3–4 and 6–8 weeks after treatment. That is consistent with complete group reporting. No individual changes, imaging response, duration of local control, survival or patient-specific adverse events can be extracted. Missing toxicity data do not show absence of toxicity.

## What a review should count

[Kretzschmar et al., Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) included English original studies published before 13 May 2025. Novikov falls within the date window. Its abstract lacks even the word “sarcoma,” so the review's stated abstract filter could miss this EMC treatment. But the review also requires an explicit sarcoma subgroup result for treatment efficacy or toxicity in mixed-cancer studies. A count of people irradiated and organ-level immune summaries fail that requirement. **Keep this example for treatment retrieval. Do not classify it as a missed eligible efficacy paper.** The [protocol](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc4.pdf) identifies clinical endpoints. The [supplementary study table](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx) covers only 53 of 58 studies, so absence there alone would be insufficient.

## Follow-up and limits

Three PubMed searches for authors and the institution yielded only the original report and KEYNOTE-867 on primary lung cancer. Three ClinicalTrials.gov searches returned [13 distinct records](trials.csv). The closest sarcoma record, [NCT04330456](https://clinicaltrials.gov/study/NCT04330456), describes preoperative radiation, surgery and postoperative treatment. It supplies no explicit linkage to this lung case. The institution's local ethics protocol number 13 does not establish trial registration.

Citation searches via Semantic Scholar, Europe PMC and OpenCitations led to [eight distinct citing DOIs](citing.csv), all verified against Crossref reference lists. [Zozulya et al., 2025, PDF p. 19](https://www.siboncoj.ru/jour/article/download/3854/1394) share investigators and report treatment outcomes. Their 20 participants comprised 11 with non-small cell lung cancer, three with small cell lung cancer, three with melanoma and three with colorectal cancer. No participant was identified as EMC. Crossref's update query returned zero. These were metadata searches with targeted full-text review. Additional Russian-language title searches were limited and one English Crossref query was rate limited. Reopen for a Petrov cohort linking this period and treatment to sarcoma-specific clinical follow-up.

[Plan](plan.txt) · [Queries, dates, hashes and failures](sources.json). Run `python -B check.py` offline. Pass a folder of responses named by receipt key for source verification using lxml and Poppler's pdftotext. AI checks only, pending independent human review.
