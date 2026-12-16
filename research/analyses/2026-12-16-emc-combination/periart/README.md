---
id: DOC-EMC-COMBINATION-PERIART-20261216
title: What can two EMC cases tell us about surgery after radiation?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check the entire periarticular cohort report and trace how later work counted its wound complications.
scope: Green 2015 and selected clinical comparisons in three linked mixed-sarcoma reports.
audience: [external reviewers, maintainers]
---

# Two clear margins, two missing tumor assessments

[Green and colleagues](https://doi.org/10.1186/s12957-015-0515-8) treated 17 people with soft tissue sarcomas near joints. Both cases of extraskeletal myxoid chondrosarcoma (EMC) had a 0.5 mm clear margin following radiation and surgery. **The study cannot tell us how much either EMC shrank or whether either person later developed lung metastases.**

[Both abstract screenings were uncertain](../../2026-12-16-emc-safety/screen/decisions.csv) at rank 316. The [original PDF, p. 4, Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC4369357.1/PMC4369357.1.pdf#page=4) resolves eligibility. Read rows 6 and 9, including both empty necrosis cells. One tumor was near the wrist and one near the knee. Both were staged without distant disease. No molecular confirmation is given. The six myxoid liposarcomas are a different disease.

## What happened in the whole group

- [Figure 1 on p. 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC4369357.1/PMC4369357.1.pdf#page=2) starts with 25 people discussed for treatment. Two had no operation, four received postoperative radiation and two had tumors over the shaft of the bone. The remaining 17 received 50 Gy in 25 fractions before limb-preserving surgery. Selection against some high-risk tumors and skin problems matters for wound comparisons.
- [Results and Table 1 on p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC4369357.1/PMC4369357.1.pdf#page=3) describe three wound problems. All three can be matched to other diagnoses. Two resolved within six weeks. The ankle wound following myxoid liposarcoma surgery took four months and qualified as **major** despite conservative care. A different endpoint, redness delaying surgery for one person, lacks a diagnosis label. Fifteen primary closures and two graft closures account for the initial operations.
- Eleven people had a repeat MRI before surgery. The average longest diameter fell from 7.56 to 5.24 cm. Dividing the difference by 7.56 gives 30.7%. This cannot establish any individual's response. Even the 11 people assessed for tumor necrosis could overlap the MRI group by as few as five. Table 2 confirms 10 of 11 had at least 50% necrosis. Its single positive margin was in synovial sarcoma. The margin paragraph points to the wound table by mistake.
- No local recurrence was reported. A mean follow-up of 32 months and a median of 27 can coexist. One death was described as unrelated to the cancer. One person developed pulmonary disease and another had nodal metastasis resected. The report does not assign either metastasis to a diagnosis.

## The functional scores need clarification

[Table 3, p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC4369357.1/PMC4369357.1.pdf#page=4) summarizes patients' daily functioning on the Toronto Extremity Salvage Score. Six upper and eleven lower limbs appear in Table 2. Sixteen people provided scores. Even allowing different numbers at each visit, the pooled scores and times cannot all be ordinary patient averages for the same respondents at each visit.

| Visit | Upper and lower means | Printed pooled mean | Only possible upper and lower counts for the score | Do these counts fit the mean visit times? |
|---|---|---|---|---|
| First | 86.1 and 77.2 | 80.9 | 5 and 7 | No |
| Second | 98.5 and 85.5 | 89.1 | 3 and 8 | No |

We allowed up to 0.05 point of rounding in each limb mean and in the total, including ties. With all 16 observed, neither score works. Both time columns can fit 5 upper and 11 lower respondents. Different subsets for scores and dates, weighting or transcription could explain the disagreement. The text reports 47 to 97.2 after nerve recovery, below the second upper-limb minimum of 97.5. Check whether that was another visit. The upper-limb first maximum of 100 also complicates the statement that everyone improved. A rounded value just under the ceiling could increase. Keep the reported limb means separate and leave the pooled improvement unresolved.

## How a later review used the wound data

[Foppele et al., 2025](https://doi.org/10.1016/j.radonc.2025.111034) allowed reclassification to the Canadian SR2 definition. Compare [Methods p. 2, Table 2 p. 3 and Figure 2 p. 4](https://scholarlypublications.universiteitleiden.nl/download/1887/4288879/1?col=81522199330002711#page=5). The figure is on the fifth PDF page including the repository cover.

- Green reported **one major event** and three events of any severity. The review entered **two of 17** major events, displayed as 11% in the table and 0.12 in the plot. The review counted procedures, readmission for intravenous antibiotics or ongoing deep packing. Green describes dressings, antibiotics and one course of negative pressure treatment. The public account does not say which two qualified. The changed endpoint prevents calling this a proven counting error.
- The same plot uses **33 of 95** for O’Sullivan. The [trial abstract](https://pubmed.ncbi.nlm.nih.gov/12103287/) gives **31 of 88** evaluable people among 94 assigned to preoperative radiation. Both rates round to 35%. The denominator in the plot exceeds the stated randomized allocation. Green's discussion correctly preserves 31 of 88. This discrepancy arises in the later paper.
- A control comparison agrees. The [Canter study, Table 2 footnote b](https://pmc.ncbi.nlm.nih.gov/articles/PMC2941714/) lists four repeat operations, two readmissions and an invasive procedure, matching the seven events in the plot. Its 25 patients include seven retroperitoneal tumors. The review's site criterion needs clarification.

We transcribed all eight plotted rows and reproduced both sets of weights, 413 participants, between-study variance 0.0099 and heterogeneity of 79.5%. The calculations use inverse variances of raw proportions and the DerSimonian–Laird estimator with normal intervals.

| Mixed-sarcoma inputs | Pooled major wound estimate | 95% interval |
|---|---|---|
| Printed plot | 18.40% | 10.26–26.53% |
| Replace only the trial row with 31/88 | 18.42% | 10.30–26.55% |
| Replace trial row and use Green’s own major event definition | 17.53% | 9.42–25.63% |
| Replace trial row and omit Green | 19.28% | 10.33–28.23% |

These are sensitivity checks. Replacing Green's count also changes the outcome definition. None of these estimates describes EMC risk. The trial discrepancy is easy to miss at whole-percent precision and changes this pooled estimate very little.

## A separate lung discrepancy in a cited report

[Turcotte et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2637647/) report five pulmonary cases (20%) among 15 limb-salvage patients in both English and French abstracts. Five of 15 is 33.3%. [Table 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3940/2637647/5ade26279e1a/10TT1.jpg) suggests three new pulmonary cases after salvage, three after amputation and one already present at diagnosis. The Results list five after treatment. The Discussion reports six postoperative cases, all with negative margins, although one unstarred case sits in the positive-margin group. Check baseline status, operative group and timing before using a numerator. The person with lung disease at diagnosis had extraskeletal chondrosarcoma of unspecified subtype. EMC remains unconfirmed. Green discusses this series for popliteal surgery and does not reproduce the lung counts.

## Scope and replay

This AI review covers all sections of Green's version of record, including null findings and the available supporting evidence. [Coverage](coverage.csv), [checks](checks.csv) and [source comparisons](passages.csv) separate direct observations, historical comparisons and downstream use. The other reports have selected checks only, including an [edema percentage](https://pubmed.ncbi.nlm.nih.gov/15948265/) in a related trial analysis. Green cites the direction of that result without repeating the percentage. The trial's linked function and late toxicity reports provide related evidence. The [VORTEX registry](https://clinicaltrials.gov/study/NCT00423618) describes a separate trial of postoperative volumes. The Manchester series used preoperative treatment. No enrollment linkage is established. A PubMed search on periarticular sarcoma and three Green coauthors retrieved only the index report and cannot exclude overlap.

[Receipts](sources.json) preserve queries, accesses and failures. No supplement was listed for Green in the journal article, PMC XML or object inventory. No linked correction surfaced in PubMed or Crossref updates for Green. OpenCitations and Semantic Scholar each found the same three later papers. The [hand and wrist paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6103752/) uses general background. Another [reference list](https://doi.org/10.1016/j.ejso.2016.02.004) confirms citation but the passage was unavailable. OpenAlex reported five citations and the listing request was rate limited. Foppele's supplementary extraction files and several original comparator texts were unavailable. A search miss cannot rule out a correction or other version.

Run `python -B check.py` here with SciPy. Add the path to the external receipt cache to test all successful download hashes and selected source content. Figure transcriptions require visual checking. No independent human adjudication has occurred.

**Next step.** Check the score denominators against each visit, then obtain Foppele supplementary tables S4–5 or the extraction record to identify the two wound events and the trial denominator. Retain both alternative explanations and the original values until resolved.
