---
id: DOC-EMC-TRIAL-ADJUDICATION
title: A fifth firm result and a sixth that depends on a chart
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Distinguish secure best overall response categories from a plausible graphical deduction.
scope: A separate AI reader with no prior judgments supplied, plus targeted primary source verification.
audience: [external reviewers, maintainers]
---

# A likely stable result without an individual label

**Retain five firm trial groups. Show Pollack as a sixth only in a sensitivity analysis.** The [main article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7489365/) describes a trial of doxorubicin with pembrolizumab. Table 1 lists one clear cell, three conventional and one extraskeletal myxoid chondrosarcoma. One of 37 participants overall had no assessable response. The main paper does not establish the EMC outcome.

[Supplement 2, eFigure 4, page 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7489365.1/jamaoncol-e203689-s002.pdf#page=7) shows five brown trajectories under “Chondro”. The caption assigns brown to stable disease as best response. **If each line represents a different person and the panel covers all five chondrosarcomas in the table, the EMC participant had stable disease.** The subtype itself lacks a key. We cannot assign a particular curve, duration, phase or amount of shrinkage to EMC. Another diagnosis in the figure has an apparent color inconsistency across versions, so caution is warranted.

## How to check the graph

In the original 1089 by 1132 pixel embedded image, column 884 has brown pixels at heights 958, 962, 977, 981 and 985. Column 908 gives 958, 963, 968, 987 and 996. All twelve selected cuts in the middle of the panel contain five distinct brown pixels. The cuts were chosen after viewing the graph, where lines separate. Other columns include crossings.

We compared the visible endpoints to [main Figure B](https://pmc-oa-opendata.s3.amazonaws.com/PMC7489365.1/jamaoncol-e203689-g001.jpg), where orange codes stable disease. Each has a compatible orange line near its coordinates after allowing for axis scale. This cross-check uses two views of the same study. Similar endpoints cannot prove identity. The undifferentiated pleomorphic sarcoma panel shows a magenta trajectory rising to roughly +95% after a dip, while a similar trace in the main figure appears orange. We therefore used each panel's own key and did not infer from color alone.

**Clarification that would resolve the question.** Does the bottom panel include all five chondrosarcomas from Table 1, and was the best overall response of the participant with EMC stable disease?

## What the two AI reads did and did not establish

A separate AI reader started without the earlier decisions or results. It saved its [abstract codes](blind-abstracts.csv) before reading the [reports](blind-full.csv). It used the same article keys, dataset and reader instructions. Another [reread](../reread/README.md) had earlier results in its context. Neither is a human review. The records here preserve the initial decisions before discussion. CSV line endings are normalized.

The two passes agreed on all 44 abstract classifications and 41 of 44 deeper classifications. Both identified the same five core groups. They differed on Pollack, whether to give an overlapping Japanese trabectedin report separate credit for limited information, and how to classify competing target-lesion and subgroup findings in Gounder. Reused Japanese cases supply no additional group. Neither reader assigned overall stability to Gounder from the target-lesion label. Agreement on selected records does not measure search sensitivity or independent clinical validation.

Run `python3 check.py` for the coding comparison. With Pillow and PyMuPDF, add the original article directory and the new attachment cache as two arguments to check hashes, table rows and the image coordinates. [Source metadata](sources.json) give the required files.
