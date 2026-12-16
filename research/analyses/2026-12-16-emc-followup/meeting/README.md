---
id: DOC-EMC-ASCO-INTERVIEW-20261216
title: Why distinguish prior treatment from progression on a drug?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Identify additional meeting coverage and verify which statements can be traced to primary evidence.
scope: VJOncology interviews from ASCO 2025, GEIS-52 and the earlier pazopanib trial.
audience: [external reviewers, maintainers]
---

# An additional interview about comparing treatments

**The public abstract supports prior exposure to antiangiogenic drugs in six of 23 evaluable people. It does not establish that all six progressed while receiving those drugs.** This distinction matters when asking whether the combination helped people whose disease resisted a previous drug.

The [publisher’s second Nadia Hindi interview](https://www.vjoncology.com/video/wi3xios9b4q-challenges-in-comparing-checkpoint-inhibitors-in-various-sarcoma-subtypes/), dated 29 July 2025 and tagged ASCO 2025, discusses the limits of comparing studies in rare sarcomas with different treatment histories. The publisher's summary names neither EMC nor the trial. A separate, explicitly AI-generated transcript mentions pazopanib, 46% pretreated and six who had progressed on prior antiangiogenic therapy. It uses an incongruous disease term and gives no abstract number. The [recording](https://www.youtube.com/watch?v=Wi3xIOs9B4Q) was inaccessible for verification. Treat this as a lead only. Do not attribute the stronger statement to the speaker.

- In the [GEIS-52 EMC abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513), 13 of 24 were treatment-naïve. The remaining 11 of 24 give 45.8% for **any previous treatment**. The six of 23 with **previous antiangiogenic therapy** give 26.1%. These numbers fit the lead but cannot confirm its identity. The abstract supplies neither the drug name nor the reason it ended.
- The [pazopanib appendix, PDF p. 3, exclusion 3](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf#page=3) excluded prior antiangiogenic treatment. This eligibility difference cannot identify individual participants or their treatment outcomes. See the [previous overlap analysis](../../2026-12-16-emc-sequence/pazosequence/README.md).

## How the lead surfaced

[VJOncology’s trial index](https://www.vjoncology.com/wp-json/wp/v2/youtube_video?trial=17970&per_page=100) returned six items. A [speaker lookup](https://www.vjoncology.com/wp-json/wp/v2/youtube_video?speaker=19374&per_page=100) returned two and the [ASCO 2025 sarcoma index](https://www.vjoncology.com/wp-json/wp/v2/youtube_video?subject=21&per_page=100&event=19123) returned 12. Across 16 distinct entries only the [previously located interview](https://www.vjoncology.com/video/sd05r4_1qh0-immunosarc-ii-sunitinib-nivolumab-in-extraskeletal-myxoid-chondrosarcoma/) explicitly names extraskeletal disease in its description. The second interview appears under speaker and event but is missing from the trial index and searches for IMMUNOSARC and extraskeletal. This is a retrieval example, with no new confirmed EMC observation.

[Plan](plan.txt) · [Sources and searches](sources.json). Additional targeted searches covered public ASCO pages, 50 institutional news listings from March 2025 to December 2026, patient groups, conference programs and web indexes. Some results were irrelevant or blocked. They provided no verified six-month risk table. No inference about absence of slides follows. Run `python -B check.py` for arithmetic or add a directory of snapshots named by key for hashes, indexing and text checks using lxml and Poppler. AI review only. Seek the presentation, a verified recording with the full question or a primary table of prior drugs and reasons for stopping before assigning a prior progression count.
