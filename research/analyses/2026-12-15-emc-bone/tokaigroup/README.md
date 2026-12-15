---
id: DOC-EMC-TOKAI-COHORTS
title: Which lung and treatment histories can the Japanese studies connect?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test links between the Tokai series and bound treatment exposures among registry patients with lung involvement.
scope: Selected Japanese clinical cohorts and a phase I supplement found during companion screening.
audience: [external reviewers, maintainers]
---

# How many people with lung spread received treatment?

**At least 14 of 27 patients with lung spread at diagnosis in the Japanese national EMC registry received chemotherapy for advanced disease. At least three had neither that treatment nor removal of metastases recorded.** We can establish both limits without identifying patients. The registry does not say whether a particular lung tumor grew or shrank on treatment.

## What follows from the national totals

[Masunaga et al., Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) report 29 people with extraskeletal myxoid chondrosarcoma (EMC) and distant spread at diagnosis, 27 with lung metastases. Sixteen received treatment classified by the authors as chemotherapy for advanced disease. Eight had metastases removed. Even if those groups were completely separate and everyone in them had lung involvement, they would account for only 24 of the 27.

| Recorded exposure in the 29 | Total | Compatible number among the 27 |
|---|---:|---:|
| Any advanced chemotherapy per authors | 16 | 14–16 |
| Doxorubicin and ifosfamide | 7 | 5–7 |
| Pazopanib | 4 | 2–4 |
| Trabectedin | 2 | 0–2 |
| Metastasis surgery, any site | 8 | 6–8 |
| Lung metastasis surgery | 6 | 4–6 |
| Bone metastasis surgery | 1 | 0–1 |
| Neither advanced chemotherapy nor metastasis surgery | Unknown | 3–13 |

Only two people fall outside the original lung group. For a recorded exposure of size k, at least k minus two (floored at zero) and at most k belong to that group. The code varies the overlap between surgery and chemotherapy from zero through eight, then allocates the two people outside the lung group across both, either or neither. There are 72 distinct compatible four-cell tables among the 27. These are bounds from the stated margins. They assume complete classification for these fields and impose no ordering between exposures. The eight regimen counts total 20 across 16 recipients, so individual upper limits cannot simply be added. See [prior regimen work](../../2026-12-14-emc-japan/cohorts/README.md).

The person who had bone surgery could have had lung involvement at presentation or first presented with other disease. Likewise, a person without lung spread at diagnosis could later undergo lung surgery. Treatment dates and individual outcomes are missing. Both this registry paper and the knee paper describe underlying data available on request rather than an open patient table. The remaining patients could have had other interventions, including radiotherapy. Neither a comparison with observation alone nor an inference about treatment benefit follows.

## Could the same patients appear in Tokai studies?

