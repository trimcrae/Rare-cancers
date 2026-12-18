---
id: DOC-EMC-PREPRINT-20261218
title: Four versions of one computational study
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate modelled frequencies from observed patient data and preserve revision history.
scope: Partial AI review of four Qeios reports. No full audit or independent human verification.
audience: [external reviewers, maintainers]
---

# Four versions of one computational study

McRae's [27 August](https://doi.org/10.32388/VL3LJR), [4 September](https://doi.org/10.32388/VL3LJR.2), [8 September](https://doi.org/10.32388/VL3LJR.3) and [15 September 2026](https://doi.org/10.32388/VL3LJR.4) preprints describe one analysis. The fourth title shifts attention to computational results. Keep all four version records and count each underlying question once. None supplies clinical validation.

[Panagopoulos et al.](https://pubmed.ncbi.nlm.nih.gov/12378528/) reported 18 cases. [Huang et al.](https://pubmed.ncbi.nlm.nih.gov/36948401/) reported 58, of which three lie outside the two groups used in the numerator. Combining the abstract counts recovers the stated 68.4%. No integer count out of 58 rounds to that value. The reported range is consistent with weighting separate Wilson limits while holding the larger cohort's group shares fixed. This reconstruction cannot identify the original implementation. The authors expressly disclaim a confidence level. Publication years differ by 21 years. The claimed interval between specimen collections remains unverified.

Versions 2–4 repeat a count from [Chen et al.](https://pubmed.ncbi.nlm.nih.gov/41755350/) that fits a specific fusion pair but invites a broader reading. This is the same ambiguity as check rerecent-09 in the earlier variants audit. It does not warrant a new conflict or any change to patient care.

## What changed

The Data Availability sections refer to an earlier withdrawn analysis. They do not establish withdrawal of any of these four reports. Version 1 cites [the first archive](https://zenodo.org/records/22061075) and versions 2–4 cite [a later archive](https://zenodo.org/records/22229096). Both returned HTTP 403 on the record and API routes. The revision notes attached to versions 3 and 4 qualify a temperature interpretation and cell-model correspondence. The four Qeios CSVs have two distinct file hashes, split between versions 2 and 3. Removing comment lines leaves identical bytes across all four. This supports continuity of the published data rows alone.

Reopen when archive provenance can be checked. Full cohort dates, remaining citations, publication notices, visual and table checks and other results remain pending. No pooled error estimate or manuscript conclusion follows from these partial checks.
