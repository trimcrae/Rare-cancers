---
id: DOC-EMC-CABO-ARCHIVE-20261216
title: The cabozantinib registry window predates reported study completion
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check whether the registry window resolves the duration of a response in EMC.
scope: Two versions of NCT01755195, two protocol versions, consent and the study report.
audience: [external reviewers, maintainers]
---

# The registry window was already there while the study was active

**The final registry update gives no new duration for the person with EMC whose chest scans improved.** The response assessment window of approximately 86 months and three days appeared before the study ended. It survived a change in study status and the replacement of the estimated end date with an actual one. It cannot tell us how long that person responded.

| Field | [Archived XML record](https://datasets-server.huggingface.co/filter?dataset=marianna13/clinical_trials&config=default&split=train&where=%22filename%22%20%3D%20%27NCT0175xxxx%2FNCT01755195.xml%27&length=1) | [ClinicalTrials.gov record](https://clinicaltrials.gov/api/v2/studies/NCT01755195) |
|---|---|---|
| Last posted update | 29 Dec 2022 | 3 Jan 2024 |
| Status | Active, closed to new enrollment | Completed |
| Primary completion | 30 Sep 2020 | 30 Sep 2020 |
| Study completion | 16 Oct 2023 expected | 11 Sep 2023 actual |
| Protocol date | [18 Mar 2021](https://cdn.clinicaltrials.gov/large-docs/95/NCT01755195/Prot_SAP_000.pdf) | [12 Jul 2023](https://cdn.clinicaltrials.gov/large-docs/95/NCT01755195/Prot_SAP_002.pdf) |

Results first appeared on 16 September 2021. Both snapshots give 55 participants starting, 42 completing and 13 not completing. One did not receive treatment. All seven reported outcome titles, time frames, units, analyzed numbers and 11 numerical results with available limits match. This includes 11.1% objective response and 49.3% progression-free at six months among 54 people. Neither snapshot has a response duration endpoint. The response and adverse event sections both use the approximate interval from consent to leaving the study. The 1,076 days between primary and final completion cannot be assigned to a particular person.

## Can 99 cycles fit the study calendar?

Yes. From study start on 15 January 2013 to the [article's cutoff](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/PMC8776602.2.pdf#page=5) on 1 October 2020 there were 2,816 elapsed days. The reported 99 cycles would take 2,772 days at 28 days each. This leaves 44 days for a later start and delays combined under that convention, with a possible day difference from inclusive counting. Even allowing 31 days per month, 86 months plus three days would cover only 2,669 days. Treating this approximate field as a hard upper bound for every patient's time on treatment would conflict with the nominal schedule.

Both protocols allow delayed cycles (p. 57), specify assessments every four cycles after three years and confirmation four weeks after the first response (p. 59). Both start response duration when response criteria are first met, ending with documented recurrence or progression (p. 65). The [2021 consent, p. 4](https://cdn.clinicaltrials.gov/large-docs/95/NCT01755195/ICF_001.pdf#page=4) also gives a 16-week late scan schedule. These documents postdate the article's cutoff. They cannot establish the exact earlier schedule or actual scan dates. Censoring or a different reporting window could explain a shorter duration than simple cycle arithmetic suggests. Seek dated assessments or the rule for the ongoing participant before inferring a duration or alleging error.

## Reproduce and extend the check

[Plan](plan.txt) · [Source receipts](sources.json) · [Outcome extract](reported.json). Run `python -B check.py` for the arithmetic and extract checks. Add the raw cache directory to compare both XML copies, the current registry, PDF passages and source hashes using pdftotext. Each extract row holds title, time frame, units, denominator and ordered triples of value and lower and upper limits. Missing limits are null.

On 16 December 2026 the registry history API was inaccessible. Public dataset searches located two copies of the same XML processed on 20 September 2023. [The second copy](https://datasets-server.huggingface.co/filter?dataset=chemNLP/clinical-trials-v2&config=default&split=train&where=%22filename%22%20%3D%20%27NCT0175xxxx%2FNCT01755195.xml%27&length=1) has an identical XML hash. These are mirrors of one trial record. Both query services flag partial coverage. Search by replacing the first four digits in the folder and the full trial ID in the filename. A miss cannot exclude a record. AACT and fuller history datasets required account access, and earlier TREC trial data predate results. The first results version and intervening edits remain unverified. No human review.
