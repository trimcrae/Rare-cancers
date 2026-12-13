---
id: DOC-EMC-US-RESULTS-SCREEN
title: "Searching all posted ClinicalTrials.gov result labels for EMC"
level: L3
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: "Find EMC participants in trials whose protocols do not advertise the diagnosis."
scope: "ClinicalTrials.gov v2 posted results and selected publication checks."
audience: [external reviewers, maintainers]
---

# EMC in trials with mixed diagnoses

**Searching result tables turned up one EMC participant in a preoperative trial missed by a disease-name search.** A central pathology review identifies the diagnosis. The public results put limits on what happened in the group. They cannot tell us whether the drugs helped that person.

## What the small group tells us

[NRG-DT001, NCT03217266](https://clinicaltrials.gov/study/NCT03217266?tab=results) tested navtemadlin alongside radiation before surgery. Among 34 participants with baseline information, the central histology table records one extraskeletal myxoid chondrosarcoma (EMC). It appears in Group I (wild-type TP53), cohort A (extremity or body wall), dose level 1. The group has three people. The total column repeats this case.

The registry defines the baseline population as eligible participants who started treatment. The pathology analysis adds a requirement for central review of the surgical specimen. All three in that same labeled group were assessed at surgery. **If the membership is unchanged**, the EMC specimen must fall below 50% necrosis (the fraction of tumor tissue that was dead). Two specimens were below 25% and one was 25–49%. No specimen met the study’s definition of complete pathologic response, 100% necrosis. The exact category for EMC is unknown. Local failure occurred in one of three and cannot be assigned to any diagnosis.

The [2022 conference report](https://doi.org/10.1200/jco.2022.40.16_suppl.11521) reports four enrolled at this level, three wild type, three of three completing surgery and zero of three dose-limiting toxicities. The registry likewise reports zero in that toxicity group. Absence of that specific toxicity does not imply safety. Six outcomes, including tumor volume change, were unposted. The [2025 preliminary efficacy abstract](https://doi.org/10.1016/j.esmorc.2025.100102) was identifiable in Crossref but its text was unavailable here. **Check the full report before publication.** This uncontrolled combination and surgical endpoint cannot isolate drug efficacy or establish response by imaging. No case-level treatment recommendation follows.

## Seven explicit matches in posted results

| Study | What the result fields establish |
|---|---|
| [NCT00642941](https://clinicaltrials.gov/study/NCT00642941?tab=results) | R1507, the previously identified standalone group. No confirmed WHO responses among 11. The week-18 interpretation remains uncertain. |
| [NCT03217266](https://clinicaltrials.gov/study/NCT03217266?tab=results) | One centrally classified EMC in the mixed group above. |
| [NCT02564900](https://clinicaltrials.gov/study/NCT02564900?tab=results) | DS-8201a. The spelling “extraskeletal myxoide chondrosarcoma” identifies one enrollee in a pooled 23-person category. The [October review](../../../autonomy/fresh-discovery-2026-10-05-round9/endocrine/native_tdxd_public_clinical_linkage/REPORT.txt) already documented uncertain treatment receipt and outcome linkage. Seven endpoint mentions repeat this one observation. |
| [NCT02601950](https://clinicaltrials.gov/study/NCT02601950?tab=results) | Tazemetostat, cohort 3. EMC appears among possible diagnoses. There were 32 participants in the pooled response analysis. The EMC count and response remain unknown. [Earlier abstract](https://doi.org/10.1093/annonc/mdy299.010) text unavailable here. |
| [NCT00501059](https://clinicaltrials.gov/study/NCT00501059?tab=results), [NCT01039376](https://clinicaltrials.gov/study/NCT01039376?tab=results), [NCT01994720](https://clinicaltrials.gov/study/NCT01994720?tab=results) | Serious adverse-event terms in unrelated trials. Each lists one affected participant. These entries cannot establish verified EMC diagnoses, treatment for EMC or causation. Do not sum overlapping total columns. |

[NCT01638013](https://clinicaltrials.gov/study/NCT01638013?tab=results) separately lists an adverse event called extraskeletal chondrosarcoma without the myxoid qualifier. We excluded unspecified diagnoses, other sarcomas, gene measurements without a diagnostic link and abbreviation collisions. See [local group keys, denominators and unposted endpoints](groups.csv).

## How the search worked

The [September census](../../../literature/emc-census-2026-09-12/REPORT.md) established R1507. On December 13 we asked whether looking beyond explicit protocol names could recover more trial outcomes. We required a linked enrollment count or an identifiable outcome group. All matching registries were retained for review, including negative and ambiguous hits.

* The December 11 API snapshot had **81,416 studies with posted results**. Two paginated passes returned identical unique NCT sets. One covered result group labels, measure, class and category titles and descriptions. The other covered comments, analysis text, adverse-event terms and notes. The exact fields are in [page receipts](sources.json). This was a text screen. It does not cover every possible field, uploaded documents, participant data, unpublished results or unnamed mixed cohorts.
* We also checked full results sections for 2,603 broad sarcoma, soft-tissue and related keyword hits. A [separate targeted query](protocol.csv) including eligibility text and abbreviations found 76 records. Of these, 16 had diagnostic text only in the protocol and R1507 had an EMC response group. The remaining 59 included acronym collisions and nonspecific search matches. A protocol match can indicate inclusion or exclusion.
* Searches included myxoid and myxoide, chondrosarcoma, extraskeletal variants, chordoid sarcoma, EMC, EMCS, ESMC, NR4A3 and fusion-related fragments. [All 159 flagged studies](review.csv) have [matched field contexts](hits.csv). The seven explicit hits refer to the result text only. Other names and spelling errors could escape detection. Enrollment cannot be inferred from eligibility or coded events. Related papers and registries can overlap.

## Replay

Use Python 3 with the standard library. The first command downloads pages sequentially, caches them compressed and checks hashes after decompression. Omit `--fetch` for offline verification. Pagination tokens and live content can change. In that case rerun the queries from page one, review changed records and preserve the prior snapshot.

```
python3 screen.py /tmp/emc-registry-cache --fetch
python3 evaluate.py /tmp/emc-registry-cache
python3 review.py
```

The receipt file also lists supplementary PubMed and Crossref searches and inaccessible DOI routes. Their interpretation is manual. No messages were sent.
