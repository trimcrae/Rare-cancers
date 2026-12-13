---
id: DOC-EMC-DIAGNOSIS-ALIASES
title: Would a wider diagnosis search recover additional EMC labels?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check for alternate cancer names, ambiguous labels and coding omissions in public sample annotations.
scope: The earlier 466 Datahub clinical sample files and a separate set of 41 studies checked through the public portal API.
audience: [external reviewers, maintainers]
---

# Would a wider diagnosis search recover additional EMC labels?

**No additional explicit EMC synonym emerged in the fields screened.** A broader search does find more records. Calling all of them extraskeletal myxoid chondrosarcoma (EMC) would conflate different labels. In [the index study](../../2026-12-13-emc-cohort-labels/labels/README.md), eight rows with the generic MYCHS code also say Ewing Sarcoma. Those eight are separate from the ten EMCHS rows. Their detailed labels cannot adjudicate the underlying diagnosis.

| Sample records selected | 466 fixed files | Separate 41 live studies |
|---|---:|---:|
| EMCHS code | 105 | 15 |
| Extraskeletal Myxoid Chondrosarcoma name | 107 | 15 |
| MYCHS code | 16 | 5 |
| Myxoid Chondrosarcoma name | 11 | 5 |

[Joint counts by study](selectors.csv) show why these columns and rows cannot be added as distinct people. A single record can match by both name and code, and cohorts may overlap. The [API review](../../2026-12-13-emc-cohort-labels/api/README.md) found 13 distinct patient keys for the 15 EMCHS records in MSK-IMPACT 50K. A cell line is included in the fixed-file code total. No person-level linkage was attempted here.

## Checking other fields

The [portal dictionary](https://www.cbioportal.org/api/cancer-types?pageSize=5000) assigns different names to EMCHS, MYCHS, MCHS (mesenchymal chondrosarcoma) and MCS (metaplastic carcinosarcoma). In additional live fields, [one sarcoma study](https://www.cbioportal.org/study/summary?id=lms_msk_2026) contains two “Myxoid sarcoma, NOS” annotations. [A separate consensus field](https://www.cbioportal.org/study/summary?id=sarcoma_dfci_genie_2026) describes one atypical myxoid and spindle cell neoplasm. These labels lack enough information to assign EMC. A TEC fusion reference in a leukemia classification and the term chordoid meningioma also illustrate why word fragments alone are insufficient.

We revisited every [fixed sample file](../../2026-12-13-emc-cohort-labels/scope/README.md) and scanned fields after excluding identifier-like headings and dates. For the other 41 studies we checked the existing aggregate code, broad name and detailed name combinations. We retrieved all 41 sample attribute dictionaries and additionally searched 22 candidate attributes in 14 studies, selected for histology, subtype, classification, consensus or related context. These fields were not uniformly available. The [receipts](sources.json) specify each request, date and hash. The [plan](plan.txt) preceded the scan.

The [search](scan.py) used broad text fragments such as myx, chond and chordoid, plus abbreviations, gene names and morphology-code leads. We inspected the [38 distinct labels](terms.csv) returned across the [core search](core.csv) and [additional live fields](extra.csv). Counts in these two files are field occurrences. Multiple fields may describe the same record. No additional label is sufficient to establish an EMC case. The check cannot rule out unrecorded diagnoses, unrecognized spellings, information in unavailable fields, original pathology findings or alternate names in other sources.

Run `python scan.py` for aggregate checks. To recompute from files, append the path to the earlier cohort-labels analysis followed by directories holding the pinned STUDY_clinical_sample or STUDY/data_clinical_sample.txt files. Adding `--live` rechecks all 22 extra fields and fails if their byte hashes changed.
