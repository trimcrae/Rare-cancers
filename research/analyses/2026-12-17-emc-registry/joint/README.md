---
id: DOC-EMC-REGISTRY-JOINT-20261217
title: How many people had contrast imaging in the series behind a hip EMC report?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check the case, clinical sources and a proposed imaging association.
scope: One complete published case, a partial primary imaging paper and selected citing passages.
audience: [external reviewers, maintainers]
---

# All 19 patients had an enhancement category

[Starostin et al., p. 689](https://pmc-oa-opendata.s3.amazonaws.com/PMC10726336.1/PMC10726336.1.pdf#page=6) describe an MRI series of 12 patients. [Tateishi et al.](https://pubmed.ncbi.nlm.nih.gov/16220270/) report 12 men and seven women. The [primary study's Table 1](https://link.springer.com/article/10.1007/s00256-005-0021-0/tables/1) accounts for **all 19** in each signal column and after contrast. This closes the question of a smaller imaging subset raised in [maxgraft-18](../../2026-12-16-emc-combination/maxgraft/checks.csv). Retain one discrepancy across both checks. Its cause remains unknown.

| Printed group | People | Intermediate T1 | High T2 | Peripheral | Mixed | Diffuse |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EWS-CHN | 9 | 6 | 8 | 5 | 4 | 0 |
| TAF2N-CHN | 3 | 2 | 3 | 0 | 1 | 2 |
| TFG-TCH | 1 | 0 | 0 | 0 | 1 | 0 |
| NOS | 6 | 6 | 4 | 1 | 3 | 2 |
| Total | 19 | 14 | 15 | 6 | 9 | 4 |

The last three columns describe how tissue brightened after contrast. Peripheral enhancement was more common in the EWS group. Four of its nine tumors were labeled mixed and one unclassified tumor was peripheral. The study does not establish that a rim around a mass can identify its genetic subtype or distinguish it from a benign cyst. It lacks a separate count for simultaneous rim and septal enhancement.

## What depends on the analysis?

A [later review, Table 3, reference 233](https://pmc.ncbi.nlm.nih.gov/articles/PMC5929452/#T3) correctly reports 19 and gives **P < 0.05** for peripheral enhancement. The primary abstract states a direction without naming a test. For an exploratory check, classify mixed and diffuse as nonperipheral and treat tumors as independent.

| Comparison with 5/9 EWS | Fisher exact, upper tail | Fisher exact, two sided | Pearson, uncorrected |
| --- | ---: | ---: | ---: |
| 0/4 other named variants | 0.09790 | 0.10490 | 0.05739 |
| 1/10 all others including NOS | 0.04954 | 0.05728 | 0.03292 |

The two-sided calculation sums tables with probability no greater than the observed table at fixed margins. An upper-tail test for an excess in EWS would require advance justification. Small expected counts make Pearson's approximation fragile. The threshold is reproducible under some choices. The investigators' actual test, coding and comparison groups remain unknown. No confirmed statistical error follows.

## A one-person subgroup needs a second reading

Compare the TFG-TCH row with [Figure 3](https://link.springer.com/article/10.1007/s00256-005-0021-0/figures/3). Only one person has this label in both the abstract counts and Table 1.

- Intermediate T2 signal in panel a and bone involvement in panels c and d agree with the row. Panel b describes diffuse enhancement while the row says mixed. A selected slice might differ from the entire tumor. Switching to diffuse would change mixed and diffuse totals to eight and five. The peripheral count would remain six.
- The heading describes extension outside the compartment and panel c shows the authors' interpretation of the surgical specimen. The table lists zero for extension and one for bone invasion. The radiologists may have scored MRI alone or classified bone separately. [Figure 2b](https://link.springer.com/article/10.1007/s00256-005-0021-0/figures/2) describes growth beyond fascia in another group. Verify definitions and figure membership before changing either value.
- The abstract combines extension, bone and vessel invasion. Bone alone satisfies it for the singleton. For three TAF2N tumors, two extensions and one vascular invasion could cover two or three people. The reported three is possible. [Figure 1](https://link.springer.com/article/10.1007/s00256-005-0021-0/figures/1) illustrates hemorrhage without establishing its frequency.

## What happened in the hip case?

The [seven-page report](https://doi.org/10.1016/j.radcr.2023.10.075) describes one person with extraskeletal myxoid chondrosarcoma (EMC). The abstract attributes confirmation to biopsy while the detailed history places it after lung wedge surgery. The authors inferred a primary near the hip with lung spread. The groin excision spared the capsule.

The initial lung mass enlarged slightly over four months. The smaller nodules were unchanged then. After lung surgery, mild growth of nodules was reported three months after groin biopsy. After groin surgery, lungs were described as stable through month 18. At month 29 CT showed mild lung growth and a new 2 cm finding consistent with local recurrence. The 11 months between scans leave onset unknown. There is no formal treatment response assessment.

[Figure 4B–C](https://pmc-oa-opendata.s3.amazonaws.com/PMC10726336.1/PMC10726336.1.pdf#page=5) labels the bright images as fat-saturated proton density. The discussion describes T2. Other sequences might have been available. The [PMC deposit](https://pmc-oa-opendata.s3.amazonaws.com/PMC10726336.1/PMC10726336.1.json) identifies a published version with six image files including two for Figure 3. Page 687 and the [separate illustration](https://pmc-oa-opendata.s3.amazonaws.com/PMC10726336.1/gr3b.jpg) share the unexplained chromosome 20 label in a diagram starting with 9 and 22. No clinical result changes in the [published correction](https://pubmed.ncbi.nlm.nih.gov/38259711/). See the [preceding audit](../../2026-12-16-emc-combination/maxgraft/README.md) for consent uncertainty, byline and licensing details.

[Chebib et al.](https://pubmed.ncbi.nlm.nih.gov/27028835/) studied knees. A [separate series](https://pubmed.ncbi.nlm.nih.gov/11679947/) names a hip joint tumor. Its exact relationship to the capsule is unclear. In [a mixed study](https://pubmed.ncbi.nlm.nih.gov/9781944/) predominance around hip bones belongs to skeletal disease. [Kawaguchi et al.](https://pubmed.ncbi.nlm.nih.gov/12599237/) and Tateishi share an author. Patient overlap remains unknown. Avoid pooling. Reference 20 lists one malformed name and pages 174–180. The [indexed paper](https://doi.org/10.4236/ojo.2021.115017) lists Haug and Herzog and spans 170–182. The shorter range might be a pinpoint reference.

## Scope and replay

[Checks](checks.csv) and [coverage](coverage.csv) complete an AI pass through the hip report, all figures, results and 20 references. External source details remain open where indicated. The imaging series is partial. Its article and PDF routes returned subscription previews. The abstract, standalone table and first three figures were readable. PubMed links and the Crossref update filter yielded no correction for Tateishi. A failed exact title search was replaced with a broader search recovering the article.

[Passages](passages.csv) separates claims from reference links. OpenAlex returned 55 incoming records for Tateishi. OpenCitations returned 50 links, including 48 citing DOIs with two beyond the 55 and two links without DOIs. Those additional DOIs and both PMID-only leads were already tracked. Sixteen new leads from the 55 go to screening. The separate hip search returned 17 existing records. Three links to Starostin matched the prior search. Two discuss mimicry. Use in [Crompton et al.](https://pubmed.ncbi.nlm.nih.gov/39689620/) remains unknown. No inspected passage established transmission of the singleton discrepancy. The trace is incomplete.

Run `python -B check.py` here for ledger and numerical replay. With a local receipt cache, `python -B check.py /path/to/raw` uses lxml and PyMuPDF to verify hashes, read the table, compare captions and review row, match article files to the manifest and check references. [Sources](sources.json) records URLs, times, hashes where retrieved and unsuccessful requests. Visual comparison cannot validate a diagnosis.

**Next step.** Obtain the full [Tateishi methods and results](https://doi.org/10.1007/s00256-005-0021-0). Have a human independently match the singleton to the caption and identify the exact test and denominator for peripheral enhancement. Human verification is pending.
