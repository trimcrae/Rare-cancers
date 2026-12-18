---
id: DOC-EMC-RECOVERED-20261218
title: What can the recovered reports establish about survival and response?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconstruct clinical endpoints, verify histology and test attribution against original reports.
scope: Packet 37 under amendment 3. Publications through 15 December 2026. AI review only.
audience: [external reviewers, maintainers]
---

# What can the recovered reports establish about survival and response?

The most consequential uncertainty in this group concerns how deaths were counted. In a historical comparison of 20 EMC cases, the difference in survival by grade depends on whether a patient who died **with** disease was counted as dying **of** disease. Another report describes no viable tumor at surgery, yet its scan measurements alone cannot establish the claimed imaging response. Neither observation establishes a change in treatment benefit.

[Evidence by claim](evidence.csv) · [Printed discrepancies and limits](comparisons.csv) · [Originals and version receipts](sources.csv) · [Independent readings](challenge.csv) · [Open evidence](gaps.csv)

## Clinical comparisons for independent verification

| Original and location | What is printed | What the source permits | What would resolve it |
|---|---|---|---|
| [Antonescu et al.](https://pubmed.ncbi.nlm.nih.gov/9781944/), pp 1506–07, 1515–17, Table 2 and Fig 14 | Grade separates survival at P=.045. Only deaths of disease are events. | Three of six high-grade patients have that label. The curve appears to step down four times. A log-rank check on the stated endpoint gives P=.129. | Check case 1 at 67 months and case 10 at 60 months, exact ordering within months and event codes. Do not use this P value for metastatic risk. |
| [Bishop et al., abstract 3874](https://doi.org/10.1016/j.ijrobp.2019.06.2498), Results | Median overall survival 89 months with 66% alive at ten years. After relapse, median disease-specific survival 59 months with 75% at five years. | A Kaplan–Meier curve for the same group and time origin cannot fall to 50% at either median then rise to those later estimates. A descriptive duration or different population may have been intended. | Obtain endpoint definitions and risk sets. Do not quote either duration as a verified median. The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) has a related post-relapse issue under the same root. |
| [Kawaguchi et al.](https://pubmed.ncbi.nlm.nih.gov/12599237/), Tables 1, 5 and p 1289 | Four local failures in 30 reported as 14%. Three deaths reportedly 22, 45 and 55 months after metastasis. | Four in 30 is 13.3%. Subtracting the tabulated times gives 22, 58 and 45 months. The diagnosis-based five- and ten-year overall survival estimates do reproduce at 100% and 88.4%. | Verify dates of spread and surgery, missing recurrence time and operation categories. The diagnosis-based calculation cannot validate a different clock. |
| [Brown et al.](https://pubmed.ncbi.nlm.nih.gov/35144048/), Tables 1–2, Figs 3–7 | Several survival percentages disagree with plotted levels. Chemotherapy discussion gives 49.8% and about 55% for apparently similar groups. | The 49.8% comparison fits the overall chemotherapy group. The nonmetastatic plot is near 55%. Figure readings are approximate. | Seek registry extraction and risk sets. Treatment selection rules out interpreting this comparison alone as drug harm. |
| [Angelucci et al.](https://doi.org/10.52768/2379-1039/2159), pp 2–4, Figs 1–3 | Partial radiologic response and complete pathological response after gemcitabine, radiation and hyperthermia. | Longest reported dimensions fall from 10.93 to 9.00 cm, or 17.66%. A single comparable non-nodal target would need to fall to 7.651 cm or less for the [RECIST 1.1](https://pubmed.ncbi.nlm.nih.gov/19097774/) threshold. The reported absence of viable tumor is a separate observation. | MRI and CT, incomplete target information and dates prevent response reassignment. The September and November 2021 scans labelled before surgery follow the stated April 2021 operation. Fig 2b supports the narrative year. Seek dated images and target sums. |
| [Angelucci](https://doi.org/10.52768/2379-1039/2159), p 5 ref 19 | The local-control comparison is attributed to neoadjuvant treatment. | [Bishop](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) pooled 23 preoperative and ten postoperative radiation patients against eight treated with surgery alone. | Preserve both timings. This comparison cannot establish the effect of adding heat or chemotherapy. |
| [Dulken et al.](https://pubmed.ncbi.nlm.nih.gov/38447752/), abstract, Table p 2 and p 4 | Limited staining in 69/685 controls. DFSP has 5 limited and 3 negative of 26, with 81% negative. | The [25 comparator rows](controls.csv) sum to 74 limited and 593 negative. If the DFSP denominator and limited count hold, 21 negatives would fit 81%. That would still leave 74 limited. All 25 EMC specimens and no controls met the overexpression threshold as printed. | Check original counts, Fig 4 case membership and Supplementary Fig S1. Do not turn limited staining into a positive test or substitute a guessed count. |

## How much does death coding matter?

[Antonescu Table 2](https://pubmed.ncbi.nlm.nih.gov/9781944/) identifies seven disease deaths in rows 3, 4, 6, 12, 15, 17 and 18. Two further rows are marked dead with disease. The [reconstruction](rechecks/series.py) starts at diagnosis, uses the printed last-follow-up months and takes events before same-month censoring. Each row below changes only the treatment of those two deaths.

| Additional deaths counted as events | High-grade events / 6 | Low-grade events / 14 | Two-sided log-rank P |
|---|---:|---:|---:|
| Neither | 3 | 4 | .12862 |
| Case 1 only | 4 | 4 | .04296 |
| Case 10 only | 3 | 5 | .21736 |
| Both | 4 | 5 | .08150 |

The closest calculation does not identify the original analysis. Grade and metastasis have a separate reported P=.065. Five of six higher-grade tumors metastasized (83.3% versus the printed 82%), and the sixth had four months of follow-up. Counting crude events alone ignores that difference in observation.

An independent check reversed our initial interpretation of follow-up. The abstract calls 55 months a **mean**. The two tables give 1,163 and 955 months, or 52.95 months across 40 rows. The Results give a **median** of 4.6 years. Reverse Kaplan–Meier can yield 55 months even though the simple pooled median is 47.5. The method is unclear. The minimum still differs. A second count resolved an initial disagreement about sex distribution in the skeletal group. The other five reports assigned with this study were checked again for mixed summaries and time origins. These disagreements arose during strong review. Lower-cost scientific screening remains suspended.

## Trace the original passage

- [Sayal et al.](https://doi.org/10.1016/j.xocr.2016.12.002) p 24 ref 9 correctly gives the 13 cm mean and 3–40 cm range across sites. The same paragraph sequence transfers a skeletal tumor description to EMC. Antonescu p 1510 describes rare grouped cords in the skeletal group and characteristic cords in EMC. Sayal Fig 3 itself shows cords. Do not rule out EMC because of that pattern.
- [Wang](https://pubmed.ncbi.nlm.nih.gov/18587326/) and [Benini](https://pubmed.ncbi.nlm.nih.gov/24508382/) need the same [Brody Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC1857890/) distinction. The p 1050 scan shows four positive transcripts among seven tested. CS6 and CS38 add DNA positives, bringing the composite to six of eight. Preserve the common source and do not count these as separate primary results.
- [Huang](https://pubmed.ncbi.nlm.nih.gov/36948401/) Fig 3C–D and the text and tables give competing case identifiers. Do not assign the illustrated staining to a specific KIT genotype without a specimen key. The [eight supplement receipts](../2026-12-18-emc-versions/morphology/sources.json) were reused. [Radaelli](https://pubmed.ncbi.nlm.nih.gov/39099398/) p 848 refs 110–116 concern solitary fibrous tumors. Neither their response figures nor the preceding myxoid liposarcoma estimates belong to EMC.
- Registry and accrual overlap, possible duplicate presentations and changed case labels remain linked within the evidence rows. These include the 41-patient radiation reports, the pediatric cases, a probable match between pulmonary report 17 and case 17 in report 22 and the specimens linked across reports 32 and 33 and [the later series](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/). Preserve distinct publication records. Do not pool patients from these sources without a case key.

## Audit accounting

The [frozen queue](baseline.csv) at d11da29dc3 had 402 open priorities. Of these, 369 were still open before this run and 347 remain. Four other existing priorities bring the current backlog to **351**. The comparison uses main de4b81f561 including the intervening source-only updates. The cutoff, screens, study links, ranking snapshot and 6,830 canonical records were retained. No new records, exclusions, reopened audits or priority entries or exits through reclassification.

- [34 original reports](sources.csv) received 602 checks and [204 coverage entries](coverage.csv). [22 reached full AI review](decisions.csv), including eight previously partial, three previously inaccessible and eleven pending. Three completions were full reviews of standalone conference abstracts. They do not establish full coverage of later journal reports. All require human verification.
- Eight existing Tier 2 records entered Tier 1 after reading clinical results, retrospective cohorts or treatment claims. Seven of these also reached full review. Fourteen other completions started in Tier 1 and one remained Tier 2. The [record changes](transitions.csv) count the 22 completions only once.
- [61 printed comparisons](comparisons.csv) include 29 primary and 13 secondary checks. The remaining 13 research, three mixed and three downstream comparisons stay outside the clinical flag count. A separate indexed byline correction in [PMID 11156374](https://pubmed.ncbi.nlm.nih.gov/11156374/) is not a correction of the clinical results.
- The 42 qualifying checks involve [36 distinct roots](roots.csv). One post-relapse root was already active. Two previously conditional groups now qualify from original-source evidence, the wide-operation fraction and TFG name. The other 33 appear for the first time. No eligibility-only additions to the count. Total active groups rose from 552 to 587, with 495 seen in full audits and 92 only in partial audits. The 19 additional flagged reports include eleven now fully audited. No estimate of error prevalence follows.
- Strong readers reviewed disjoint originals and another set of readers saw masked locators. [357 routed tasks and 22 additional controls](challenge.csv) include all non-compatible findings, 28 sampled compatible checks and three sampled completions. Corrections made during review were rerouted and matched to readings before release. The earlier screening votes were retained. No new screening inputs. The only lower-cost worker task concerned a public supplement link.

## Why the run fell three short of 25

The [intake](entry.csv) covered 373 open priorities. There were 80 documented texts and 74 records with a PDF or XML candidate in the live retrieval pool. These are different measures. [762 distinct route URLs](routes.csv) were checked against receipts before audits. An index rate limit stopped further requests there. Alternate services covered the 293 unconfirmed records with 704 responses and no fresh file links. A blocked Elsevier supplement route was recorded once. A separate PMC article was available for a linked comparison after an XML failure. The new treatment review used an already recovered [eight-page copy](https://web.archive.org/web/20250624033213id_/https://www.jclinmedcasereports.com/articles/OJCMCR-2159.pdf). No new main-text receipts were needed.

The forecast was 20–25. Five initial groups of six plus three reserves and one refill yielded 22. Intake established readable core reports but overestimated readiness for closure. Twelve still lack some required evidence or review work. The other 46 texts already had open dossiers. [Run log](run.csv) records 6, 1, 8, 5 and 22 net completions over the most recent five scheduled runs, mean 8.4 versus the earlier all-tier mean of 27.2. Case mix differs. Attributable usage and cost were unavailable.

## Handoff

Start with the [12 paper-specific gaps](gaps.csv) and [other open records](access.csv). Resolve the referenced page, table, case identifier or supplement before another full read. Pair reports 11 and 30 to check the pediatric history. Resume report 19 outside the radiotherapy passage while pursuing the missing documents. For report 29 require a new route to S1. Retain the historical identifiers, conditionally supported results and alternate readings for human review. At synthesis revisit unresolved case links and the broader multilingual inventory.

Run the [tracker retrieval steps](../../emc-review-progress/README.md) and compare with this checkpoint using `python -B compare_pool.py CACHE NEW_CSV` from this directory. It reuses the packet 36 digest checker. A changed file is a lead only. Run `python -B replay.py` with Python 3.11 or later and SciPy for the offline table, survival, arithmetic, challenge and coverage tests. An optional argument pointing to the original run scratch checks all 34 hashes and the final routed file. Patient-level records, uncensored times, image labels and raw assay data remain unavailable where indicated.
