---
id: DOC-EMC-LUNG-HOFVANDER
title: Primary EMC specimens and distant spread
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Distinguish the evidence for site, metastatic spread and treatment response.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Do the scores track later metastasis in primary EMC?

**Only two events.** This exploratory check on 12 December 2026 does not justify a prediction model. It asks a different question from either biopsy-site sensitivity or drug response.

[Hofvander et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13133608/) released expression data with time from diagnosis to metastasis or last follow-up. The [prior eligibility manifest](../../../autonomy/atlas-hofvander-validation-2026-09-06/metadata-manifest.json) identifies 13 EMC tumors. Removing one local recurrence and three previously reported cases leaves nine primary tumors. [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13133608.1/ccr-25-3740_supplementary_table_s1_suppts1.xlsx) confirms two metastases at 5 and 28 months, four observations censored at 15, 58, 62 and 120 months, and three with no follow-up. The primary sites include five thighs among the six followed cases. The sites of subsequent metastases are unspecified.

I applied the unchanged pilot rank method within all nine tumors, using exact gene symbols from the MET500 panels. Each event is compared only with patients followed longer without an earlier event. A higher score in the earlier event earns one point, a tie half. The 5-month event contributes five comparisons, including the later event. The 28-month event contributes three. **The same patients recur across comparisons.**

| Panel | Genes | Month 5 | Month 28 | Combined | As high or higher after shuffling |
|---|---:|---:|---:|---:|---:|
| Table 2-1 | 196 | 4/5 | 2/3 | 6/8 | 180/720 |
| Table 2-1 without GTEx lung peaks | 155 | 4/5 | 2/3 | 6/8 | 180/720 |
| Ten figure genes | 10 | 4.5/5 | 1.5/3 | 6/8 | 156/720 |
| Figure without GTEx lung peaks | 8 | 5/5 | 2/3 | 7/8 | 90/720 |

The last column enumerates all assignments of the six scores to the six observed follow-up records. It is a chance benchmark under exchangeability. Multiple overlapping panels and possible sequencing-year effects limit interpretation. The ten-gene result is especially dependent on the first event.

- Recalculating ranks over only the six followed cases gives 6, 7, 5 and 7 points out of eight, respectively. For the two broad panels, restoring [FAM19A3 under its updated name TAFA3](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:21590) leaves the nine-case result unchanged.
- After seeing the event counts I checked simpler explanations. Among the five with recorded sizes, larger tumor size alone earns 4.5/6 points against 5/6 for either broad panel. Among thigh primaries alone the broad panels earn 4/6. Incremental information remains unresolved.
- For a separate one-year comparison, one observed metastasis occurs by 12 months. Enumerating the eight possible combinations of the three missing one-year outcomes gives a fraction of event versus nonevent pairs favoring higher scores of 0.50–0.95 for either broad panel and 0.46–0.97 for the ten genes. These are hypothetical bounds, not observed outcomes.
- [Full output](results.txt) includes reranking after removing sequencing year 2019, leaving one event. It also includes all 12 primaries for ranking with the month-zero event excluded from follow-up comparisons. Avoid counting overlap cases as independent replications.

From this directory run `python outcomes.py` with Python 3.12, pandas 2.2.3 and openpyxl 3.1.5. It checks [the original v1.0.1 TPM and metadata files](https://doi.org/10.5281/zenodo.17866629) and Table S1 against the stored hashes. The script uses the neighboring inputs and results folders. Set `EMC_PILOT` to their enclosing directory if running elsewhere. The choice to investigate follow-up was post hoc. No site of metastasis or treatment effect is inferred.
