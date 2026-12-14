---
id: DOC-EMC-JAPAN-LUNG-FOLLOWUP
title: What the Japanese reports add about lung metastases
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate lung measurements, local airway outcomes and systemic treatment histories.
scope: Selected Japanese sources and a targeted multilingual search for comparable measurements.
audience: [maintainers, external reviewers]
---

# What the Japanese reports add about lung metastases

## A public summary counts two extra outcomes

[Nakamura and colleagues, 2011, publication overview](https://doi.org/10.15106/J00764.2011288556) describes 11 people treated between 1999 and 2008 in the underlying series. [Printed p. 513, Table 1](https://webview.isho.jp/cover/first?img=J00764.2011288556.png) gives one final status per person. The website's 文献概要 lists 13 outcomes. The conflict is confined to one category.

| Category as separated in Table 1 | Cases | Table | Web summary |
|---|---|---:|---:|
| Continuously disease free (CDF) | 1, 4, 5, 7 | 4 | 4 |
| No evidence of disease (NED) | 2 | 1 | 3 |
| Alive with disease (AWD) | 8, 11 | 2 | 2 |
| Died of disease (DOD) | 3, 6, 9 | 3 | 3 |
| Died of another cause (DOOC) | 10 | 1 | 1 |

The study distinguishes continuously disease free from no evidence of disease. The table uses both as separate outcome codes. Four cases list lung involvement. Case 2 also lists soft tissue metastasis, case 3 inguinal nodes, case 8 spine, and case 11 lung alone. Cases 2, 8 and 11 were alive at last follow-up. Only case 2 was coded NED. The summary also says all three people receiving radiofrequency ablation of lung metastases were alive. The accessible page does not identify who received it. Survival does not establish clearance of disease.

All 11 rows are [transcribed](clinical.csv). Their follow-up totals 555 months, compatible with the text's mean of 50 months. Three have local recurrence and five have metastasis, both agreeing with the summary. The person described with concurrent lung cancer received radiation and has no metastasis recorded in Table 1. Do not add that cancer to the lung metastasis count. The article's remaining pages were unavailable. The PDF link returned web text. Verify pp. 514–516 and who supplied the web summary before assigning responsibility or requesting a correction.

### A second check needs the rest of the paper

The web summary also gives 82.1% five-year cumulative survival. If the table's follow-up durations are the same clock used for survival, two deaths attributed to disease occurred at seven months and another death from a different cause at ten months. In a standard unweighted analysis of all 11 starting together, two deaths by five years cap survival at 9/11 (81.8%) and three at 8/11 (72.7%). Earlier censoring could only lower those ceilings. On the table clock the calculated disease-specific and all-cause estimates equal those respective ceilings. Run `python survival.py` to check the two event definitions.

The summary's number is outside even the higher bound after rounding. This conditional check cannot establish the actual origin of follow-up, analysis set or survival method. The table heading refers to postoperative follow-up even though one case received radiation alone. Keep the clearly visible count mismatch separate from this question about timing. Review the remaining pages before drawing a conclusion.

## A pulmonary treatment sequence absent from the abstract

[中島 and colleagues, 2020, pp. 26–27](https://www.jstage.jst.go.jp/article/nishiseisai/69/1/69_26/_pdf) report a cellular variant with an EWSR1–NR4A3 fusion and multiple bilateral lung metastases one year after surgery. The abstract mentions chemotherapy. The bottom right column on p. 26 continues on p. 27 and adds three outcomes.

- Doxorubicin stopped after progression.
- Trabectedin was associated with stable disease. Treatment stopped after grade 3 liver enzyme elevation and increased creatine kinase.
- At two years **from surgery**, the report describes stable metastatic disease on eribulin and no local recurrence.

No dates for the individual drug courses, sum of lung diameters or separate formal lung response were found. The two previous drugs and stability on eribulin are also compatible with the Japanese eribulin surveillance observation in the earlier review. Publication year and time since surgery do not establish treatment dates. Overlap is unknown. Do not add the cases or transfer the surveillance duration to this report.

[Kamei and colleagues, 2013, abstract](https://www.jstage.jst.go.jp/article/jcsoa/25/1/25_147/_article) describe chemotherapy for pulmonary metastasis in case 1 after local surgery and radiation. At ten years they describe no evident local recurrence or metastasis. The abstract does not time this interval from chemotherapy or give drugs, lesion measurements or other interventions for the metastasis. Case 2 had no reported metastasis at six months after surgery. The PDF required subscription access.

## How an untreated shadow and breathing tests tell different stories

Three overlapping publications should be read as **one likely clinical course**. The [1993 paper](https://www.jstage.jst.go.jp/article/jjsre/15/2/15_KJ00003350176/_pdf), [1993 abstract P-25](https://www.jstage.jst.go.jp/article/jjsre/15/4/15_KJ00004083815/_pdf) and [1998 report](https://www.jstage.jst.go.jp/article/internalmedicine1992/37/7/37_7_625/_pdf) share investigators, clinical presentation and both pairs of lung function values. Both full reports give the same three procedure dates.

- **Before local treatment.** In the 1993 paper, p. 166 bottom right, a chest radiograph at the March 1987 evaluation showed a 3.5 × 3.5 cm shadow in the right middle lung field (右中肺野, a projection rather than a named lobe). At admission in July 1992, p. 167 reports an approximately 4 cm shadow in that field, plus 1 cm right and 0.8 cm left upper-field shadows. The later paper, p. 625, attributes the airway obstruction to the mass seen five years earlier and describes no intervening treatment for that mass. The earlier paper's p. 169 refers to about nine years untreated. The first soft tissue mass was noticed in 1983. Use the dated film descriptions, not nine years of documented lung observation.
- **Measurement limitation.** Comparing 35 and about 40 mm gives a nominal 14% increase over roughly 64 months. Assuming only rounding to the displayed units gives possible extremes of 34.5–35.5 and 35–45 mm, roughly −1% to +30% change. This illustration omits projection and reading error. There is no formal lesion key or comparable post-treatment diameter. The films cannot establish a growth rate. The admission CT and bronchoscopy show severe right main bronchus obstruction. A biopsy during treatment supported metastatic EMC. Molecular testing was not reported.
- **Before radiation.** After bronchoscopic treatment in July and September 1992, forced vital capacity rose from 0.76 to 1.60 L and the volume exhaled in one second from 0.60 to 1.30 L (1993, Figure 4 and p. 169). The early Figure 6 caption estimates 80% opening, the later text about 90%. Neither measures tumor shrinkage. Residual tumor persisted in October.
- **Later.** Radiation ended in February 1993. In 1997 the authors describe no visible tumor in the right main bronchus, persistent closure at the right upper lobe opening, and a left lung metastasis described as new (1998, Figures 2–4). The earlier left upper-field opacity precludes assuming this was the first left-sided abnormality. Separate local control, breathing and distant disease. No systemic response follows.

## Scope, gaps and decision

**Shelve the standalone paper.** The [source records](sources.json) cover 14 December 2026 exploratory searches. J-STAGE returned 22 titles under the English label and 11 under 骨外性粘液型軟骨肉腫. Other searches used the Japanese national library and CiNii including 粘液性 and 粘液様 variants. Europe PMC returned 18 Japanese or Chinese records under broader English disease labels. Chinese title searches included 骨外粘液样软骨肉瘤 and 骨外黏液样软骨肉瘤. Searches overlap. They are discovery checks with some timeouts, rate limits and subscription barriers. No complete capture or exclusion claim is warranted.

- [Yasuda and colleagues](https://doi.org/10.15106/J00764.2006040974) describe a negative initial chest workup, subsequent lung metastasis, resections and later death with multiple pulmonary metastases in the portal summary. No same-lesion drug measurements. A 1997 meeting title overlaps. Do not count independently.
- [Kito and Umeda](https://pubmed.ncbi.nlm.nih.gov/9757195/) include an unspecified extraskeletal chondrosarcoma. Neither a myxoid diagnosis nor its individual response can be assigned from the abstract.
- [Pulmonary doubling-time study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5293497/), [multicenter treatment series](https://pmc.ncbi.nlm.nih.gov/articles/PMC8590959/) and [long-term ablation series](https://pmc.ncbi.nlm.nih.gov/articles/PMC13017976/) describe three, four and three extraskeletal chondrosarcomas respectively. The subtype labels are insufficient to assign EMC. **Next check** is whether related primary tables explicitly specify myxoid histology and permit separation of overlapping cohorts. Never add the counts. Remaining citing records, restricted case reports, Chinese papers and mixed series are pending evaluation.

Run `python recheck.py` for table counts and the radiograph sensitivity calculation. Optionally supply the path of a directory containing the original files named by receipt keys k2011first, k2011, j11, j21, j3 and case20 to verify the source digests and summary labels. The table image, Japanese wording and chronology require visual review. These are AI checks.
