---
id: DOC-EMC-SHORT-PHRASES
title: A pazopanib lung history in a supplement with an incomplete diagnosis
kind: memo
date: 2026-12-14
last_verified: 2026-12-14
status: live
audience: [external reviewers, maintainers]
scope: Twenty-one PMC matches to shorter disease names, pazopanib and lung terms.
purpose: Find missed pulmonary outcomes and test diagnostic and timing limits.
---

# A lung history in a supplement and an author reply

**14 December update.** A [preprint comparison](../../2026-12-14-emc-nagoya/jp/README.md) traces the cavity date change. The myxoid subtype remains unverified. See the [timing check](../../2026-12-14-emc-nagoya/timeline/README.md).

**One patient had 23 lung deposits, initial lung stability on pazopanib, later growth and new lesions, then a collapsed lung.** [Aiba et al., 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8284672/) include this person among 20 people with lung metastases. The [supplement, row 8 and footnote 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8284672.1/pone.0254866.s001.docx) calls the diagnosis extraskeletal chondrosarcoma. The myxoid subtype and an NR4A3 result are unverified. Keep this course separate from confirmed extraskeletal myxoid chondrosarcoma (EMC).

- Row 8 gives 18 deposits near the lung surface and five deeper, bone involvement and no prior lung treatment. Best response was stable disease. The footnote explicitly describes stability of the lung metastases. There are no paired diameters here.
- The table gives eight months to cavity formation, nine months to pneumothorax and nine total months of pazopanib. The footnote places rapid growth, new lesions and a cavity together “six months after treatment,” then describes stopping for progression and a right pneumothorax one week after stopping. Drainage followed. The [public author reply](https://journals.plos.org/plosone/article/peerReview?id=10.1371/journal.pone.0254866) repeats this account and gives one week from detection of the cavity to rupture. The Discussion mentions cystic changes after cessation. Multiple lesions, rounding and different time origins could matter. Retain the sequence with uncertain dates. A single course cannot identify the cause of the pneumothorax.
- The article, supplement and peer review concern the same participant. Counting each person once with any listed pneumothorax, [20 transcribed rows](rows.csv) yield the comparisons below. Definitions and analysis populations need verification before interpreting associations.

| Group | Supplement | Main Table 1 |
|---|---:|---:|
| Partial response | 4/8 | 4/9 |
| Stable or progressive disease | 1/12 | 1/11 |
| Undifferentiated pleomorphic sarcoma | 3/9 | 2/8 |
| Prior thoracoscopic surgery or radiofrequency ablation in supplement, previous lung intervention in article | 3/6 | 3/4 |

The main Results text gives nine people with undifferentiated pleomorphic sarcoma. Counting prior drainage as another intervention would give 3/7. No revised risk estimate follows.

## What the shorter names retrieved

The [queries](sources.json) used the same drug and lung filters on 14 December 2026. Of 21 records matching “extraskeletal chondrosarcoma” or “extraosseous chondrosarcoma” in PMC, ten also matched the standard phrase (test0), ten the expanded search (test1), and 17 the combination of chondrosarcoma and myxoid (test2). Four were absent from all three, including Aiba. [All 21 records](screen.csv) were checked in 19 XML and two HTML texts. Only this short-phrase subset was evaluated here. Index hits can depend on references, supplementary material or peer review.

- [Pulmonary nodules report](https://pmc.ncbi.nlm.nih.gov/articles/PMC8339337/) appears in test2 and test3. The biopsy wording suggests the diagnosis but does not by itself establish molecular confirmation. Do not count apparent companion reports separately.
- [Bishop et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) report four first-line pazopanib recipients among eight receiving systemic salvage. Of 13 distant relapses, 12 involved lung and one bone. If these groups share that denominator, **three or four** pazopanib recipients had lung relapse. This does not identify the sites at treatment or response. [Earlier surgical analysis](../../2026-12-13-emc-audit/lung/README.md).
- [Omote et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/) describe pulmonary control but pelvic enlargement, as [previously assessed](../../2026-12-14-emc-lung-growth/series/README.md). The other matches did not link lung outcome and exposure to an identifiable EMC patient in the inspected text. Unlinked cohorts and uninspected appendices remain gaps.

[Plan](plan.txt). Run `python -B check.py` offline or add the directory of captured responses named by receipt key for byte, query, table and text checks. All reading is AI-assisted and awaits human verification. Seek a histology-linked public report for Nagoya patient 8 and compare the timing definitions before assigning this course to EMC.