The [bone report](https://pubmed.ncbi.nlm.nih.gov/40698671/) shares nine exact author names with the lung series, six with the knee series, and seven with a new femur report. Six names occur across the bone, lung and knee reports. A shared team and overlapping recruitment windows make reuse worth checking. They do not establish shared patients.

- [Lung study, Results and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8590959/), nine hospitals, 2008–18. All 92 underwent surgery or ablation for lung metastases. Seven had a knee primary, four had the broader label “extra-skeletal chondrosarcoma” and nine had extrapulmonary metastasis marked. From these margins alone, zero to four of the broadly labeled cases could have knee primaries, and zero to four could have spread beyond the lungs. Neither bone involvement nor the myxoid subtype is identified. [Earlier treatment audit](../../2026-12-14-emc-mie/multi/README.md).
- [Knee study, Methods, Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC12166638/), eight hospitals, diagnoses during 2008–19. Among 63 surgical patients there were three explicitly labeled EMC, one distant metastasis at baseline and 12 patients with distant spread observed during follow-up. At most one of the three could have had baseline distant disease, so at least two lacked a baseline distant mark. Zero to three could fall in the follow-up count. Sites and identities are unlinked. Do not add one to 12 or use the smaller functional analysis of 58 as the denominator. The study excluded amputations and large defects requiring bone reconstruction. It does not exclude later skeletal metastasis.
- [December 2026 Tokai Musculoskeletal Tumor Consortium report](https://pubmed.ncbi.nlm.nih.gov/42837990/). The abstract separates 176 people from 187 operated femurs. Visceral disease is a prognostic variable, without a lung or EMC cross-tabulation. Publisher routes returned 403. OpenAlex and Semantic Scholar marked the report closed. A [2017 series](https://pubmed.ncbi.nlm.nih.gov/28551655/) includes 47 patients presenting with metastatic soft tissue sarcoma at nine Tokai institutions during 2008–13. The abstract does not link histology and sites. OpenAlex points to the journal PDF, which returned 403 here. **Next step** — seek the 2017 histology and metastatic site table, especially any reassessment of the ten people presenting with lung metastases in the later lung report. Do not assume they all entered the earlier series.

## An unexpected treatment-history discrepancy

A regional search also found [Doi et al., Table 1, Results and Conclusions](https://pmc.ncbi.nlm.nih.gov/articles/PMC6736902/). Aichi Cancer Center is among the affiliations. This is a separate study with no established connection to the Tokai patients. [NCT01773434](https://clinicaltrials.gov/study/NCT01773434) records actual enrollment of 46 and no posted results. Eligibility describes tumors failing or resistant to standard chemotherapy. The article includes one treated participant with **extraskeletal chondrosarcoma** in the initial 15-person part.

[Online Resource 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC6736902.1/10637_2018_713_MOESM2_ESM.docx) records stable disease on ontuxizumab, 133 days of treatment, “NA” for shrinkage and “No treatment” for previous systemic therapies. Table 1 records previous chemotherapy for two of three in this dose group and for 14 of 15 in part one. The results say almost all patients had previous therapy. The conclusion broadly describes progression after standard chemotherapies. That last wording cannot establish prior treatment of this person. A disease considered resistant without previous exposure, or different recording conventions, could explain the wording. These observations do not establish a protocol violation.

[Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6736902/figure/Fig3/) groups trajectories by dose without a label tying any particular trace to this diagnosis. Do not convert 133 days into duration of stable disease or interpret NA as zero change. No confirmed myxoid subtype, lung measurement or prior growth rate was found. A separate [CD248 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6398180/) supplied no missing subtype and surfaced a trial identifier discrepancy.

## One registry number leads to the wrong country

Search the review for “NCT01773434”. It pairs that Japanese trial number with the 36-person first-in-human study and references 94–95. But [Diaz et al., reference 95, Methods and Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4612616/) explicitly describe two US centers and name [NCT00847054](https://clinicaltrials.gov/study/NCT00847054). Its registry currently lists 80 enrolled in the US. Use the publication's 36 for the table. The difference in scope remains unresolved. The registry records have distinct protocol codes, MORAb-004-001 in the US and MORAb-004-J081-103 in Japan.

This matters because both reports contain a person with chondrosarcoma given 8 mg/kg weekly and classified as stable. The US row gives only “Chondrosarcoma”, four cycles, progression-free survival of 115 days and a best change of 8% in the sum of diameters, with no minus sign. The 133 Japanese treatment days measure a different endpoint. Do not transfer the US tumor measurement to the Japanese participant or count either as a verified EMC lung outcome. Verify both papers and the review with a human before considering clarification.

## Coverage and checks

The [plan](plan.txt) focused on Tokai links. The national arithmetic and trial supplement were exploratory. Nine PubMed searches on 15 December covered consortium, investigator, regional and disease terms. PubMed ignored some quoted phrases in q0. The separate unquoted search q5 found ten consortium mentions including the 2017 study and an alternate consortium name. A parallel Crossref title sample of 100 and prior [Japanese cohort screening](../../2026-12-14-emc-nagoya/nagoya/README.md) supplemented this check. Two Europe PMC searches timed out. The later Europe PMC registry-number search found the trial and review, and a PubMed registry or drug/disease search returned the trial. This cannot rule out meeting records, inaccessible tables or different diagnostic coding.

[Screen](screen.csv) records 94 distinct titles and 58 linked PMC texts (some cached on 14 December). Eighteen texts triggered broad terms including extraskeletal, myxoid chondrosarcoma, NR4A3 or EMC. HTML includes references and the screen has false positives. Targeted source reading examined relevant leads, without a full clinical review of all titles. Missing texts and unclassified histologies remain limitations. No individual linkage or pooling is justified.

Run `python -B check.py` for the arithmetic and inventory. Add a directory of saved responses matching [receipt keys](sources.json) to verify hashes and source evidence with lxml. All checks are AI-assisted and await human review.
