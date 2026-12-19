---
id: DOC-EMC-JAPANESE-SERIES-20261219
title: Disease status at last contact in the 2011 Japanese EMC treatment series
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Reconcile the published outcome counts and test which interpretations the patient table permits.
scope: Packet 64. Ten pre-cutoff Japanese Tier 1 publications, including linked case reports.
audience: [maintainers, external reviewers]
---

# How many patients were alive without disease at last contact?

**Five of eleven by the patient table.** The [summary on ISHO](https://webview.isho.jp/journal/detail/pdf/10.15106/J00764.2011288556) implies seven. The [June 2022 capture](https://web.archive.org/web/20220618144010/https://webview.isho.jp/journal/detail/pdf/10.15106/J00764.2011288556) repeats those counts. The [published first page](https://webview.isho.jp/cover/first?img=J00764.2011288556.png) identifies 11 patients treated from 1999 through 2008. Its Table 1 assigns each patient one outcome.

| Status | Summary | Table 1 | Patient rows |
|---|---:|---:|---|
| Continuously disease-free | 4 | 4 | 1, 4, 5, 7 |
| No evidence of disease | 3 | 1 | 2 |
| Alive with disease | 2 | 2 | 8, 11 |
| Died of disease | 3 | 3 | 3, 6, 9 |
| Died of another cause | 1 | 1 | 10 |
| Total | 13 | 11 | All rows |

The [earlier assessment](../2026-12-17-emc-panels/evidence.csv) identified the discrepancy in check forearm-04. It was previously graded Not major because the death counts agree. That missed the effect on disease status. Four deaths leave seven survivors, two with disease. Using the summary's first two categories as printed changes 5/11 (45.5%) to 7/11 (63.6%), reversing whether a majority was alive without evident disease. If the second category included everyone disease-free it would contain five, which also fails to explain three.

We regraded **one existing finding** (forearm-ned) as Major in the [binary review](impact.csv). This concerns the displayed summary. Who prepared it, whether the missing pages differ and what happened to the patients remain unknown. These are statuses at different last contacts. They cannot estimate treatment response or five-year survival.

## Which five-year results can the table support?

- The summary reports **82.1% cumulative survival**. No ordinary unweighted Kaplan–Meier calculation starting with at most 11 individuals can round to 82.1%. One death gives 80% with five at risk or 83.3% with six. Two or more deaths leave at most 9/11 (81.8%). The [replay](replay.py) also enumerates every decreasing sequence of integer risk sets. With a common origin and the printed follow-up times, two disease deaths at seven months and one other death at ten months give 8/11 all-cause or 9/11 disease-specific survival. Row 3 exits at 79 months. These calculations test assumptions. We lack pp514–516, the time origin, endpoint definitions and the estimator. Withhold a replacement and any separate Major judgment based on this discrepancy alone.
- **61% local control and 41% disease-free survival can coexist.** The replay supplies one hypothetical ordering with local failures in rows 9, 2 and 3 and row 8 excluded from disease-free survival for baseline lung disease. The respective risk sets are (11, 6, 5) and (10, 9, 7, 5, 4). Neither the identity of the baseline case nor actual recurrence dates were recovered.
- **Three surviving recipients of lung ablation** are compatible with four pulmonary cases and one death among those four. Table 1 does not identify the recipients. The three survivors include two with disease. No causal benefit follows. Ten patients underwent an operation. The follow-up mean of 50 months fits the 555 months across all eleven, including the patient treated with radiation alone. Restricting the calculation to the operated patients gives 54.5 months.

## Clinical links and limits

- [Kamei in April](https://doi.org/10.11360/jcsoa.25.147) and [Kamei in September](https://doi.org/10.11359/chubu.2013.1165) share six authors and two matching age, sex and site combinations. The second publication says the lung nodules were present initially, enlarged by month six and later stopped enlarging after therapy. The earlier report's ten-year assessment and the eleven-year account cannot establish chemotherapy-induced clearance. Preserve both reports without assuming four patients.
- [Hara](https://doi.org/10.11164/jjsps.28.2_398) and [Yoshino](https://doi.org/10.5227/skincancer.17.279) cite the same likely [1987 lung chemotherapy case](https://cir.nii.ac.jp/crid/1573105975743576576). The two discussions provide one historical attribution. Neither supplies an independent measurable response. Hara's site distribution attributed to Kinoshita and survival estimates attributed to a different reference must stay separate.
- We corrected our [earlier interpretation](../2026-12-18-emc-horizons/evidence.csv) of [Sano p971 Fig 2](https://www.jstage.jst.go.jp/pub/pdfpreview/chubu/45/6_45_6_971.jpg). It shows the groin. The text separately describes triceps involvement. The 1997 scan does not date the first nodal event.
- The [2000 Japanese item](https://cir.nii.ac.jp/crid/1570572699395025280) shares five authors in order, the year and multiple skeletal metastases with [Takeda's English report](https://pubmed.ncbi.nlm.nih.gov/10982652/). Keep the link provisional. The [remaining checks](evidence.csv) cover the foot cases, early inguinal spread, treatment morbidity and other clinical comparisons.

## Coverage and reproduction

Five AI readers handled two reports each. An independent reader checked all ten access decisions, both impact judgments and all 23 routed tasks. We reused paired screens. The [run log](run.csv) separates regrading from discovery. The five preceding net full changes were +1, −1, 0, 0 and 0. Usage per report was unavailable.

We verified [earlier copies](versions.csv) and [prior routes](prior_routes.csv), then tried 68 distinct [source routes](sources.json) including CiNii, J-STAGE, Ichushi, OpenAIRE, national catalogs and archival captures. We stopped restricted and rate-limited hosts. Failed requests and generic pages contributed no negative evidence. The archived ISHO summary is a second version of the same statement. No complete new report was verified. [Ten access decisions](decisions.csv) leave 146 priorities unfinished. [Coverage](coverage.csv) and [corrections](corrections.csv) retain missing material and reopening conditions. Revisit the survival analysis upon release of the methods, curves or a clarified summary. Next check remaining Tier 1 clinical sources, starting with Japanese diagnosis and treatment reports and matching duplicate catalog entries before counting cases.

Run `python -B research/analyses/2026-12-19-emc-japanese-series/replay.py` from the repository root. Append `/workspace/scratch` for the source digests, summary versions and bylines. No articles are distributed.
