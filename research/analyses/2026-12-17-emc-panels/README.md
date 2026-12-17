---
id: DOC-EMC-PANELS-20261217
title: Which EMC outcomes change when we check the original reports?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Show what changes for patients when outcomes are checked against reports, images, denominators and diagnostic criteria.
scope: Clinical, secondary and materials review with paired AI screens and public report decisions on 17 December 2026.
audience: [external reviewers, maintainers]
---

# Which EMC outcomes change when we check the original reports?

**An English abstract says the treated mass disappeared. The Japanese report still describes a 4 × 2 × 3 cm mass.** The visible bulge had nearly gone. This matters because the report is evidence of a substantial delayed local reduction, with no measurement of how the lung lesions changed. The same case later appears in a review with a different starting point for the interval to metastasis.

## Corrections to check first

These are proposed readings from public sources, pending independent human verification. None is presented as an author or publisher correction. Each linked comparison includes the original location and an alternative explanation or limitation.

| Question | What the report says | Best-supported reading and uncertainty |
|---|---|---|
| [What disappeared?](review/README.md) | Yoshino p279 reports disappearance after one year. | P281 distinguishes contour from the underlying mass. Local radiation was delivered. Further surgery and chemotherapy were declined. No tissue test establishes whether the remaining mass contained living tumor. |
| [How long before distant disease?](review/checks.csv) | The 2025 review describes 13 years and a median 28 months from diagnosis. | The 13 years run from first noticing the lump to the reporting hospital visit. Lung disease was already suspected. In Bishop, 28 months starts after local therapy and describes only 13 of 41 who developed distant disease. |
| [Was 59% a postoperative risk?](review/README.md) | The review applies 59% after initial local treatment. | Brodsky gives 26/44 ever metastatic. Of 15 documented recurrences after surgery, 11 were metastatic. The surgical denominator is missing in the abstract. |
| [Did treatment cause heart damage?](metastasectomy/README.md) | Wąż p5 implicates chemotherapy across two histories. | The first patient had impaired heart function before chemotherapy was withheld. Treatment is documented for the second. Neither history establishes a drug-related cardiac injury. The later Jakarta case does not repeat that attribution. |
| [How many people had no evidence of disease?](forearm/README.md) | A Japanese summary lists three in that category and 13 outcomes across 11 patients. | Table 1 shows one in this category and four continuously disease-free. Those codes give 11 outcomes across all categories. Check the remaining printed pages before locating the source of the discrepancy. |
| [Who belongs in a head and neck series?](interval/README.md) | Kaplan lists 16 earlier cases. | One is thoracic spine at T12. Removing that entry alone gives 15 earlier cases and 16 including the index case, eight men and eight women. Two later lists omit this entry but share another patient's age of 94 where the original gives 49. Count the shared discrepancy once. |
| [Can a positive KIT stain rule out EMC?](review/README.md) | A review calls KIT consistently negative. | Giner reports 84% positive including focal staining. Confirm the assay and denominators. Staining alone does not establish a treatment target. |
| [Do two test panels lead to different treatment?](dualpanel/README.md) | The Discussion pairs 4.3% and 2.6% with p = .03. | For all matched therapy, 10/231 vs 12/464 gives p = .25. For molecular targeted therapy, 10/231 vs 7/464 gives p = .03. Mixed sarcomas. No EMC-specific treatment benefit follows. |
| [How often did complications occur?](hyport/README.md) | A later report gives 37% major wounds. | The trial reports 37 people among 120, about 31%. The later follow-up is the same trial. In a different series, HARD, verify dose-group percentages against counts and costs. |
| [Do uncertain lung tumors add cases?](thorax/README.md) | Two pulmonary sarcoma reports discuss EMC as a diagnostic alternative. | Neither establishes an extra EMC case from that comparison. Some historical cases overlap, and the timing of distant disease relative to surgery matters. |

[Current trial status](review/trials.csv) adds a practical update. EA7201 was withdrawn with zero participants. The planned chest X-ray versus CT comparison therefore supplies no outcomes. This later change cannot establish an error in an earlier trial listing.

## Progress since the treatment packet

| Tracked item | Previous | Current |
|---|---:|---:|
| Records with paired AI screens | 3,835 | 4,129 |
| Fully audited by AI | 53 | 67 |
| Documented exclusions | 18 | 18 |
| Partial | 299 | 296 |
| Pending | 3,463 | 3,746 |
| Inaccessible | 2 | 2 |
| Records with claim checks | 365 | 376 |
| Claim checks | 3,422 | 3,752 |
| Independent human verification | 0 | 0 |

**Fourteen reports completed.** Eight moved from partial, five from pending and one was newly registered. Five other reports entered partial review. Of 294 additions, 292 still need their first check or disposition. The [tracker](../../emc-review-progress/README.md) therefore counts **85/4,129 known records resolved by AI (2.06%)**, up from 71/3,835 (1.85%). This combines full audits with exclusions. The number of eligible papers in the literature remains unknown. A full audit concerns the public report as published, including short abstracts and pertinent mixed studies. It can leave uncertainties that only the authors or further data could settle.

[Report list](reports.csv) and [330 new comparisons](evidence.csv) cover 22 reports. The labels comprise 97 compatible, 136 conditional, 47 unresolved and 50 conflicting pairs of statements. Some rows retest an earlier question, concern a mixed population or trace a shared source. These counts cannot estimate how often papers contain errors. For example, panrev-20 and OCPMA-38 track the same ten-year survival lower bound. The confidence issue persists even though both reports repeat it.

## Verification and next steps

[Plan](plan.txt) and [protocol](../2026-12-16-emc-systematic/protocol.md) retain both 16 December amendments, the original 15 December cutoff and frozen 2,930. [Discovery](additions/README.md) and [screening](screen/README.md) separate versions and aliases, including 16 additional paired readings of previously known records. [Human questions](priorities.csv) accompany public locators. No clinical or submission decision follows from the AI checks alone.

Run python -B replay.py from this directory for recorded checks, or python -B replay.py /archive for comparison with the retained source responses. Use Python 3.12 with lxml, Pillow, Poppler and any section-specific dependencies. The archive uses section/raw/key and two Japanese extraction lists as specified in screen. Raw third-party works are kept outside Git. Responses, access and hashes may change. Run python -B workbook.py /tmp/EMC-panels.xlsx with XlsxWriter to build the cumulative review workbook. The [handoff](handoff.txt) describes the next questions and what would change these readings.
