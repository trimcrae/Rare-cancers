---
id: DOC-EMC-RESPONSE-KOREA
title: "Testing the EMC signatures in a combination trial"
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Describe a separate transfer test with clinical outcomes and tissue staining.
scope: Linked public data for pretreatment sarcoma biopsies.
audience: [external reviewers, maintainers]
---

# Does the RNA pattern recur in another treated group?

**Partly.** In a second sarcoma trial the broad score ranked formal responders higher in 129 of 171 comparisons. For the less stringent question that helped select these genes in EMC, whether the tumor shrank at all, the result was 99 of 187. Just five comparisons for formal response were between people with the same named diagnosis. This cohort cannot validate an EMC treatment test.

## Who was measured

The [Korean phase II study](https://doi.org/10.1038/s41467-024-44875-2) gave pazopanib plus durvalumab to 47 participants. Of 46 evaluable patients, 33 provided optional pretreatment tissue and 28 samples passed RNA checks. The authors reported no EMC category. All 28 expression profiles linked to a published response, a size change and progression follow-up. Nine had a complete or partial response. The remaining 19 had stable or progressive disease. See the [source worksheet crosswalk](../sarcoma/sarcoma-review.md) and [download receipts](inputs.json). These are selected, mixed sarcoma diagnoses on combination therapy. A treatment comparison is impossible.

The [analysis plan](../decision.md) prioritized the broad list and formal response before calculating scores. It was written after seeing the Japanese results. This is an exploratory transfer analysis. The other endpoints and lists, with the [post-result challenges](challenge.py), help explain the result. They provide no additional independent cohorts.

## What was compared

[All published sample keys and derived values](profiles.csv) · [Gene mapping](mapping.csv) · [Full panel results](panels.csv)

Start with all 32,738 count rows, including zeros. Use the exact GTEx v8 gene symbol to Ensembl mapping, discarding ambiguous or missing mappings. Of 200 signed entries, 191 mapped to the count matrix. Divide each gene count by total counts in that sample and multiply by a million. Rank each gene across the 28 samples, using midranks divided by sample count. Subtract the mean rank of the 44 negative genes from the mean for the 147 positive genes. No training or cut point is involved. Results for other lists use the same rule and the available directions.

Compare every person with the specified outcome to every person without it, scoring a higher value as one and a tie as half. A value of 50% would mean no ranking advantage. Repeated appearances of the same person do not create independent observations. For the three main lists, resample people within the response groups 10,000 times, recalculating ranks each time. The reported intervals are the 2.5th and 97.5th percentiles. They are conditional on this selected sample and ignore uncertainty from earlier gene selection and differences in diagnosis.

| Question for the broad list | Comparisons in the expected direction | Fraction |
|---|---:|---:|
| Formal response, 9 versus 19 | 129/171 | 75.4% (bootstrap 95% interval 55.0–93.0%) |
| Formal response after removing 41 genes whose reference expression peaks in normal lung | 132/171 | 77.2% |
| Any recorded decrease in size | 99/187 | 52.9% |
| No growth or at least 183 days progression-free | 91/152 | 59.9% |
| Longer progression-free follow-up, ordered comparable pairs | 183/321 | 57.0% |

The signed size change has rank correlation 0.225 with the score when expressed as a reduction. The third outcome uses size change below zero. The fourth approximates the earlier Japanese classification, using change at or below zero or at least 183 days without progression. It compares 19 to 8, leaving one early censored case with growth unresolved. The last row requires a recorded event for the shorter of two distinct follow-up times. It uses the source PD flag. These definitions can yield different results in the same people.

## What weakens or supports this reading

- **Diagnosis mix.** [Stratified comparisons](strata.csv) give 4/5 within identical named diagnoses, only MPNST and synovial sarcoma. Excluding three “others” leaves 8 responders and 17 nonresponders. For these patients the pooled score gives 109/136. Keeping the number of responses fixed for each diagnosis, all 12 possible allocations have a median of 104/136, and three reach at least 109. Much of the pooled separation survives even when response labels change within diagnosis. This check has little resolution.
- **Tissue source.** [Earlier tables](https://pmc.ncbi.nlm.nih.gov/articles/PMC10101793/) identify ten primary and seven metastatic biopsies among the 28. YCC17 changes from stable to progressive in the later report, preserving the binary classification. Within primary and within metastatic material the score wins 18/25 and 7/10 respectively. Metastases score higher than primary samples in [42/70 comparisons](origin.csv). The organs are unresolved. These data cannot distinguish a lung-specific effect. Among 15 linked tumor purity measurements, rank correlation with the score is −0.43.
- **Measurement.** Normalizing by the 75th percentile count gives 131/171. Restricting to genes also detected on the [Japanese arrays](../raw/README.md) in at least 19 of 23 or in all 23 specimens gives [130/171 and 136/171](transfer.csv). Removing weaker probes elsewhere does not remove the Korean result. Of 5,000 random signed lists matched on mean and variability of log(1 + counts per million) using crossed deciles, 201 perform at least as well. [Controls and sensitivities](challenges.csv) exclude genes from all tested lists from the sampling pool. Other lists, including the endothelial reference, also rank responders higher. These are descriptive comparisons across correlated lists.
- **Independent tissue measurement.** The ten-gene score wins 120.5/171 for response. Its rank correlation with the authors’ estimate of blood vessel lining cells from RNA is 0.681. Against actual vessel staining (CD31, 25 linked specimens) it is 0.243, falling to 0.021 after centering ranks within repeated named diagnoses. The independent 18-gene endothelial reference gives 0.554 with vessel staining. The original ten EMC specimens suggested an inverse relationship between VEGFA RNA and CD8 cells. Here the correlation with CD8 staining is 0.105. [Full assay table](assays.csv) includes leave-one-out ranges and other controls. The staining is a different assay, with no guarantee of identical tissue regions.

## Replay

From the analysis directory, run `python korean/analyze.py` and `python korean/challenge.py`. Both download the hashed inputs if needed. Add `--cache DIRECTORY` to reuse the Korean inputs and set `GEO_CACHE` to an existing directory for the Japanese raw data. The scripts verify the CSVs by default. The latter also imports the previous day’s matching routine. Use `--write` only for intentional regeneration.
