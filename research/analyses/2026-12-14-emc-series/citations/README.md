---
id: DOC-EMC-MEIS-FORWARD
title: What papers citing the 117-case EMC series actually say about survival
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check the starting point, population and summary statistic behind repeated EMC survival figures.
scope: Forward links to Meis-Kindblom, accessible PMC text and linked PubMed records.
audience: [external reviewers, maintainers]
---

# When does the survival clock start?

**None of five exact repetitions of 90%, 70% and 60% says the clock starts when metastases appear.** Four further papers use these percentages as the upper ends of ranges. None of those four establishes that starting point either. This matters for a person whose disease spread years after diagnosis.

The [original abstract](https://pubmed.ncbi.nlm.nih.gov/10366145/) reports 117 cases, mentions metastases in 35 of 76 and then gives estimated survival at five, ten and fifteen years. Proximity cannot establish the denominator, time origin or which deaths counted. Keep the figures at series level until the original methods and curve legend are available.

- [Rao, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4274445/) separates median survival of 18 years from 12 years to metastases and eight to local recurrence. [Lubana, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4492482/) attributes an initial-diagnosis interval to reference 4 and the percentages to reference 8. Neither supplies the missing methods. The [pancreatic](https://pmc.ncbi.nlm.nih.gov/articles/PMC4305798/), [small bowel](https://pmc.ncbi.nlm.nih.gov/articles/PMC3506900/) and [thigh](https://pmc.ncbi.nlm.nih.gov/articles/PMC3362353/) case reports repeat the same numbers in background or discussion.
- [Stacchiotti](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) describes two series mostly treated for localized disease. The lower ends of the ranges match [Drilon's overall survival](https://pubmed.ncbi.nlm.nih.gov/18951519/) of 82%, 65% and 58%. Other range matches occur in [sequencing research](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/), a [case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9330136/) and a [review table](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/). Count these as repeated estimates.

## Two different claims to keep separate

**45 months.** The [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) under “Treatment of metastatic/unresectable disease” calls survival after metastasis a median. [McGrory's abstract](https://pubmed.ncbi.nlm.nih.gov/11153986/) calls it a mean. The latter describes three patients presenting with pulmonary spread and six developing metastases later among 13 initially localized cases. The abstract does not give the exact survival analysis set. Use “reported mean survival after metastasis” with that limitation. The [full journal text recovered separately](../han/README.md) also calls it a mean in both Outcome and Discussion and gives no separate median for survival after metastasis. The same review's 18 to 45 month range under systemic therapy cites Brodsky and needs a separate check.

**70% alive at ten years.** [Chiusole, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) assigns this to the authors' own lung-only subgroup and appends references 1, 15 and 18. The corresponding series-level ten-year values are 65% in [Drilon](https://pubmed.ncbi.nlm.nih.gov/18951519/), 84% in [Ogura](https://pubmed.ncbi.nlm.nih.gov/22678528/) and 70% in [Meis-Kindblom](https://pubmed.ncbi.nlm.nih.gov/10366145/). Numerical agreement with one cannot validate a subgroup or prove copying. Chiusole's methods specify several starting points and the site comparison reports p = 0.137. The [joint timing check](../italy/README.md) tests the curve and medians together. The [65–70% discussion mentioning metastatic disease](https://pmc.ncbi.nlm.nih.gov/articles/PMC9489176/) also gives no lung-only risk set.

## Coverage and checks

The [initial question](plan.txt) concerned Meis-Kindblom. The 45-month and lung-only checks were secondary. This is a targeted search of a single citation network, with no prevalence estimate.

- [PubMed](https://pubmed.ncbi.nlm.nih.gov/10366145/) returned 79 citing PMIDs. [OpenCitations](https://api.opencitations.net/index/v2/citations/doi:10.1097/00000478-199906000-00002) returned 275 links, 190 with PMIDs. There were 65 shared PMIDs and 204 in the union. Direct article IDs mapped 59 to the 60 PMC links. [PMC9813045](https://pmc.ncbi.nlm.nih.gov/articles/PMC9813045/) supplied its own PMID, bringing the total to 205. Of 85 OpenCitations links lacking PMIDs, 14 matched those records by DOI, including a duplicate link to [PMID 39086683](https://pubmed.ncbi.nlm.nih.gov/39086683/). The remaining 71 were unresolved.
- The [screen](screen.csv) covers 50 XML and ten HTML PMC texts, another 133 records with abstracts and 12 with neither available here. Of 189 PubMed abstracts overall, none matched the triple or 45 months. Flags record the triple in order, 45 months and 70%, respectively, as three binary digits. A dash means unavailable. The single-percentage search flagged 31 PMC texts and three PubMed abstracts, including unrelated statistics. Checks used paragraphs, tables and captions. Formatting, other languages, figures, supplements and different wording can hide matches. No inference about treatments follows from this screen.
- Run `python -B check.py` for internal checks. With lxml, append the directory containing archived responses named by [source key](sources.json) using the recorded hashes to verify hashes, regenerate matches in memory and compare. The optional `--build` mode rewrites both outputs and requires a corresponding JSON `.receipt` for each file. Online responses can change. These are AI-assisted readings awaiting independent human verification.
