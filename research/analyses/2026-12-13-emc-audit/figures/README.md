---
id: DOC-EMC-THREE-TRIAL-FIGURES
title: What three mixed-cancer trial figures reveal about EMC
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Distinguish explicit EMC outcomes from changes in selected lesions and unlinked bars.
scope: Three public clinical trial reports selected for unresolved figure labels. No pooling.
audience: [external reviewers, maintainers]
---

# What the figures add

**Two reports identify one evaluable EMC case each. Only one provides a clear best-response category.** These are checks on the same trials in the wider screen. Count each report once. Individual observations cannot establish treatment benefit or a response rate for future patients.

- **Spartalizumab.** [Naing 2020, Figure 2B](https://pmc.ncbi.nlm.nih.gov/articles/PMC7073791/#F2) labels a single bar “EMC” between H&N cancer and mRCC. The caption expands the abbreviation. The yellow square and dark cross indicate stable disease as the best response and progression at last assessment. The trial's two partial responses were in other cancers. The bar measures time on treatment, so do not read it as time to progression.
- **TNT combination.** [Chawla 2023, Table 1 and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206273/#f1) shows one EMC among 50 enrolled and one “Extra myx chondro” among 39 assessed. Its bar, between LMS non-Ut and Ewing, indicates **about 4% reduction** in the sum of target lesion diameters at week six. Table 2.0 and the results assign all three partial responses to other diagnoses, with no complete responses. Thus there was no objective response in the EMC case. The figure leaves stability versus progression unresolved. A target measurement misses new lesions or progression elsewhere under [RECIST 1.1](https://pubmed.ncbi.nlm.nih.gov/19097774/).
- **AMXT 1501 plus DFMO.** [Piha-Paul 2025, Table 2 and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12451337/#fig2) lists one EMC among 56 treated. The activity analysis includes 35 people. Panel A shows 25 visible bars, three labeled only “Sarcoma.” Several sarcoma diagnoses are listed and neither panel links EMC to a result. Both confirmed responses involved other diagnoses. We cannot establish whether the EMC case was evaluable, so leave its response denominator blank.

## Recheck

[Observations](observations.csv) are manually read. Blank cells indicate unresolved outcomes. [Source records](sources.json) include image and article URLs, checksums and filenames. For an optional cross-check, save the six files under the specified names and run `python3 check.py PATH_TO_FILES` with Pillow (tested with 13.0.0). The script checks source hashes, two marker colors, the TNT bar and the visible AMXT bar count. Diagnosis labels and symbol meanings require visual review.

Coordinates start at the upper left, counting from zero. On the 707 × 965 spartalizumab image, examine x = 442 at y = 534 and 526. On the 798 × 462 TNT image the zero and −20% ticks are at y = 212 and 281. The last dark blue pixel in the EMC bar is near y = 225 at x = 652–656. A 13-pixel change over a 69-pixel interval gives approximately −4%. The published chart supports only a rough reading.
