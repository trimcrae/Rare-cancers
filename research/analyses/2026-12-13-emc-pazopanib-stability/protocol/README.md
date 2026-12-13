---
id: DOC-EMC-PAZOPANIB-REGISTRATION-AUDIT
title: Which response threshold did the EMC trial report?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check the phase 2 EMC decision rule against conference and registry evidence.
scope: Public aggregate reporting in the GEIS-32 pazopanib trial.
audience: [maintainers, external reviewers]
---

# Which response threshold did the EMC trial report?

**Both sources require three responses. They give different denominators.** The available US registration says 24. The 2017 abstract says 21. Four responses in the later report exceed the numerical target, but these records alone cannot establish a change in the formal trial verdict.

## One EMC cohort, several records

- [ClinicalTrials.gov NCT02066285](https://clinicaltrials.gov/study/NCT02066285), Detailed Description, stratum 2. Stop if none of nine respond. Otherwise add 15 and reject the null with at least three RECIST responses among 24. The null and alternative probabilities are 5% and 25%, with both error targets at 10%. The primary outcome is confirmed complete or partial response by RECIST 1.1 for EMC. The record gives 48 weeks and also describes follow-up to progression. It first appeared in February 2014 and was updated in March 2023. The initial version and amendments remain unverified. There are no posted results.
- [EudraCT 2013-005456-15](https://www.clinicaltrialsregister.eu/ctr-search/search?query=2013-005456-15), GEIS-32. The [Spanish](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/ES), [Italian](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/IT) and [French](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/FR) entries agree on confirmed responses and assessment from baseline to progression (E.2.1 and E.5.1–E.5.1.1). None supplies an EMC decision count. The planned 70 in F.4 spans diagnoses. The [results page](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/results) reports no public results.
- [ASCO 2017 abstract 11062](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062). June 2014 through November 2016 accrual, 24 entered, one early death and three too early for assessment. Among 20 assessed, one partial response, 17 stable and two progressive sum to 20. The printed 75% stable conflicts with 17/20 (85%). Twelve were still on treatment. Ten stopped for progression, one for toxicity and one for another reason. Median follow-up and median progression-free survival were each 13 months. The authors called the study formally negative against three responses in 21. They did not reconcile 21 with the 20 assessed or specify the exact cutoff. A [contemporary meeting review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5568712/) calls the 5% result preliminary and cites this abstract. It adds no cohort.
- [2019 abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) and [appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf). Accrual extended to 17 January 2017. Of 26 starters, 23 met the consent and molecular confirmation definition for modified intention-to-treat analysis. One died before analysis, leaving 22 evaluable. Median follow-up was 27 months. Figure 1A lists four partial responses, 16 stable and two refractory. The abstract also says no deaths in its safety passage. The scope of that statement requires clarification. Do not infer cause of death or link records across reports. The abstract specifies recent progression, while the US criteria and appendix item 5 explicitly require it for previously treated patients. They do not establish individual eligibility histories.

The trial-wide completion dates cannot date the EMC analyses. Neither the follow-up medians nor the 48-week field determine when the four responses arose or were confirmed. The two solitary fibrous tumour abstracts under the same registration (ASCO 2017 11003 and 2019 11038) concern other diagnoses. The 2017 EMC abstract's clinical benefit definition omits the symptom improvement component in the English registry entries. Its 65% cannot substitute for confirmed response.

## Does the denominator matter?

Run `python3 design.py` offline. With independent, equally likely binary outcomes, the probability of meeting both stages equals the sum over at least one response in the first nine and at least three overall. For 24, the null rejection probability is 0.093129 and power is 0.902841. Replacing 24 with 21 **while keeping the same first stage** gives 0.072585 and 0.879726. This hypothetical change misses the power target. The calculation checks internal consistency only. It cannot identify the operative protocol, prove an amendment or give an observed trial p-value.

## Coverage and decision

The check on 13 December 2026 covered the EMC stratum, including all aggregate entries, exclusions and reported categories, from registration through the prepublication meeting reports. [Source receipts](sources.json) give queries, locators, status, digests and failures. Reused files were checked against the matched trial analysis. Crossref searches before 19 July 2019 combined Stacchiotti with pazopanib, myxoid chondrosarcoma and GEIS-32. Europe PMC added registry identifiers, EMC, Votrient and GW786034. The indexed [ASCO 2018 abstract 11561](https://doi.org/10.1200/JCO.2018.36.15_suppl.11561) describes 12 untreated tumours without a trial response endpoint. No second prepublication EMC response series from GEIS-32 was identified in these searches. Direct meeting archives and historical registration access were incomplete. Failed CTIS queries provide no evidence about registration status.

Retain the discrepancy and withhold a formal reversal claim. A dated protocol, amendments and the final analysis methods would need to reconcile the first-stage gate, denominator, response window and confirmation rules. Appendix page 24 lists a sponsor-approved protocol and clinical report sharing window ending five years after publication. That window has elapsed. No access request was made.
