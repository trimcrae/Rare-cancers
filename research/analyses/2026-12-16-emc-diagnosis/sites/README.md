---
id: DOC-EMC-DIAGNOSIS-SITES-20261216
title: Who enters the registry models of lymph node involvement?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile study flow, registry subsets and unreported regression denominators.
scope: Liu et al., seven supplements, the four-group survival figure and selected univariate estimates.
audience: [external reviewers, maintainers]
---

# One exclusion count can be repaired

The [Liu study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9303001/) reports 2,698 people with distant spread removed from a group of 17,937, leaving 15,248. **Use 2,689 for that subtraction.** [Figure 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/fonc-12-890040-g006.jpg) gives an independent check. Its starting counts are 2,130 with distant disease only and 559 with both distant and nodal disease. The other two groups contain 14,726 and 522. The reported proportion of node-positive patients without distant spread survives at 522/15,248.

For **EMC**, keep three denominators. [S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_1.docx) has 459 registrations. Table 1 has 25 with distant spread among 164 assessed, with 23 involving lung in S6. [S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_7.docx) has 7 node-positive among 99. Figure 1 and the Results do not identify the intersection of those last two analyses within EMC. [Earlier work](../../2026-12-15-emc-bone/mixedbone/README.md) found that 4–6 of the six records with bone disease must overlap lung under a shared cohort. At least 15 of the 23 lung records lack all three other recorded sites even if the six bone, one brain and one liver records each use a different lung record. At most 19 can lack them since only two people with distant disease could be outside the lung group. This uses published counts for four named sites only. No time to metastasis or suitability for surgery can be inferred. The [S2 survival series](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_2.docx) gives neither the risk counts nor separate lung subgroup survival.

[Figure 5A–B](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/fonc-12-890040-g005.jpg) supports a tighter assumption. The counts with one through four recorded sites are 3,190, 854, 238 and 17. Together they account for all 4,299 patients and 5,680 recorded sites, matching S3–6. The four starting counts in panel B sum to exactly 3,190. At all eleven displayed times, the sum matches the one-site row in panel A. This strongly supports a one-site comparison in panel B. If these four sites cover all 25 EMC cases too, the two people without lung involvement must use at least two of the eight other site entries. The [earlier 17–19 bound](../../2026-12-15-emc-bone/mixedbone/README.md) then follows. Enumeration confirms all three possibilities.

**Figure 5E does plot an EMC survival curve.** It gives no EMC starting count. It might describe the subset above or include people with other sites. The p-value compares multiple diagnoses. Do not assign 23 people to the curve or quote the p-value as specific to EMC.

The page 9 Discussion compares the overall node-positive fraction with that in the subgroup without distant disease. The reported 6.02% corresponds to 1,081/17,937 truncated at two decimals (6.03% with nearest rounding), versus 522/15,248 or 3.42%. The denominators overlap. A diagnostic Pearson calculation ignoring overlap gives 121.496, different from the stated 110.539. An independent-group comparison of patients with and without distant spread, 559/2,689 versus 522/15,248, gives 1,217.090 and answers a different question. The direction is clear. The exact published test remains unresolved.

## Why a second discrepancy might reflect different patients

In the full four-group table, the odds ratio relating distant spread to node involvement is (559 × 14726)/(2130 × 522) = 7.404. [Figure 7A](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/fonc-12-890040-g007.jpg) reports 7.983 with 95% limits 6.583–9.680. A smaller sample could explain this. Neither result estimates an association specific to EMC.

[Code](check.py) enumerates integer cells under a stated model. Assume unweighted univariate logistic regression on one shared subset, independent observations, no imputation, conventional log-Wald 95% limits, rounding to three decimals and the named histology groups nested within [Table 2](node.csv) and S7. Allow the residual category to contain the two unlisted larger histologies and S7. Dermatofibrosarcoma has zero positive cases and an unavailable estimate. Each other printed subtype comparison uses the same liposarcoma reference.

For reference negatives n and positives k, subgroup negatives x and positives y, the odds ratio is ny/(kx). The variance of its logarithm is 1/n + 1/k + 1/x + 1/y. At each k and y, substitution gives a term (1 + OR × k/y)/n. Bound n by the widest and narrowest log interval possible under rounding, then enumerate admissible x and test both limits and the estimate. This reduces enumeration without selecting one favorite fit.

- The first three contrasts leave 809, 11 and then one reference pair. That pair, 2,313 negative and 27 positive, works across all eleven estimates and 22 limits. The finite categories including the reference give 9,906 negative and 469 positive records. At most 557 additional records from the zero-positive category could enter.
- With that range and a common set of patients, the three grade contrasts yield one compatible allocation. Grades I–IV have (negative, positive) counts of (2373,20), (2125,60), (2170,157) and (3357,232). This totals **10,494**, including 119 additional negatives compared with the finite subtype rows. These are inferred counts conditional on the stated assumptions.
- Holding the total and positive count fixed, distant disease cells of (999,220) with distant spread and (9026,249) without reproduce 7.983 and both limits. Race, sex, age, diameter and anatomical location also admit examples at this total. The script checks all printed odds ratios and interval limits in these univariate groups. These are checks of margins, without a joint patient table. They cannot identify who was omitted, why or whether the adjusted analysis used the same set.
- Precision matters. Substituting 1.96 for the normal 97.5th percentile loses the common solution at the fourth subtype. Weighting, other category definitions, different samples or interval methods could change the inference. Retain the reported regression separately. Confirm the actual denominator against analysis code or case-flow output.

[Receipts](sources.json) include journal and PMC PDFs with identical bytes, all seven tables, figures and the cached XML. The update query returned no Crossref record. The [citation check](../additions/README.md) follows the registry into later reports. Run the script alone for the arithmetic and add a raw directory for the source cross-check. Independent human verification should start with both sets of risk counts and all digit transcriptions, especially interval rounding.
