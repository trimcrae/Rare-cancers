---
id: DOC-EMC-CHINA-COMPANIONS
title: A lung timeline and a recurrence discrepancy in two papers citing Shao
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test candidate links to a Chinese clinical series and separate site-specific events from aggregate summaries.
scope: Targeted author and regional searches, including two reports citing the 40-case series.
audience: [external reviewers, maintainers]
---

# What the regional and author searches add

**No verified companion linked the adolescent in [Shao et al.](https://pubmed.ncbi.nlm.nih.gov/27402218/) to a tumor site, particular test or outcome.** Two papers citing this study contain important clinical details of their own. Neither identifies an adolescent from Shao's series.

## The lungs and the other sites changed at different times

[Zou et al., Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11285543.1/fmmed-03-1152550-g002.jpg) records the course of a 57-year-old man with extraskeletal myxoid chondrosarcoma (EMC). The [full report, PDF pp. 2–3 and 10](https://pmc-oa-opendata.s3.amazonaws.com/PMC11285543.1/PMC11285543.1.pdf) describes a Pittsburgh tissue collection. The authors report EWSR1 to NR4A3 fusion in all three tumor samples from one person, including a lung metastasis. The team search also returns work outside China.

| Years since diagnosis | Lung | Other sites |
|---|---|---|
| 0 to 0.45 | No lung event plotted | Thigh diagnosis, removal and radiation |
| 1.11 | Thoracoscopic nodule removal | |
| 1.36 | Stabilization | |
| 2.21 | Slight progression | Thigh recurrence noted |
| 2.70 | Stabilization | Thigh recurrence noted again and a new lower abdominal nodule |
| 2.81 | No lung event plotted | Retroperitoneal nodule removal and iliac node dissection |

The [transcription](timeline.csv) places slight lung progression 1.10 years after lung surgery and 0.85 years after the first stabilization label. The second stabilization label is 0.49 years later, when disease elsewhere was evident. These are differences between graph labels. The graph supplies neither scan dates nor a measured growth rate, formal response or uninterrupted duration of control. The Discussion mentions recurrence at 2.7 years, but the chart already notes it at 2.21. Count no second local event from the repeated description. No systemic therapy could be linked to the changes. The [three supplementary spreadsheets](https://pmc.ncbi.nlm.nih.gov/articles/PMC11285543/#SM1) concern genomic findings. Keep clinical timing separate from the authors' interpretation of tumor evolution.

## Conflicting recurrence windows in a 13-person report

[Zhang et al., PDF pp. 2–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC6011095.1/PMC6011095.1.pdf) describe an imaging series from two hospitals. The paper cites Shao for imaging features. [Table 1](measurements.csv) lists only adults aged 28–65.

- **Results, section 3.5, p. 4.** Nine of 13 had follow-up of 10–33 months. Four had a recurrence at the primary site within 5–19 months and one had a further recurrence. One person died due to lung metastases. The person cannot be linked to a table row or assigned a recurrence history.
- **Discussion, p. 6.** Four local recurrences are placed within 2–4 years after surgery. Taken as intervals from the same operation, 5–19 and 24–48 months do not overlap. The latter window extends beyond the reported follow-up range. Different operations or starting points could matter. Neither the underlying times nor a correction can be inferred.
- **Table 1, p. 3.** The 13 ages sum to 597, giving 45.9 years versus 41.9 in the text. Age at onset and age at imaging could differ. Taking the larger of the two dimensions in each row gives a mean of 5.74 cm, range 1.5–12. Results report 5.3 cm, range 1.5–12. Discussion gives 5.5 cm, range 1.5–8.9. Row 12 shows 12 × 10 cm. The imaging plane and any alternative denominator need clarification.
- **Survival cited on p. 6.** The statement of 100% at five and approximately 70% at ten years cites references 18–19. [Kawaguchi et al., abstract](https://pubmed.ncbi.nlm.nih.gov/12599237/) give overall survival of 100% and 88% for a 42-case study. [Reference 19](https://pubmed.ncbi.nlm.nih.gov/25564577/) is a pulmonary artery case, with no cohort estimates in its abstract. The [117-case abstract](https://pubmed.ncbi.nlm.nih.gov/10366145/) gives 90% and 70%. The origin of the combination is unresolved. None of these abstract checks supports using 100% and 70% for patients after lung spread.

## Which groups could overlap?

- [Guo et al.](https://pubmed.ncbi.nlm.nih.gov/24183859/) report 24 sinonasal cases in 1994–2011 and [Li et al.](https://pubmed.ncbi.nlm.nih.gov/31954383/) report 47 in 1994–2018. Both are from Fudan's Eye, Ear, Nose and Throat Hospital, with minimum age seven months, one person without definitive surgery and 15 external operations each. The studies could overlap. One case in Guo and two in Li were called myxoid chondrosarcoma. This label alone cannot establish extraskeletal disease. Neither can be assigned to the Fudan Cancer Center series. Li's Methods specify disease-specific survival and Results label 84.7% overall survival in both languages. Do not treat these as the same endpoint.
- [Huang](https://pubmed.ncbi.nlm.nih.gov/26791550/) describes seven patients aged 21–50 in Fuzhou, despite “Nanjing Military Command” in the hospital name. [Xu](https://pubmed.ncbi.nlm.nih.gov/24713246/) describes five aged 38–63 in Xi'an. These ages at reporting supply no adolescent match. Referral overlap is unknown.
- [Qin et al., 2026, Chinese and English abstracts](https://pubmed.ncbi.nlm.nih.gov/41644428/) count 13 cases from Beijing Jishuitan and three from Luoyang. Of 16, 15 had NR4A3 rearrangement detected. Of 14 followed, seven had local recurrence and two distant spread. At least one of the two with distant spread must be in the 15 if these are distinct people in the stated cohort. Between zero and two could have both outcomes. The sites of spread are unknown. The Chinese abstract adds a detail about case 13 having both EWSR1 and NR4A3 breaks, with no linked clinical outcome. Possible overlap with [earlier Jishuitan tissue](https://pubmed.ncbi.nlm.nih.gov/38678326/) remains unresolved.

## Audit and limitations

The [four PubMed searches](sources.json) on 14 December 2026 returned 37, 15, 19 and 54 records for author or affiliation keywords, Chinese language, narrower author variants and geographic terms respectively. The [104 distinct records](scan.csv) were screened for potential companion reports. Eight had at least two exact forename and surname matches to Shao's authors. Seven concerned other diagnoses. Of five with Fudan, Jiangsu, Zhenjiang or Nanjing affiliation text and chondrosarcoma in title or abstract, two were the sinonasal series, one Shao and the others [acinic cell carcinoma](https://pubmed.ncbi.nlm.nih.gov/34873305/) and [intracranial tumors](https://pubmed.ncbi.nlm.nih.gov/40668466/). No shared patient was verified. The scan includes 39 accessible version-one XML files among 46 PMC links. Additional terms were inspected in body paragraphs for these files. This was a companion search with targeted clinical follow-up, not complete clinical adjudication of all 104. Missing and variant author names, regional referrals, untranslated work and mixed cohorts remain gaps. The Chinese-language web searches returned loading pages, errors or irrelevant records. Full original Chinese tables remain pending.

Run `python -B check.py` for offline arithmetic and `python -B check.py DIRECTORY` with PyMuPDF to check source hashes, tables, PDF text and search inputs using the receipt keys as filenames. The hash of the figure identifies the image, without validating its transcription. The visual and textual checks are AI-assisted. Seek human comparison of Zhang pp. 4 and 6 and the underlying Chinese case tables before citing timing or making an editorial request.
