---
id: DOC-EMC-LIU-RETROSPECTIVE-FIGURES
title: Two apparent EMC bars and a missing treatment key
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test whether two figures support subtype-specific response and treatment duration.
scope: Retrospective series of 39 patients with metastatic soft tissue sarcoma at three Chinese centers.
audience: [external reviewers, maintainers]
---

# Two apparent EMC measurements, no reliable duration

**Both bars matching the EMC color show roughly an 18% increase in measured tumor size at best assessment.** This is a reading of [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/fonc-13-1124517-g002.jpg). The evidence does not support assigning an overall response category, treatment duration or progression-free survival to either bar. Keep this report outside the prospective trial results.

[Liu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9992731/) retrospectively studied 39 people at three centers in Henan from June 2019 through May 2022. Treatment combined anlotinib or apatinib with sintilimab or camrelizumab. Tables 1 and 2 include extraskeletal myxoid chondrosarcoma in a mixed group of 15. No individual regimen, fusion result or confirmatory pathology is linked to the two bars.

## Why these plots cannot be joined

- **Figure 2** plots best percentage change in the sum of target lesion diameters. Bars 10 and 12 from the left match the EMC swatch. Changes near +18% alone cannot distinguish stable disease from progression elsewhere. Two other colors have no close match to this legend. Seven bars match synovial sarcoma, compared with eight in Table 1.
- **[Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/fonc-13-1124517-g003.jpg)** mentions EMC in its caption but omits it from the color key. Orange now means angiosarcoma. Two rows match a different label, EOS. Equating EOS to EMC would leave a response marker on one of these rows despite both candidate EMC bars in Figure 2 showing growth. No published crosswalk was identified. Both plots also label liposarcoma, which is absent from Table 1’s list of diagnoses.
- **Table 2** lists two partial responses, eleven stable and three progressive cases in the 15-person mixed group. These add to 16. The aggregate counts cannot settle the discrepancy.

The [supplementary table](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/Table_1.docx) and [supplementary image](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/Image_1.jpeg) cover prognostic factors and biomarkers. Neither resolved the key. Targeted searches for corrections, citing studies and other Henan reports found no verified replacement labels or linked clinical records. Patient overlap with other reports remains unknown. The repository previously flagged this paper as a candidate citation in [the repurposing review](../../../manuscripts/repurposing/repurposing-hypotheses-review.md). We found no previous matching plot extraction there. This source should not be used as evidence of an EMC response to an antiangiogenic drug. Require a corrected key or linked source table before assigning durations.

## Replay

Run `python3 replay.py` to check [the stored measurements](measurements.json) and arithmetic. To repeat the pixel measurements, download the [original PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/PMC9992731.1.pdf) and run `python3 replay.py --pdf FILE` with Pillow and Poppler’s `pdfimages` installed. The [publisher copy](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2023.1124517/pdf) had identical bytes. [Retrieval log](sources.json) records hashes and search limitations.

The script extracts both page 6 images, samples all 39 bars per plot and matches each to its own legend by RGB distance. Thresholds of 30, 40 and 50 gave the same assignments. Both estimates round to +18% using the zero and +30% ticks. Positions, labels and scales were selected visually. This sensitivity check tests color matching only. It cannot verify that the authors labeled the diagnoses correctly.
