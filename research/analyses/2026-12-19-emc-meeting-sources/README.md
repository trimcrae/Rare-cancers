---
id: DOC-EMC-MEETING-SOURCES-20261219
title: What do the three recovered EMC abstracts show?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Verify conference results and distinguish retrievable observations from unresolved comparisons.
scope: Packet 75 considers ten existing priority reports under amendments 4 through 8.
audience: [maintainers, external reviewers]
---

# What do the three recovered EMC abstracts show?

Two standalone conference reports qualify for **Complete with limitations**. A third has a material unresolved comparison despite complete text. All three were independently challenged. None produced a Major finding. Each audit covers only the named publication. A separately published poster, article or dataset would require its own assessment.

| Publication and locator | What checks out | What remains uncertain |
|---|---|---|
| [Mikula et al., abstract 66, Design and Results](https://web.archive.org/web/20250404033819/https://www.laboratoryinvestigation.org/article/S0023-6837(24)01967-6/fulltext) | NOR1 was positive in 15/24 tumors, including 12/15 whole sections and 3/9 tissue array samples. INSM1 was positive in 19/23. The reported 22/24 positive on at least one marker implies 12 observed dual positives. | One INSM1 result is missing. NOR1 alone missed nine tumors here. The abstract says sensitivity was much higher than previously reported but names no comparison. The [Vargas letter](https://pubmed.ncbi.nlm.nih.gov/31414988/) is a possible source. The [earlier check](../2026-12-19-emc-marker-comparisons/evidence.csv) found no comparable numerator, denominator or scoring threshold. Withhold the improvement claim. Keep the report partial and audited to available evidence. |
| [Racanelli et al., v704, Methods through Conclusions](https://doi.org/10.1093/annonc/mdz283.054) | Seven plus five account for 12 EMC tumors. Four plus one plus two account for seven myoepithelial tumors. The PTCH1–GLI1 finding and relative enrichment of the two pathways belong to the myoepithelial group. | The [indexed abstract](https://api.openaire.eu/search/publications?doi=10.1093%2Fannonc%2Fmdz283.054&format=json&size=8) ends with disclosures. No display is indicated. The page layout, individual case mapping and effect sizes are unavailable. Do not transfer the finding to EMC. |
| [Schmitthenner et al., AACR 7173, Methods and Results](https://doi.org/10.1158/1538-7445.am2025-7173) | The [deposited text](https://api.crossref.org/works/10.1158/1538-7445.am2025-7173) includes the closing citation. The five variant percentages sum to 99.9% and can result from rounding. More than 88% of 69 samples requires at least 61. | Success in measuring a biomarker says nothing about how often it was positive. Separate success counts would guarantee only 45 samples in common across three measures. Patient uniqueness, the unnamed partner and therapeutic benefit cannot be inferred. |

[Seven further records and the three abstracts](decisions.csv) share [coverage](coverage.csv), [checks](evidence.csv), [individual challenges](challenge.csv), [report challenges](reports.csv), [scope rechecks](rechecks.csv) and [binary judgments](judgments.csv). Four records reached access exhaustion after independent review. The 1987 numbered contribution may overlap the translocation letter. The new HSPA8–NR4A2 report should stay distinct from the earlier HSPA8–NR4A3 finding. No new patients credited from indexing.

[Run log](run.csv) separates two full audits, one available-only decision and four access closures. The priority backlog fell from 46 to 39. No new screens, tier moves, exclusions, reopenings or Major findings. See [reused votes](screen_links.csv), [prior routes](prior_routes.csv), [versions](versions.csv), [requests](sources.json) and [three texts](texts.csv). Usage unavailable. Run `python -B replay.py` here, adding `/workspace/scratch` for cache verification. Next finish checks of the remaining indexed versions. Return to the Gold case report, the 2026 issue and the RSNA case when their recorded routes supply verifiable content.
