---
id: DOC-EMC-SAFE30-20261218
title: Which accounts may describe the same fatal encephalitis?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Trace overlapping histories, trial safety denominators and diagnostic claims.
scope: Seven partial AI reviews. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# Which accounts may describe the same fatal encephalitis?

The [AJCP abstract extract](https://api.openalex.org/works/https://doi.org/10.1093/ajcp/aqw162.013) and the [clinical report, pp. 118–120](https://pmc.ncbi.nlm.nih.gov/articles/PMC5759826/) likely describe one man aged 46 with metastatic EMC, anti-Hu antibodies and fatal limbic encephalitis during PD-1 treatment. They share an author and an unusual clinical course including autopsy. The first account mentions death within days and additional antibodies. The second records death eleven weeks after presentation and negative initial CSF tests for GAD65 and voltage-gated potassium channel antibodies. Admission, specimen and assay may differ. Obtain the [original abstract](https://doi.org/10.1093/ajcp/aqw162.013) including results before reconciling. The clinical paper reports pre-existing serum anti-Hu and expressly leaves drug causation uncertain.

**Use stable disease with 18% reported shrinkage.** The case names [NCT02383212](https://clinicaltrials.gov/study/NCT02383212). The [trial publication](https://pubmed.ncbi.nlm.nih.gov/31796520/) cites it in reference 9. Its [appendix, Figure 4 on p. 13](https://ndownloader.figshare.com/files/39928454#page=13) plots a myxoid chondrosarcoma patient on monotherapy with stable disease near month two. Hold as likely overlap pending the citing passage and subject mapping. The responder with 79% reduction has myxofibrosarcoma. In Table 2, grade ≥3 treatment-emergent events resulting in death at 10 mg/kg affected one of six (16.7%). The printed 1.67% fits the entire 60-person escalation cohort. This mixed safety issue cannot establish an EMC mortality rate. The case received 3 mg/kg. Recover the safety window before interpreting zero deaths in that column. The [case supplement](https://pmc.ncbi.nlm.nih.gov/articles/instance/5759826/bin/supp_the2017-0344_onco12309-sup-0001-suppinfo01.pdf) with tumor imaging and staining remains unavailable here.

## Pediatric reports

[December 2010 e24](https://doi.org/10.1016/j.tripleo.2010.07.059) and [January 2011 e50](https://doi.org/10.1016/j.tripleo.2010.09.050) have different publication identifiers. Neither Crossref deposit supplies authors. [Reference 17 and the citing sentence](https://pmc.ncbi.nlm.nih.gov/articles/PMC6485760/#R17) point to e50 and death after one year despite radiation. Compare [Romañach et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5474342/), a boy aged 13 with a masticator space mass and similar outcome. Do not count distinct deaths or merge records without both abstract pages. The trailing XML digits remain unsafe as a PMID, as previously checked in drugcourse-42.

## Thigh case

The [2024 article, C-91](https://pacificejournals.com/journal/index.php/apalm/article/download/3332/2168#page=4) assigns t(9;22) to both TAF15 and EWSR1. **Use t(9;17) for the TAF15 example.** [Original molecular evidence](https://www.nature.com/articles/1203155) identifies RBP56 on chromosome 17. [Agaram et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/) connect the older names to TAF15 and NR4A3. The patient's diagnosis rests on pathology and staining. Follow-up without recurrence or metastasis has no duration. [Reference 10](https://ar.iiarjournals.org/content/32/8/3345.full) uses a broader disease label in the cartilage passage. [Reported chemotherapy responses](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) qualify the blanket inactivity statement. Trace the textbook passages and other background citations before closing this report.

## Verification limits

[Checks](checks.csv) and [section coverage](coverage.csv) retain separate records and root groups. [Receipts](sources.json) give URLs, time, status, byte count and SHA-256. Status 0 denotes transport failure. The temporary signed query from the trial appendix redirect was removed. HTTP success includes some interstitials. No matching correction surfaced in Crossref relations and updates, OpenAlex retraction indicators or the Europe PMC title search (err). This search cannot exclude unlinked notices. The registry snapshot last updated in January 2020 had no posted results. Obtain accessible journal copies for missing content and repeat notice checks at synthesis.

Run `python3 check.py` offline or append the raw directory path to verify receipts and source anchors.
