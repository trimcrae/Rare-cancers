---
id: DOC-EMC-RECURRENCE-BRACHY-20261216
title: What happened to the two EMC cases in the Innsbruck brachytherapy series?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check the recurrence counts, time horizons, denominators and subsequent reporting of one mixed treatment series.
scope: The 35 included cases and all explicitly named EMC observations in the 2023 Innsbruck report, with selected linked statements.
audience: [maintainers, external reviewers]
---

# What happened to the two EMC cases?

**Neither of the two cases labeled extraskeletal myxoid chondrosarcoma (EMC) had a reported local recurrence during observed follow-up.** This follows by subtraction in [Dammerer et al.](https://doi.org/10.3390/cancers15102854), the Innsbruck high-grade sarcoma series from 2010–2016. Table 3 (page 6) lists both cases. In Table 4 (page 9), all nine cases outside the three largest histology groups had no local recurrence recorded. Four liposarcomas and one case each of two other diagnoses exhaust the six recurrences in the text.

The diagnostic labels have a histopathologic basis. No individual molecular confirmations, final margins, surveillance times, metastasis or vital status are available for the two cases. The investigators describe examinations every three months, including local MRI and trunk CT, with surgery and intraoperative radiation as the treatment setting. Clinical or radiologic follow-up of at least two years was required. No case-specific imaging schedule or dates can be reconstructed. There is no evidence here for an EMC treatment effect.

## Two percentages are switched

The [publisher PDF](https://www.mdpi.com/2072-6694/15/10/2854/pdf) and [archived text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10216760/) agree on the discrepancy. The same issue appears in both abstract and Results. Count one root issue in reporting of **other sarcoma types**.

| Histology | Patients and local recurrences, Tables 3–4 | Abstract and Results | Supported proportion |
|---|---|---:|---:|
| Liposarcoma | 4 of 11 | 36% | 36% |
| Undifferentiated pleomorphic sarcoma (UPS) | 1 of 9 | 17% | 11% |
| Myxofibrosarcoma | 1 of 6 | 11% | 17% |

The paper specifies proportions for recurrence rates, names exactly one recurrence for each of the last two diagnoses, and gives their denominators twice. No alternative risk period is specified for the prose. Even a standard Kaplan–Meier cumulative failure estimate for one event among six cannot fall below 1/6 by censoring some cases before that event.

## A check on the time scale

**Keep 82.9% local control and 94% survival as reproducible crude proportions.** At the end of unequal observation periods, 29/35 had no reported local failure and 33/35 had no reported death. Statistical Analysis (page 5) distinguishes rates as proportions from time estimates calculated with Kaplan–Meier. The two end percentages should not be extracted as fixed-time or actuarial estimates.

A bound illustrates the difference. Assume all 35 entered at the index operation, the reported median follow-up of 3.8 years is the ordinary median of time to last contact or death, and the six recurrence times and two death times use that origin. There can then be at most 17 people under observation after the median. Take the reported ordering of the two medians as valid. Use ordinary Kaplan–Meier with no delayed entry and remove people from the risk set after the first relevant event or censoring.

- If 3.9 years is the ordinary median among six local failures, at least three failures occur later than 3.8 years. Kaplan–Meier control is highest when the first three occur without earlier censoring and all 17 possible patients remain at risk just before the late failures. The upper bound is (32/35) × (14/17) = **75.3%**. Additional early censoring or more late failures only lower it. Even using only the latest event at 4.8 years gives an upper bound of (30/35) × (16/17) = **80.7%**.
- The two deaths occurred 2.6 and 3.9 years after surgery. The corresponding upper bound for overall survival after both is (34/35) × (16/17) = **91.4%**.

These are conditional ceilings, not proposed replacements. Different origins, a different population for the observation median, nonstandard rounding or a different definition of follow-up require a fresh calculation. No curve, individual event data, risk table or explicit median algorithm resolves these alternatives. At two years, 94.3% control agrees with 33/35 and both known deaths occurred later. Complete follow-up through the landmark is an assumption consistent with eligibility. The 80% and 66% progression-free figures can be reproduced by adding the displayed local and distant event proportions with no overlap. The overlap and treatment of deaths remain unknown.

## Who is in the denominator?

- **Exclusions.** Figure 4 gives 89 records, then 54, 44 and 35 after removing 35 without sufficient follow-up, ten deaths and nine low-grade diagnoses. The timing of the excluded deaths is missing. Restrict any survival statement to the retained sample. Do not count the excluded deaths again.
- **Radiation.** Methods require both intraoperative and external radiation. Results give 30 postoperative and three preoperative external courses. Two received no external course. Table 4 labels all 33 adjuvant. Its 5/33 local failures among combined treatments would be 5/30 for postoperative treatment alone if the narrative fully specifies exposure. Which of these groups included the EMC cases remains open.
- **Disease at entry.** Four recurrences treated at baseline differ from the six local failures observed afterward. Methods exclude intralesional surgery with gross remnants. Two operations with visible residual disease (R2) are recorded, both with subsequent local failure. Their operative approach and any interval clearance are unspecified. Persistent disease and new recurrence cannot be separated for those two. A further patient has no recorded margin and a recorded recurrence despite a row labeled lost to follow-up.
- **Sites.** A cohort described in Methods as extremity tumors includes 28 limb, five retroperitoneal and two superficial trunk cases in Table 4. Limb control was 25/28, or 89.3%. The 90% in Discussion fits 27/30 including trunk. Figure 5 shows seven percentages that cannot all arise from integer counts of at most 35 cases using nearest-percent rounding. The first feasible denominator is 82. That calculation tests a unit assumption and does not identify the actual source population.

## Sources and later use

The [plan](plan.txt) follows the rank 5 screening signal. The [26 tests](checks.csv) include compatible results and conditional concerns. All readings are by AI. Independent human review should compare pages 1, 3–7 and 9–10 and verify the time definitions before reuse. These selected findings do not clear the remaining claims or establish a literature-wide frequency.

On 16 December 2026, the [publisher history](https://www.mdpi.com/2072-6694/15/10/2854/notes) listed a PDF of record from 21 May 2023 and subsequent HTML updates. The current HTML retains the discrepancy. Publisher and PMC PDFs are byte-identical. No linked public correction appeared in [PubMed](https://pubmed.ncbi.nlm.nih.gov/37345191/), the PubMed title search, Crossref relations or Crossref updates. There was no separate supplement in the PMC file list or XML. The data availability statement cites privacy. The publisher XML route returned a download page. The targeted ClinicalTrials.gov search returned no matching registration. None of this proves that no other information exists.

The Innsbruck and author searches found a [2003 series](https://doi.org/10.1007/s00066-003-1063-7) predating this recruitment, a [systematic review](https://doi.org/10.3390/cancers15041133) and a [leiomyosarcoma study](https://doi.org/10.21873/anticanres.15949) that could overlap for another histology. Their abstracts do not give additional data on these two EMC cases. No cohorts were pooled.

OpenAlex identified six potential citing records. PubMed linked three with publicly inspectable full text. OpenCitations supplied a cross-check and the Europe PMC citation route timed out.

- [Xu et al.](https://doi.org/10.7150/jca.100678), Discussion paragraph 2, ref 25, repeats the two-year and margin rates correctly. It describes limb preservation across 35 cases and mentions additional radiation without specifying exceptions. Keep the primary site and treatment counts visible.
- [Neu et al.](https://doi.org/10.3390/jcm13247550), Discussion paragraph 4, ref 37, cites brachytherapy background. [Riggenbach et al.](https://doi.org/10.1016/j.adro.2026.102097), Background paragraph 2 and Discussion paragraph 1, ref 21, discusses technique and series size. None of the four inspected passages repeats the switched percentages.
- Full citation contexts remain unavailable for [Walker et al.](https://doi.org/10.1002/jso.27526), [Hale et al.](https://doi.org/10.1016/j.brachy.2025.06.003) and an [ICU thesis](https://doi.org/10.15581/10171/118495) that may be an index artifact. Do not classify their use from metadata.

Run `python -B check.py` for arithmetic and ledger integrity, or supply the folder of [receipt-keyed files](sources.json) to check hashes, source tables, cited passages and PDF text with pdftotext. Figures 4 and 5 were read visually from archive images. The code tests the transcribed values and verifies file hashes. It does not read the image labels automatically. Reopen when a risk table, treatment listing, additional full citing passage, or public correction is available. Keep the subtype correction in the mixed-cohort stream, with the two reported EMC outcomes as a separate check. No standalone efficacy paper is supported.
