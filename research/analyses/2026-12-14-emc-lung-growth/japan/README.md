---
id: DOC-EMC-TRABECTEDIN-SCAN-CLOCK
title: When did the measured lung tumors begin to grow again?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test the timing of size changes and whether the Japanese trial supplies a prior growth rate.
scope: Both EMC cases in the comparative Japanese trial and related publications.
audience: [external reviewers, maintainers]
---

# When did the measured lung tumors begin to grow again?

**The upturn in the graph appears before the end of treatment.** [Morioka and colleagues, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/#Fig2), show the sum of selected lung tumor diameters in one person with extraskeletal myxoid chondrosarcoma (EMC). After a reported 27% decrease at four months, the sum rose a little at the next scan and then substantially by roughly 7½ months. Three more trabectedin administration marks follow the first rise. One clearly follows even the larger rise. The last picture, taken after the final dose, is only part of that story.

| Months on the graph | Approximate sum in mm from the graph | Relation to treatment symbols |
|---|---:|---|
| 0 | 38.3 | Before the first dose. Table 1 gives 38.4 mm. |
| 0.9 | 37.0 | After the first dose |
| 2.0 | 33.0 | After the second |
| 2.9 | 33.0 | After the third |
| 4.1 | 28.3 | After the fourth, smallest plotted sum |
| 5.6 | 30.7 | After the fifth, still below entry |
| 7.5 | 44.0 | Near the seventh, exact order unclear |
| 9.2 | 57.7 | After the eighth, reported 50% above entry |

The average change was about **−2.5 mm per month** from entry to the smallest point, then **+4.6 mm per month** from there to the marker near month 7½. These are slopes between plotted visits selected after seeing the curve. The graph cannot date a biological turnaround. It does not measure tumor volume, each nodule separately or growth before entry.

Moving each point center by up to two pixels and the four axis anchors by one pixel independently gives ranges of −2.88 to −2.06 and +4.07 to +5.20 mm per month. The first small rise from the minimum remains positive under that test, about **1.0 to 3.7 mm**. This measures reading uncertainty only. Clinical measurement variability could account for the small rise. It falls short of both the 5 mm and 20% target-sum progression criteria under [RECIST 1.1](https://doi.org/10.1016/j.ejca.2008.10.026). The next rise clears both relative to the minimum. Table 2 gives central progression-free survival of 7.4 months, treatment duration of 8.9 months and a best response of stable disease. The reason for progression or the timing of the treatment decision cannot be recovered.

## Why the apparent comparison with the preceding period fails

[Both EMC entries in Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) were assigned trabectedin. Subject 1 had a 1% best decrease, without a lung target designation. Subject 2 is the only lung curve here. Eligibility required evidence of recent progression. The previous times to progression of 8.7 and 1.1 months were on chemotherapy. Neither row supplies two earlier measurements of these lung targets. The numbered case with an explicitly enlarging lung lesion before study entry was subject 3, a different cancer. [See also the separate caption check](caption.md).

- [Endo, Analysis and Figures 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7286446/) specify baseline imaging within 14 days before registration and first administration within eight days afterward. The median scan-to-first-dose interval of 11 days applies to the comparative group. The dates for this patient remain unknown. Figure 3A starts at the baseline image and pools EMC with other diagnoses. Figure 4 gives week-eight groups without an EMC key.
- The [Japanese crossover paper](https://pubmed.ncbi.nlm.nih.gov/26845175/) reports 25 patients (86%) with a growth modulation index of at least 1.33. [Endo's supplementary Figure S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7286446.1/CAM4-9-3656-s001.pdf) actually shows measurements on supportive care before trabectedin. **Neither can supply the missing EMC comparison.** Endo Table 1 and [Takahashi Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5553952/) count two EMC cases in the comparative treatment group and zero in the single-arm follow-up group. Takahashi's two supplemental PDFs provide survival, response and safety summaries without linked pretreatment lung measurements.
- [Sugita Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4828789/) retained both EMC diagnoses. One tested positive for an NR4A3 rearrangement. No result is linked to the lung graph. These are repeated reports from [one comparative trial](https://pubmed.ncbi.nlm.nih.gov/25795406/).
- A [growth modulation index](https://pmc.ncbi.nlm.nih.gov/articles/PMC4271084/) compares times to progression on successive therapies. It does not measure change in millimeters per month. That analysis and the [Spanish GEISTRA series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7917652/) do not establish a prior rate for either Japanese case. A [separate Japanese series](https://pmc.ncbi.nlm.nih.gov/articles/PMC9977011/) lists four chondrosarcomas without an EMC subtype in Table 1. Its six detailed long-control cases have other diagnoses.

**Shelve the standalone paper.** Record the change in direction as a descriptive finding. The specific missing evidence is a same-target diameter sum with dates before the baseline scan, treatment exposure between the two scans, and ascertainment of progression by site. Morioka's data statement says additional datasets are available on request. Their contents and present availability are unknown. There is no independent comparison or basis for advice on treatment duration.

## Scope and checks

The [plan](plan.txt) and [retrieval record](sources.json) cover targeted trial, deposit and literature checks on 14 December 2026. We checked the four linked articles, supplementary material and the parent and crossover abstracts. The two DataCite searches gave zero and five results, respectively. None supplied the Japanese measurements. Searches included JapicCTI-121850, EMCS, NR4A3, extraskeletal myxoid disease, trabectedin and growth terms. Citation screening included 24 PubMed and 45 OpenAlex records for Morioka, 175 Europe PMC records for the parent trial and 12 for Endo. Counts overlap. Discovery queries and title screening do not constitute complete evaluation of citing full texts. Direct registry and possible parent appendix access failed. A meeting compilation and remaining relevant texts still need review before any comprehensive claim.

From this directory, run `python check.py` for the [point table](points.csv) and all neighboring intervals or supply the [Figure 2 JPEG](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fe1b/4946242/7b4472934ae9/12885_2016_2511_Fig2_HTML.jpg) path as the sole argument to verify the digest, centers and eight dose markers. Pixel coordinates start at zero in the upper left. On the 775 × 574 image, x = 51 and 677 represent 0 and 9 months. Rows 249 and 129 represent 20 and 60 mm. We read the sites, axes and markers visually. The optional checks use Pillow 13.0.0.
