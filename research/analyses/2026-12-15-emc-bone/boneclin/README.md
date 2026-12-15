---
id: DOC-EMC-CHEMO-BONE-LUNG
title: When both lung and bone disease are recorded at chemotherapy
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check whether chemotherapy papers connect concurrent lung and bone disease to measured lung change.
scope: Thirty-nine public reports screened with targeted checks of treatment sites, overlap and survival.
audience: [external reviewers, maintainers]
---

# One confirmed case with both sites, no assessable response

**The only person with lung and bone metastases at chemotherapy in an Italian series of 11 was also the only person whose tumor response could not be evaluated.** In [Stacchiotti et al., 2013, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/), row 4 had initially localized disease in the leg. By chemotherapy there was disease in lung, bone, liver and soft tissue. Which distant site came first is unknown. The Methods describe a series selected for progressive disease, but there are no dated pretreatment lung measurements for this person. The sacrum in row 11 is a primary site.

[Published PDF, pp. 2–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC3879193.1/PMC3879193.1.pdf) and [transcribed rows](italy.csv) agree. Results link the sole unevaluable case to an early stop for toxicity and report one stop after the first cycle for toxicity. The two months beside row 4 are progression-free survival (PFS). The table does not say that a pulmonary lesion progressed at two months. The endpoint can also end at death or censoring. Keep the response missing.

All 11 rows report an NR4A3 rearrangement. Methods p. 2 uses **NR4A2** once in the exclusion sentence. The assay description, abstract, Results and Table 2 support NR4A3. Without individual test reports, retain the discrepant wording and use the published row classifications. Do not recode this as an NR4A2 cohort.

Three of ten patients with lung involvement at chemotherapy had an overall partial response. All three also had another site listed. No row with lung as the only recorded site has a partial response. Row 10, lung only and stable disease, underwent surgery. The Discussion calls all three surgical cases responses, yet only two are partial responses in the table. One stable case in the entire cohort had a minor response. Row 10 could be that case if the authors counted only partial and minor responses when describing surgery. They did not identify the person or quantify lung change. Leave it unassigned. This extends the [site check](../../2026-12-13-emc-lung-outcomes/history/README.md) and the [earlier regimen and caption audit](../../../literature/emc-census-2026-09-12/REPORT.md).

## A second clock question for the 2013 paper

Separate from the [six-month PFS issue](../../2026-12-13-emc-response/benchmark/README.md), p. 4 reports median overall survival (OS) of 30 months, median follow-up of 30 months, estimated survival of 50% at ten years and only two deaths. The paper does not specify exactly how follow-up was summarized. These statements can coexist if follow-up continued after the survival analysis stopped counting some people.

- If follow-up is the ordinary median of the **same 11 exact exit times** used for OS, at least six people are still under observation just before month 30. Even placing both deaths as late as possible by that time gives survival of at least (5/6) × (4/5) = 66.7%. The survival curve cannot have reached 50% by month 30.
- Enumerate all risk sets under ordinary Kaplan–Meier estimation with common entry, deaths before withdrawals at ties and no more than two deaths. A ten-year value rounding to 50% requires four people at risk before the first death and three before the second, including a tie of two among four. Alternatively one counted death among two by ten years works. This requires at least seven earlier withdrawals by the time survival reaches 50%. Under these assumptions and a median OS at month 30, at most two people could still be under observation at ten years. These are constraints, not observed risk sets.
- **A reconciliation is possible.** Methods specify censoring at complete surgery for both OS and PFS. To illustrate, give three hypothetical patients clinical observation times of 31, 32 and 33 months but end their OS observation at surgery at months 7, 5 and 5. This allows the reported subsequent relapses 24, 12 and 24 months after surgery. Let the other eight have observations ending at 10, 13, 16, 24, 25, 30, 60 and 156 months with deaths at 25 and 30. The clinical median is 30 and the range matches the printed 10 months to 13 years. The OS median is 30 and ten-year survival 50%. The OS analysis times themselves start at five months in this example, so the printed range would have to describe clinical observation or a different clock. A different origin or population could also change the argument.
- **Rounding sensitivity.** At the level of the two medians alone, the sixth and seventh observations could be censored at months 29.6 and 29.7, with deaths at 29.8 and 30 and two later observations. Both medians would round to 30. This does not explain how OS analyses starting with surgery withdrawals at five and seven months could have a minimum of ten on the same clock.

