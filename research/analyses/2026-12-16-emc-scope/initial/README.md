---
id: DOC-EMC-GEIS-INITIAL-20261216
title: How many patients did the original IMMUNOSARC cohorts report?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate the shared dose study from the two original phase II cohorts.
scope: Published enrollment in the original GEIS-52 study and its relation to NCT03277924.
audience: [external reviewers, maintainers]
---

# The original trial reported 108 treated entries

**The two reports of sunitinib plus nivolumab account for 16 people in dose finding, 52 in the soft tissue cohort and 40 in the bone cohort.** Both describe the first group as shared. The only four reported cases of extraskeletal myxoid chondrosarcoma (EMC) were among the 52. The papers support separate groups, but they do not provide a participant-level reconciliation with [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT03277924).

| Group | Assessed | Excluded | Entered treatment | What the scan counts mean |
|---|---:|---:|---:|---|
| Shared phase Ib | 19 | 3 | 16 | 14 evaluable for response |
| Soft tissue phase II | 72 | 20 | 52 | 49 received both drugs, 46 evaluable by RECIST |
| Bone phase II | 46 | 6 | 40 | 40 received both drugs and had local evaluations, 38 had images for central review |

The [soft tissue paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) reports 91 assessed from 31 May 2017 to 18 April 2019, 23 excluded and 68 enrolled and treated across both phases. Subtract Figure 1, which covers only phase II, to derive the first two phase Ib cells. The two dose groups of six and ten also sum to 16. Figure 2 combines 14 and 46 evaluable patients. Three of 52 never received nivolumab. In Table 1 the lead-in includes two osteosarcomas and one chondrosarcoma despite the broad soft tissue label in Results.

The [bone paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11694334/) explicitly assigns the prior shared phase Ib to the earlier report. Its own phase II screening ran 27 November 2017 to 23 November 2018. Figure 1 shows 40 in both safety and per-protocol groups. Table 1 accounts for all 40 with 17 osteosarcomas, 10 conventional and four dedifferentiated chondrosarcomas, eight Ewing sarcomas and one undifferentiated pleomorphic sarcoma. [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11694334.1/CNCR-131-0-s001.docx) lists EMC as eligible under **soft tissue**. None of the 14 bone chondrosarcomas can be counted as reported EMC. The earlier paper identifies one overall partial response in a person with EMC. It does not specify which lesions shrank. [The prior figure audit](../../2026-12-14-emc-lung-growth/mixed/README.md) explains why the four cases do not establish a lung response rate.

## Could anyone have been counted twice?

The [phase I abstract](https://doi.org/10.1200/JCO.2018.36.15_suppl.11515), read via [OpenAlex](https://openalex.org/W2890515735), dates the 16 to May–October 2017, before bone phase II screening. Its diagnostic labels differ slightly from the final centrally reviewed table, including one extraskeletal osteosarcoma. Neither source labels that case EMC. The [bone abstract](https://doi.org/10.1200/JCO.2020.38.15_suppl.11522) gives November 2017–December 2018 for inclusion, a month later at the end than the paper's screening dates. The same trial, phase, drugs, count, sex split and histology totals support a single cohort. Neither abstract adds participants. The [2019 soft tissue abstract](https://doi.org/10.1093/annonc/mdz283.002) was identified by title only. No additional count was assigned. The [correlative report](https://doi.org/10.1158/1078-0432.CCR-24-1782) describes tests on trial participants and provides no basis to add new enrollment.

Both [soft tissue supplementary methods](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf) and bone Table S1 exclude prior anti-PD-1 treatment, making re-entry after nivolumab unlikely. [Protocol v8](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download#page=31) §4.2.1 agrees but postdates recruitment. This cannot by itself exclude administrative rollover or establish every lead-in exposure.

* If all 108 entries count once, **89** of the registry's 197 remain for other groups.
* Taking the first paper's 68 as distinct and holding diagnosis fixed, even allowing all three bone cases to recur in the second paper leaves **105** distinct and room for **92** others.
* Excluding the entire lead-in leaves **92** phase II entrants and room for **105** others. This tests whether the registry counted only phase II. The registered start of 31 May 2017 coincides with the shared study's start, which alone cannot settle inclusion.

These are conditional calculations. Compare against a dated sponsor flow separating phases and later cohorts, including which contributed to the June 2024 completion record. Keep the subsequent EMC expansion separate.

## Verification

An AI review checked both reports, figures and supplements. It awaits human verification. [Sources](sources.json) records searches, original downloads, prior public snapshots, hashes and failed routes. PubMed returned seven records. OpenAlex and Crossref supplied conference leads. No exhaustive search is implied. Run `python check.py` for arithmetic or `python check.py RAW_DIRECTORY` for byte checks and selected text assertions on the original snapshots named by manifest key (requires pdftotext). The figure counts were read visually and are not automatically extracted. A later live download can differ.
