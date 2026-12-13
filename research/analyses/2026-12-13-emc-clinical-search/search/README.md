---
id: DOC-EMC-LIVE-SEARCH-COMPARISON
title: How to find five trial reports without downloading hundreds of papers
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Compare actual PubMed and PubMed Central queries against the same known groups.
scope: The frozen 659-paper set and a separate audit of 29 PMC article links.
audience: [external reviewers, maintainers]
---

# How to find the trial reports

**Search PubMed Central (PMC) as well as PubMed.** The same quoted disease name located five of the previously confirmed trial reports in PMC and two in PubMed. This tests whether someone could find the papers. To tell what happened to the participants, that person would still have to read them.

## A search to try

[Open the expanded trial search in PMC](https://pmc.ncbi.nlm.nih.gov/?term=%28%22extraskeletal+myxoid+chondrosarcoma%22+OR+%22extra-skeletal+myxoid+chondrosarcoma%22+OR+%22extraskeletal+myxoid+chondrosarcomas%22+OR+%22NR4A3+rearranged+sarcoma%22+OR+%22myxoid+chondrosarcoma+of+soft+parts%22%29+AND+%28phase%5Btiab%5D+OR+trial%5Btiab%5D+OR+prospective%5Btiab%5D+OR+%22clinical+trial%22%5Bpt%5D%29)

```text
("extraskeletal myxoid chondrosarcoma" OR "extra-skeletal myxoid chondrosarcoma"
 OR "extraskeletal myxoid chondrosarcomas" OR "NR4A3 rearranged sarcoma"
 OR "myxoid chondrosarcoma of soft parts")
 AND (phase[tiab] OR trial[tiab] OR prospective[tiab] OR "clinical trial"[pt])
```

This previously recorded query returned 317 papers on December 13, 2026. Of these, 39 belonged to the original 659-paper set, including all five reports. Using the first name alone with the same trial filter selected 293 overall and 38 within the fixed set, again reaching all five. A reviewer starting with no existing bibliography would face the larger counts.

One reason to keep the alternate spellings is [idasanutlin](https://pmc.ncbi.nlm.nih.gov/articles/PMC8541972/), outside the fixed set. This report of 696 days of stable disease uses “extra-skeletal.” Of the [34 index entries](../../2026-12-13-emc-validation/outcomes.csv), 29 link directly to distinct PMC articles. The first-name trial query retrieves 27 and the expanded query 28. Neither reaches the [final eribulin surveillance report](../../2026-12-13-emc-validation/eribulin/README.md). These 29 were selected partly by related searches and include papers with no assignable response. They are a check on known omissions, with no independent validation claim.

## Equal comparison on the 659 papers

We submitted three nested disease queries to both NCBI databases. We intersected retrieved IDs with the same [659 papers](../../2026-12-13-emc-trials/survey/frame.csv), using only rows marked core. Counts below exclude all other records. A group requires the report identified in the [earlier reassessment](../../2026-12-13-emc-validation/reread/README.md). We did not credit another study for citing it.

| Disease query | PubMed papers | Known groups reached | PMC papers | Known groups reached |
|---|---:|---:|---:|---:|
| Quoted extraskeletal myxoid chondrosarcoma | 3 | 2 | 38 | 5 |
| Add spelling and gene variants | 3 | 2 | 44 | 5 |
| Also add EMC, EMCS and ESMC | 3 | 2 | 45 | 5 |

The middle query adds the hyphenated spelling, myxoid extraskeletal chondrosarcoma, myxoid chondrosarcoma, myxochondrosarcoma and NR4A3. The [exact API queries and results](searches.json) include dates, warnings, ID lists and hashes of original responses. The first two families were run without an ID limit. The final abbreviation comparisons were restricted to known IDs in batches so result limits would not truncate the lists. The wider 945-row parent table was used for batching and only the preselected 659 rows enter the comparison. For PMC, additional index IDs were included in the batches.

- Excluding the first-line anlotinib chart retains two groups via PubMed and four via PMC. Adding the Pollack and Gounder reports instead raises the PMC result to seven papers reached. Their more limited outcome evidence remains unchanged.
- The 44 hits in the middle PMC search are not identical to the earlier 44 local text flags. [Palbociclib](https://pmc.ncbi.nlm.nih.gov/articles/PMC10598203/) mentions the subtype in background and a reference. [Interim eribulin surveillance](https://pmc.ncbi.nlm.nih.gov/articles/PMC6886464/) uses myxochondrosarcoma. Neither adds a prospective trial outcome under the original rule. The two earlier flags outside this middle query were [a laboratory study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099233/) and [a review](https://pmc.ncbi.nlm.nih.gov/articles/PMC2899778/).
- All three PubMed sets were identical to the three initial title and abstract flags. [One step through references](../citations/README.md) is a strong alternative. It reaches both partial responses and the Japanese stable cases.

## Limits and checks

This was planned with the five outcomes already known. The primary comparison was specified before the database requests. The secondary clinical shortcut reuses the earlier search and was checked after seeing the intersections. Queries may match references, indexing terms or unrelated uses of an abbreviation. Changes to indexing can alter live counts. The [match table](matches.csv) includes any selected member of the 659 and the direct PMC links from the earlier evidence index. Blank index keys indicate no direct PMC link in that index. It is not an annotated list of all records returned outside the 659.

Run `python check.py` to reproduce the intersections. An optional raw cache directory verifies each ESearch response against its SHA-256 digest. Neither a search hit nor publication of an outcome establishes efficacy, a unique patient, or the sensitivity of either database to all EMC studies.
