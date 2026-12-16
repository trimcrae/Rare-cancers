---
id: DOC-EMC-RECURRENCE-HAND-20261216
title: What did the negative MRI after hand surgery miss?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate residual tumor from recurrence and test the references behind the hand reconstruction report.
scope: The three Terao cases, selected MRI and complication claims and potential overlap with other surgical series.
audience: [maintainers, external reviewers]
---

# What did the negative MRI after hand surgery miss?

**One patient with extraskeletal myxoid chondrosarcoma (EMC) still had tumor after the first operation even though no mass was visible on MRI.** Pathology found the remaining tumor at wider surgery. The edges of the second specimen were clear. No later local recurrence was reported during 64 months of follow-up. Further surgery addressed hand movement and bulky reconstructed tissue. Counting these operations as cancer recurrences would misrepresent this patient's experience.

[Terao et al., 2026](https://doi.org/10.1186/s12957-026-04247-0) is a retrospective report of three selected referrals after unplanned excisions. Japanese affiliations include Niigata University. Exact operation dates, consecutive enrollment and a unique treating hospital for each case are unspecified. Both excision accounts support the authors' EMC diagnosis for case 1. Molecular confirmation is unreported. The mention of adjacent bone and reconstruction does not establish a primary bone cancer.

## Reconstructing the three histories

Use Table 1 (page 6) for the MRI **after the initial excision**, Table 2 (page 7) for pathology at wider surgery and subsequent outcomes. The same scan is preoperative relative to the wider procedure. All three scans were negative for residual disease.

| Case | Findings at wider surgery | What followed |
| --- | --- | --- |
| 1, left hand EMC | Residual tumor, negative margins (page 2, Figs 1C and 2E) | Tendon release with flap thinning at eight months and two further debulking procedures mentioned. No local recurrence reported. |
| 2, right hand synovial sarcoma | Scar only (Fig 4) | Bone graft for nonunion. No recurrence or metastasis reported at six years, follow-up 74 months. |
| 3, right great toe synovial sarcoma | No residual tumor (Case 3, Fig 6) | Flap thinning at seven and eleven months. No local recurrence reported at four years, follow-up 53 months. |

Both negative imaging controls matched pathology. The report cannot establish an EMC test accuracy rate or treatment benefit. One functional revision within a year can coexist with further debulking. All three patients had additional surgery despite favorable function scores. The radiation delivered to removed grafts was separate from patient-directed adjuvant radiation. No lung-specific imaging outcome can be inferred from the disease-free labels.

**What needs checking.** Case 1 locates the first scan at metacarpals II and III (page 2), while Fig 1A identifies III and IV (page 3). They share the third bone and could describe different portions of the lesion. Resection of IV does not settle the original location. Preserve the disagreement in the printed descriptions and request independent reading of Fig 1 and its report before assigning a pair. For case 3 only, the abstract and Fig 6 give age 19 while the case narrative and Table 1 give 22. Unclear age reference dates and a two-year symptom history prevent resolution. The narrative describes degeneration at the interphalangeal joint while Fig 6E describes the metatarsophalangeal joint. Both could be involved.

## Checking the cited risks

- **Hand complications.** Page 8 cites only reference 31 for a 27–73% postoperative complication range. [Capanna et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4317421/) studied lower-limb implants. Of 278 hip or knee reconstructions, 200 had at least two years of follow-up. The four site counts total 200, with failures among shorter observations considered separately. The full text does not support that range for hand surgery. Withhold the range until a hand-specific source is found. This mismatch does not disprove the range.
- **Can the upper limit be rescued?** Nearby hand-specific references [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12523648/) and [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11552399/) both trace 73% to [Rohde et al.](https://pubmed.ncbi.nlm.nih.gov/20961705/). In that abstract, 19 of 26 patients receiving radiation had complications (73.1%, 29 events), compared with 3 of 29 after surgery alone (10.3%). This was an observational series covering 1993–2006. Neither a causal effect nor an EMC-specific risk follows. The matching number does not establish Terao's intended source. [Reference 28](https://pmc.ncbi.nlm.nih.gov/articles/PMC2525882/) also discusses hand complications but reports 60% in its series. The 27% lower end remains unresolved.
- **MRI.** Page 7 gives sensitivity 64–86.7% and specificity 57.9–93% for residual sarcoma. The [Davies abstract](https://doi.org/10.1007/s00330-003-2023-4) gives 64% and 93% among 104 interpretable reports out of 111. Its rounded metrics and 21 missed cases allow two integer reconstructions. [Gingrich Table 3B](https://pmc.ncbi.nlm.nih.gov/articles/PMC5180207/) supplies the other ends when uncertain scans are positive. Treating them as negative changes sensitivity from 39/45 to 26/45 (57.8%) and specificity from 11/19 to 17/19. The range depends on the reading rule. The [Japanese registry abstract](https://pubmed.ncbi.nlm.nih.gov/33549400/) reports surgical outcomes and does not supply a separate test table. Only abstracts were checked for Davies and the registry.

## Distinct patients and possible overlap

The two Seoul studies share Asan affiliations, unlike the Japanese report. [Ahn Fig 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10646632/) describes a woman with a back lesion, suspicious imaging and scar at surgery. [Park Table 3 case 4](https://doi.org/10.1186/s40644-023-00645-9) concerns a woman with a buttock primary and a later local recurrence. Neither illustrated case matches Terao's man with a hand primary. Four other EMC patients in Park lack equivalent detail. See the [surveillance analysis](../ultrasound/README.md) for remaining overlap limits.

Two EMC patients in Gingrich Table 1 cannot be located in the 64 paired assessments from its 76 patients. Two in [Tsuchie Table 1](https://doi.org/10.1159/000547333) are in a Japanese two-hospital series covering 1994–2023 with Akita and Sapporo affiliations. No patient-level link is established. The earlier [Oike series](https://pubmed.ncbi.nlm.nih.gov/31474143/) shares authors but required over ten years of observation and reports generic chondrosarcoma in its abstract. Do not infer EMC from this label or pool any of these counts.

## Verification and next check

This targeted AI comparison followed screening, with the imaging discrepancy already known. The [15 entries](checks.csv) include compatible results and unresolved questions. They are not independent errors or a prevalence sample. No human image review was performed. On December 16 the [source log](sources.json) covered the publisher HTML, PMC version 1 XML and PDF, repository listing, Europe PMC, Crossref and OpenAlex. No linked public correction, separate supplement or indexed citing paper surfaced for Terao in the checked records. Retrieval failures and indexing delays limit that observation. Next, independently compare pages 2–3 and 6–8 and identify the original hand complication series before reusing those figures.

Run `python -B check.py` for arithmetic and row checks, or `python -B check.py ../raw` with the local verification archive to add SHA-256 and source checks.
