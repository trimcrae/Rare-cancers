---
id: DOC-EMC-ERIBULIN-RADIATION-20261217
title: Which study found fewer local returns of EMC after radiation?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate bundled citations from individual claims.
scope: A targeted cross-check of local recurrence claims. Two new partial reviews.
audience: [external reviewers, maintainers]
---

# Which study found fewer local returns of EMC after radiation?

**The studies give different answers.** Two later reports cite a group of three papers. One of those papers supports better control at ten years. Two other passages explicitly attribute better local control to a different paper, where the published results do not show it. Keep those uses under a single source question. No evidence establishes copying between authors.

| Source | What the source supports |
|---|---|
| [Drilon et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) Table 2 and Figure 2A | Among 73 treated with curative intent, local recurrence occurred in 9 of 22 with radiation plus surgery (40.9%) and 18 of 51 with surgery alone (35.3%). Fisher’s two-sided test gives P = 0.7923. The curve pools treatments. |
| [Bishop et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) Results | Among 41, ten-year local control was estimated at 100% with combination treatment versus 63% with surgery alone. One of the 33 combination patients did relapse locally over the complete observation period. The ten-year estimate allows later events. |
| [Kemmerer et al.](https://pubmed.ncbi.nlm.nih.gov/27819877/) abstract | The registry analysis reports cancer-specific survival and an overall survival trend. The abstract cannot supply local control data. The full article remains to be checked. |

The [2020 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) reference 52 and the [2022 intracranial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9131214/) reference 55 each assign a favorable comparison to the 87-person study. See the [matched checks](../cranium/checks.csv). The number 87 appears in Drilon's abstract. The [older reconstruction](../../2026-12-16-emc-combination/courses/README.md) identifies 86 in the article and 73 in the comparison. The [Japanese registry](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) Discussion reference 13 accurately describes the absence of a statistically detectable difference. Patient selection, margins, duration of observation and radiation timing can affect all these comparisons. A higher raw fraction cannot establish harm. A lack of statistical significance cannot establish equal benefit.

A separate AI reconstruction confirmed the raw fractions, the two-sided test and that the Bishop series reports a local recurrence after the ten-year endpoint.

A [case series](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/) groups references 3, 4 and 7. The same case series’ Introduction instead groups 2, 3 and 7. The [McGrory abstract](https://pubmed.ncbi.nlm.nih.gov/11153986/) in that group does not break local outcomes down by treatment. Keep that claim open. A [brachytherapy report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9044308/) groups references 8–10 twice. The alternate sources above make these passages defensible in part. Keep them separate from the two single-source attributions. No public update linked by the [Crossref checks](sources.json) for the two bundled reports was found in those responses.

Run `python -B check.py` with an optional receipt directory. The [comparisons](checks.csv) use a targeted search of archived paragraphs for Drilon, 87 patients and similar control language, followed by reading citations and controls. The [search](scan.py) takes the path to the original systematic bodies cache. It can miss paraphrases and references in images. Finish both case papers and check remaining articles citing Drilon before drawing conclusions about reuse.