No OS curve or ten-year risk count is supplied. Avoid treating 30 months as a typical survival after lung spread. If this article is clarified, verify the OS time origin, follow-up definition, survival range, how post-surgery deaths enter the analysis and numbers at risk. Crossref's updates query and the PubMed record returned no linked notice on 15 December. Crossmark was unavailable. The Springer page and PDF routes were rate limited. These checks do not exclude an unlinked update.

## What separate site counts can and cannot establish

**Italy, trabectedin.** [Palmerini et al., Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9780071/) give 35 metastatic patients among 36, with 22 lung, ten bone and 26 other. They describe four with lung only and two and ten with single-organ bone and other disease respectively. Remove those 16. This leaves 19 people accounting for 18 lung, eight bone and 16 other entries. At least 18 + 8 − 19 = **seven** have both lung and bone. At most eight do.

| Additional people with multiple other organs but neither lung nor bone | Lung and bone only | Lung and other only | Bone and other only | All three categories | Both lung and bone |
|---:|---:|---:|---:|---:|---:|
| 0 | 3 | 11 | 1 | 4 | 7 |
| 1 | 3 | 10 | 0 | 5 | 8 |

These exhaust the integer choices if all sites were classified at the same baseline, the three categories cover every metastasis and each counts people once. If the ten single-organ other cases include everyone with only other disease, only the first row applies. **Either row allows zero, one, two or all three EMC entries to have both sites.** Table 2 gives two stable and one progressive among the three EMC entries without assigning sites. The 35 evaluable people and 35 metastatic people need not be identical. The [parent study and subgroup diagnosis issue](../../2026-12-13-emc-audit/overlap/README.md) adds uncertainty. Do not pool them.

**Italy and France, chemotherapy.** In [Chiusole et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/), Table 1 alone requires at least one of the four bone cases to have lung involvement because 23 of 26 have lung disease. The prose count of 22 allows zero through four. Under the [prior Figure 4 assumptions](../../2026-12-13-emc-trials/italy/README.md) and the prose counts, no one can have both bone and another non-lung category. That would exclude the exact four-site profile of Stacchiotti row 4, which includes soft tissue. Different dates or coding could accommodate it. The studies share an investigator name and calendar years, but their recruitment descriptions differ. Neither independence nor overlap follows.

**Japan, trabectedin.** [Endo et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7286446/) list 25 lung and 11 bone among 37 in the comparative trial's treated group. These counts do not force even one shared person. [Morioka et al., Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) link a 27% fall in summed lung diameters at four months to one stable EMC case, without identifying concomitant bone status. The explicit growing lung lesion before treatment in subject 3 belongs to mesenchymal chondrosarcoma. The two subtypes cannot be combined.

## Coverage and verification

[Plan](plan.txt) · [Screen](screen.csv) · [Source receipts](sources.json). The [existing outcome inventory](../../2026-12-13-emc-validation/outcomes.csv) had 34 records. Of 29 with PMC links, we screened all 27 without the case-report label. Six clinical series and six related reports brought the total to 39. The screen includes uncertain eligibility and indirect reports. Its counts refer to paragraphs, table rows and captions with broad text matches. The code scans these units in XML or HTML, including floating tables. For example “extra-skeletal” may trigger a skeletal term. Diagnosis labels inside images, split cells, spelling variants, unrelated site mentions and duplicated caption text limit sensitivity and specificity.

This is a targeted AI-assisted follow-up, with no independent human reading. The screen does not exhaust supplemental attachments, paid reports or unpublished data. In particular the full ten-person sunitinib report and person-level pazopanib phase II data remain unresolved. No new verified lung-response count is justified. Next seek a site-by-histology table or an individual trajectory in the Italian trabectedin subgroup. Check that the sites refer to the same visit before linking them to a response.

Run `python -B check.py` offline for the integer checks. Add a directory of source files named by receipt key to check hashes, re-extract the Italian table, reproduce the screen, and verify the source counts with lxml and Poppler's pdftotext.
