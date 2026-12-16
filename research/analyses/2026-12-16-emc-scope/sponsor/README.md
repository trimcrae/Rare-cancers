---
id: DOC-EMC-GEIS-END-20261216
title: When was the GEIS-52 expansion expected to finish?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate changes to the Stage 2 calendar from confirmed enrollment and completion.
scope: GEIS-52 sponsor calendars, Italian recruitment listing and national EU entries.
audience: [external reviewers, maintainers]
---

# When was the GEIS-52 expansion expected to finish?

**The sponsor extended its estimated Stage 2 recruitment period by 45 months.** Both calendars start in September 2019. The revised estimate accommodates enrollment after June 2024. It cannot establish how many people entered, when any particular cohort closed or how many people with EMC finished follow-up.

| Dated calendar | Recruitment | Implied end of recruitment | Follow-up | Estimated study end as printed |
|---|---:|---|---:|---|
| [Version 11, July 2021, PDF p. 2](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/af39e2b1-541d-43b6-89c1-055ea3532980/download#page=2) | 24 months | September 2021 | 12 months | September 2022 |
| [Version 12, December 2025, Spanish synopsis p. 1](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/b6420143-b15d-4e30-9970-f3d38a0d3f91/download#page=1) | 69 months | June 2025 | 12 months | June 2026 |

The [English protocol PDF p. 19](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download#page=19) matches the revised Spanish calendar. **The same file preserves a different estimate.** PDF p. 101, section 11.1, lists EMC as cohort 2 and retains 24 months under a version 11 footer. The two dated calendar tables provide the clearest comparison. The revision postdates even the implied June 2025 recruitment end, so this cannot establish when investigators decided on the extension or how sites implemented it.

## What closed?

- The [Italian Sarcoma Group listing](https://www.italiansarcomagroup.org/studi-clinici/) links ImmunoSARC2 to NCT03277924. The card updated 23 November 2026 says recruitment closed. That update supplies neither a closing date nor a participant count.
- The [Italian group's copy of version 8](https://www.italiansarcomagroup.org/documenti/immunosarc2-protocollo/) identifies Spain, Italy and the UK in Stage 2 on p. 61. Sections 11.6–11.8 on pp. 66–67 distinguish interim analyses by cohort from the final analysis at the last participant's last follow-up visit. The version 12 file repeats this on PDF p. 109, again with a version 11 footer. A cohort report alone cannot date that visit.
- EudraCT field E.8.8 in [Italy](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/IT) uses LVLS (last visit of the last subject). [Spain](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/ES) describes regulatory closure once data are ready for initial publication. F.4 in both entries gives the same planned international total of 75. Italy's 24 and Spain's 40 are country plans across diagnoses. None is an observed EMC count.

These records leave the [six-month analysis](../../2026-12-16-emc-context/landmark/README.md) unchanged. Next seek a dated final participant table by stage and cohort with a shared cutoff, alongside actual last follow-up and reasons for loss from assessment. Keep the manuscript unchanged pending that evidence.

## Reproduction and limits

[Question](plan.txt) · [Sources and hashes](sources.json). A search for ImmunoSarc on the Italian group's site located the listing and protocol. Spain's REEC lookup returned empty responses for the trial name and identifiers, an access limitation. This was a targeted check. AI inspected scanned PDF pages 1, 19, 101 and 109. Independent human verification remains pending.

Run `python -B check.py` for calendar arithmetic or supply a directory of files named by the source keys to check hashes, text and OCR with PyMuPDF, lxml and English Tesseract. OCR output may vary with software versions. Consult the cited pages for the original wording.
