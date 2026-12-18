---
id: DOC-EMC-LINK28-20261218
title: Which cases and citations can we link?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test proposed case matches and track a repeated dose unit.
scope: Historical abstracts, partial reports, supporting documents and targeted citations under amendment 3.
audience: [external reviewers, maintainers]
---

# Which cases and citations can we link?

## One plausible overlap remains open

The [2003 description](https://pubmed.ncbi.nlm.nih.gov/14708728/) and [Swedish S1 row 199](../swedish/README.md) share sex, deep location, 11 cm diameter, TAF15–NR4A3 and metastasis at presentation. The earlier report describes a 49-year-old with a thigh tumor and a groin node. S1 records age 48 and groin, without tagging the sample as metastatic. That could reflect different sites or dates of observation. No public key establishes identity. Keep both records, leave the overlap unresolved and avoid assigning a nodal or pulmonary site to the Swedish event.

Both [DOI forms](https://doi.org/10.1080/716100782) resolve in Crossref to [one report](https://doi.org/10.1080/01913120390239999). The [earlier 18-tumor analysis](https://pubmed.ncbi.nlm.nih.gov/12378528/) has compatible partner groups. Its indexed abstract cannot map the three Swedish cases marked MDB 9736. The accompanying [checks](checks.csv) distinguish the counted tests and the missing case key.

## Two gene names to preserve

- [Chen et al.](https://pubmed.ncbi.nlm.nih.gov/41755350/) and the Swedish investigators both describe FUS–NR4A2. The largest tumor in the five-case abstract is 16 cm. The Swedish tumor is 18 cm and has a metastatic event at month five. These accounts do not justify a merge. Crossref online dates alone cannot adjudicate discovery priority.
- [An earlier HSPA8 report](https://pubmed.ncbi.nlm.nih.gov/28383167/) and Swedish S3 row 71 describe NR4A3 as the other partner. [Barresi et al.](https://link.springer.com/article/10.1007/s00428-025-04352-7) identify NR4A2. Their [supplement](https://static-content.springer.com/esm/art%3A10.1007%2Fs00428-025-04352-7/MediaObjects/428_2025_4352_MOESM1_ESM.docx) supports a chromosome 13 loss. Table 2 and the figure caption give overlapping intervals with different endpoints. Keep both until the interval definitions and build can be compared. The main text was unavailable.

## Which clinical claims survive?

[Two sinonasal cases](https://pubmed.ncbi.nlm.nih.gov/12909830/) received radiotherapy. The abstract reports regression in one. No individual lesion measurement, time point or formal response classification follows. A [separate French title](https://pubmed.ncbi.nlm.nih.gov/16337717/) names regional nodal disease. Obtain both case narratives.

The [mixed trial](https://www.nature.com/articles/s41467-022-30874-8) specifies a flat nivolumab dose in Methods and a weight unit in Results. The [registered intervention](https://clinicaltrials.gov/study/NCT03282344) and protocol support the former. The [review and supplement](../surgery/README.md) repeat the Results unit. Treat this as one mixed-study reporting issue. The source spreadsheets identify ten efficacy subjects in the conventional or dedifferentiated chondrosarcoma cohort. Their tumor measurements cannot establish an EMC response. The unspecified group remains open.

## Citation and version boundaries

The [Moroccan review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376321/) and four citing articles in [the paired clinical and AYA audit](../morocco/README.md) use the references for broader background. The [Swedish citing review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13591212/) discusses subtyping and prognosis generally. No inspected passage repeated the EMC-specific discrepancies.

The Japanese registry study has [version 1](https://doi.org/10.21203/rs.2.20871/v1), [version 2](https://doi.org/10.21203/rs.2.20871/v2) and a [journal report](https://pubmed.ncbi.nlm.nih.gov/33791777/). The link labelled latest in metadata returned the identical v2 file. A version-specific URL recovered v1 with its earlier title. Both PDFs cite Tricoli for the age comparison. The 7,759 demographic records and 5,853 prognosis records serve different analyses. The gap of 1,906 does not identify a single exclusion reason. Neither the pooled high-grade and low-grade groups nor myxoid liposarcoma identify EMC. Recover the final tables and citing passage before closing the journal check.

[Receipts](sources.json) include failed routes. The multilingual query in swede returned two French records. No inference about the size of the Swedish literature follows. Compare [versions and IDs](../additions/discovery.csv), [coverage](coverage.csv) and [independent readings](../challenge.csv). All reports in this section remain partial. Run the local check with an optional cache directory for the original comparisons.
