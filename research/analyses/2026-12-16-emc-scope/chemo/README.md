---
id: DOC-EMC-GEIS-CHEMO-20261216
title: Was GEIS-52 treatment still underway after June 2024?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check completion and enrollment against direct reports of the chemotherapy groups.
scope: Stage 2 cohorts 7A, 7B and 8 of GEIS-52.
audience: [external reviewers, maintainers]
---

# Was GEIS-52 treatment still underway after June 2024?

**Yes. Four people in cohort 7A were still receiving trial treatment on January 9, 2025.** The [US record](https://clinicaltrials.gov/api/v2/studies/NCT03277924) lists June 30, 2024 for actual primary and study completion. Its last update was posted in August 2024. An analysis conducted later could simply describe earlier data. The evidence here is the explicit treatment status at the later cutoff. A narrower reporting scope, continued access after assessments ended, or an outdated entry could help explain the difference. The report alone cannot establish the formal last visit date or which participants the registry counted.

## Group counts

- **7A, undifferentiated pleomorphic sarcoma (UPS).** The [journal report](https://doi.org/10.1158/1078-0432.ccr-26-0032) identifies cohort 7A, NCT03277924 and EudraCT 2016-004040-10 in Methods. The [full report](https://zenodo.org/records/23341617/files/Safety%20and%20Efficacy%20of%20Epirubicin,%20Ifosfamide,%20and%20Nivolumab.pdf) on pp. 2158–2159, Figure 1 and Results shows 16 enrolled from January 2022 through June 2024, all treated and assessable. At cutoff four remained on treatment and 12 had stopped. Count the [conference abstract](https://doi.org/10.1200/jco.2025.43.16_suppl.11514) once with the paper given the same trial, dates, number, sex distribution and epirubicin, ifosfamide and nivolumab regimen.
- **7B, leiomyosarcoma (LMS).** The [2023 abstract](https://doi.org/10.1200/jco.2023.41.16_suppl.11502) explicitly identifies 7B and reports 20 enrolled and treated from January 2022 through February 2023, 16 then assessable. The [journal abstract](https://doi.org/10.1200/jco.24.00358) reports 24 enrolled and treated through July 2023 and 23 assessable after one dosing exclusion. Both reports link to NCT03277924 and describe the same phase Ib regimen of doxorubicin, dacarbazine and nivolumab and one dosing exclusion. Treat them as updates. Both [PubMed](https://pubmed.ncbi.nlm.nih.gov/39356980/) and the publisher's Crossref abstract give **January 2002** as the later report's start. These are two copies of a claim. That date predates the trial's 2017 start and the January 2021 protocol revision adding the groups. Leave it unresolved.

The two different diagnoses and regimens give **16 + 24 = 40** reported enrollments, or **36** using only the earlier LMS report. The [protocol](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download) version 12, pp. 5–6 and 25–26, describes up to 40 with potentially 20 per group. The US description gives 10–20 each. The reported LMS number exceeds 20 even among assessable patients. Reasons remain open. Avoid assuming a protocol violation or truncating observed counts at the plan.

Stage 1 allowed UPS and osteosarcoma. The US exclusion criteria for groups 7 and 8 bar prior anti-PD-1 therapy, making repeat enrollment after earlier nivolumab unlikely if applied. Screening alone or earlier treatment without nivolumab would require separate checks. Patient-level deduplication remains unavailable. The UPS Data Availability statement restricts public sharing. These other cancers contribute no EMC outcome observations.

## What remains open

**8, metastatic osteosarcoma.** The 43 in the protocol is a plan for two phases of MAP chemotherapy with nivolumab. No assignable enrollment count surfaced. Earlier sunitinib plus nivolumab studies, other partners such as nab-sirolimus or azacitidine, and preclinical work do not answer this question. Keep the count unknown.

On December 16, 2026, searches included PubMed by trial and by drug, histology and investigators (eight combined unique records), PMC, Crossref reports and update links, OpenAlex titles and wider queries, and ClinicalTrials.gov. The osteosarcoma intervention query for nivolumab and methotrexate returned only the umbrella record. None of seven OpenAlex title hits for nivolumab and osteosarcoma supplied this count. See [query receipts](sources.json) including unsuccessful requests, Zenodo, the five UPS supplement files, and LMS full-text attempts. No linked Crossref updates surfaced for either journal article. Access errors and incomplete indexing limit coverage, including Europe PMC and the LMS publisher PDF. The LMS comparison uses published abstracts. This is an automated source check pending human review.

Run `python check.py` for arithmetic and receipt structure. With frozen files named by receipt key and Poppler, `python check.py /path/to/raw` also checks hashes, links, dated statements and search counts. Next seek a sponsor flow table specifying each cohort's accrual, cutoff, and treatment after June 2024, particularly whether 8 opened and how 7B's additional enrollments were classified.
