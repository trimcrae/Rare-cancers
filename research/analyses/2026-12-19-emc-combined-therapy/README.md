---
id: DOC-EMC-COMBINED-THERAPY-20261219
title: Does low PET uptake justify reassurance when spread is already suspected?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Compare a prognosis claim with its cited endpoint and distinguish case observations from treatment effects.
scope: Packet 62. Twenty existing Tier 1 reports through 15 December 2026.
audience: [maintainers, external reviewers]
---

# What a staging scan can tell us about prognosis

**One new Major finding.** [Ho et al.](https://doi.org/10.1097/rlu.0b013e31818f445a) report a 65-year-old man with a gluteal tumor, extensive lymph node abnormalities and suspected spread to both lungs. [Figure 2](https://web.archive.org/web/20241125011022/https://journals.lww.com/nuclearmed/abstract/2009/01000/extraosseous_myxoid_chondrosarcoma_with_pulmonary.6.aspx) ends with “The low SUV indicates a relatively good prognosis.” SUV is a measure of tracer uptake. That individual prognosis does not follow from the supporting evidence available here.

| Evidence | What it supports | Where the inference stops |
|---|---|---|
| Archived publisher record S118, captions FU1-6 and FU2-6 | The mass had maximum uptake 2.4. The largest lung nodule measured 1.5 cm with uptake 1.0 against a background of 0.7. Both observations are from initial staging. | The lung lesions are described as likely metastases. No distant tissue confirmation, grade or subsequent patient outcome is available in the record. |
| [Brenner et al.](https://pubmed.ncbi.nlm.nih.gov/15129700/), reference 9 in the Crossref list, closely matching the general claim in the abstract | In 31 patients with chondrosarcoma, ten developed local relapse or metastasis. At the uptake threshold of four, the reported negative predictive value of 94% fits 16/17. Incorporating grade gives 20/21, or 95%. | Those fractions concern subsequent events. They cannot predict survival or rate of progression in a patient whose report already describes disseminated disease. The distinction holds even if the caption refers to the primary tumor. |
| [Kapoor et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4110079/), Tables 1 and 4, later disease-specific evidence | Three people selected for restaging showed a pattern compatible with more aggressive disease at higher uptake. | Selection after progression, grade and measurement timing limit this comparison. It provides no validated estimate for an individual at diagnosis. |

**Use the staging observations and withhold prognostic reassurance based on uptake alone.** Whether this patient actually fared well remains unknown. The Major decision concerns the caption. The reference list does not establish which citation belongs specifically to that sentence. The inaccessible remainder might qualify it. This AI assessment is neither a public correction nor evidence of harm.

## Other comparisons

- [El Demellawy et al.](https://www.polishjournalofpathology.com/pdf-219589-137415?filename=Cellular-variant-of-extra.pdf), pp 37–41. Ewing sarcoma was favored on core biopsy. After radiation, excision showed focal myxoid cords and only 1–5% viable tissue. Necrosis was present before treatment. The complement cannot measure the radiation effect. The report gives no assay details for molecular exclusion of Ewing or positive EMC result. All six figures and references 1–26 were assessed. This is a verified full text with available evidence exhausted. The material diagnostic gap keeps it partial.
- The same discussion gives 254 entries across six series, reproducible only with the 20 extraskeletal cases from the mixed 40-case comparison. [Meis-Kindblom et al.](https://pubmed.ncbi.nlm.nih.gov/10366145/) supports ten-year survival of 70%. Local recurrence and metastasis use 40/83 and 35/76. Neither uses all 117 patients. The range 6–13 cm cannot describe individual extremes. It could summarize typical sizes.
- [Mukherjee et al.](https://pubmed.ncbi.nlm.nih.gov/2090579/) report three extremity cases, two survival durations and one person still followed at five months. The first reader proposed Major for dismissing three prognostic factors. The independent reader interpreted the wording as limited to this series. **Not major** after adjudication. No visible pattern in these three cases is plausible. The report cannot rule out prognostic effects.
- [Maubert et al.](https://link.springer.com/article/10.1007/s10637-020-01002-4/figures/4), Figure 4c. The animal survival plot labels 164.5 days for combination therapy versus 115 for radiation alone. The comparison is within one experiment. It does not establish synergy, superiority over drug alone, or patient benefit. The approximate curve checks depend on reading steps and ties and assuming no censoring. Individual outcomes, exact tests and safety ascertainment remain unavailable.

## Verification and handoff

Five AI readers each handled two records per wave across two waves. A separate strong reader independently assessed all 20 decisions. The lead checked the public sources, routed comparisons and disagreements. We reused 20 paired screens, including the unresolved classification, with no new screens. The ordering of the first ten and second ten is preserved in [decisions](decisions.csv). The same model family can share errors. No human verification was performed.

The first challenge of Ho covered the abstract but missed the embedded figure captions. We stopped relying on visible text alone, inspected gallery data, rechecked the linked study and independently tested the strongest alternative interpretation. The recovered caption changed the challenge from Not major to Major before checkpoint. The [replay](replay.py) checks that both captions remain visible to verification. A check for matching gallery strings in the 31 retained HTML responses from packets 59–61 found no further matches. This particular test cannot establish completeness on other platforms.

See [coverage](coverage.csv), [45 comparisons](evidence.csv), [independent checks](challenge.csv), [decision changes](impact.csv), [correction table](corrections.csv), [new routes](sources.json), [reused versions](versions.csv) and [run log](run.csv). Use `python -B research/analyses/2026-12-19-emc-combined-therapy/replay.py` from the repository root. Append `/workspace/scratch` to verify retained bytes. No copyrighted source files are distributed here.

Eighteen records leave the unfinished queue on dated access decisions. Two of those are inaccessible letters. [Goyal et al.](https://pubmed.ncbi.nlm.nih.gov/22499307/) remains open because DOAJ links a specific archived copy that failed to load. Seek a newly available version before counting re-excision as performed. Keep the two outstanding top-100 Tier 1 records on hold for new evidence. Continue with the next viable Tier 1 issue or repository lead. No access decision, new receipt or reclassification earns a full audit.
