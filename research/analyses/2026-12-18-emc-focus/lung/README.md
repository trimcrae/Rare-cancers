---
id: DOC-EMC-FOCUS-SAFETY-20261218
title: Which safety population includes the EMC patient?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Trace one serious event through the case, trial, registration and regulatory reviews.
scope: Current public registry record, selected safety passages and a separate pulmonary case comparison.
audience: [maintainers, external reviewers]
---

# Which safety population includes the EMC patient?

The [FDA assessment, printed pp. 95–96](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2018/761097Orig1s000MultidisciplineR.pdf#page=96) explicitly names extraskeletal myxoid chondrosarcoma in Study 1423. The age, five infusions, antibody findings and autopsy support linkage to the [published case](https://pmc.ncbi.nlm.nih.gov/articles/PMC5759826/). Treat as one likely patient. The study identifier establishes actual treatment even though the [registration](https://clinicaltrials.gov/study/NCT02383212) describes a broad cancer population.

| Question | What the sources support | What remains open |
|---|---|---|
| Did treatment shrink metastases? | At eight weeks the case reports 18% shrinkage and RECIST stable disease. | No lung-specific measurements or evidence of durable benefit here. |
| Did the adverse event end treatment? | FDA records day 59 grade 3 paraneoplastic encephalomyelitis, worsening to grade 4 and permanent discontinuation. The same review later classifies the event as fatal. | The investigator attributed the event to treatment. The applicant and reviewer considered a paraneoplastic explanation plausible. Anti-HuD was already positive. Drug causation is uncertain. |
| Which published row contains that patient? | The [escalation appendix](https://ndownloader.figshare.com/files/39928454#page=3) shows zero adverse-event stops among 36 patients at the case dose of 3 mg/kg. Figure 4 shows stable disease in myxoid chondrosarcoma. [Reference 9](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/31796520/references?format=json&pageSize=500) identifies the case. | Citation and timeline suggest overlap. Neither proves membership in that particular group. The sole fatal outcome in the table occurs at 10 mg/kg. |
| Can the timing explain both zeros? | A fifth dose on schedule would fall on day 57. Day 59 is beyond the dose-limiting period but within 30 days of treatment. FDA PDF pp. 90 and 92 describe additional follow-up of serious or related events. | The death could fall later. That alone cannot explain the discontinuation count if the patient was included. Check disposition category, cohort, cutoff and narrative linkage before alleging an error. |

[EMA Figure 26 and pp. 114, 122](https://www.ema.europa.eu/en/documents/assessment-report/libtayo-epar-public-assessment-report_en.pdf#page=106) separate 397 treated in Study 1423 at the earlier cut from 534 across two studies and an updated 591. The registry lists 398 enrolled at completion. The pooled event proportion of 0.2% provides no estimate of EMC risk.

## What was reviewed

The [complete public API record](https://clinicaltrials.gov/api/v2/studies/NCT02383212) and [ICTRP mirror](https://trialsearch.who.int/Trial2.aspx?TrialID=NCT02383212) describe one trial. All posted modules were reviewed. No attached study files or results module appear in the retrieved version. Earlier versions were inaccessible. The [EU results route](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-002132-41/results) did not provide a participant listing. The FDA and EMA documents were checked selectively. The main escalation article and case supplements remain outstanding. Check the reference passage and any public disposition listing next.

Separately, compare [P12-07, p. 479](https://www.jstage.jst.go.jp/article/jacsurg/22/3/22_KJ00004976313/_pdf) with the [later pulmonary myxoid sarcoma](https://pubmed.ncbi.nlm.nih.gov/23252871/). The transcript spelling in the conclusion differs from the test result. Shared age, institution and authors do not prove a revised diagnosis. Neither the 5.8 years of disease-free follow-up nor the later fusion test can be transferred to the historical EMC report.

Use [checks](checks.csv) with [source keys](sources.json) and [coverage](coverage.csv). Page references in checks count PDF pages from one except where journal pagination is specified. Run `python check.py` offline or add the raw directory for retrieval checks.
