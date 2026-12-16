---
id: DOC-EMC-DIAGNOSIS-MODEL-20261216
title: Can the apatinib response and survival claims be reproduced?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Challenge the reported subtype comparisons with exact response tests and a conditional reading of two survival figures.
scope: Xie et al. 2020, all 33 analyzed patients and the three EMC labels, with a separate cited chemotherapy study.
audience: [external reviewers, maintainers]
---

# Do patients with EMC respond differently?

**The published counts show no clear difference in response across tumor types.** In the survival analysis, the printed estimate for EMC can be reproduced remarkably closely. Its uncertainty remains large. All 33 patients received apatinib. Even if their outcomes differed by diagnosis, natural differences among tumors could explain it.

[Original report](https://doi.org/10.2147/CMAR.S253201) · [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf) · [Public appendix](https://web.archive.org/web/20200627202040id_/https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) · [Registration](https://clinicaltrials.gov/study/NCT04260113) · [Plan](plan.txt) · [Checks](checks.csv) · [Source receipts](sources.json)

## Response is a separate question from survival

[Xie et al., p. 3515](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf#page=3) say that objective response rates differed significantly by histological subtype. No corresponding test is specified in this passage. The paper identified 40 patients and analyzed 33 after seven were lost to follow-up. The five denominators account for all 33.

| Diagnosis | Reported responses | Best partial response labels in Appendix Table 1 |
|---|---:|---:|
| Conventional | 3/20 | 4/20 |
| Mesenchymal | 1/4 | 1/4 |
| Dedifferentiated | 1/5 | 1/5 |
| Clear cell | 0/1 | 0/1 |
| Extraskeletal myxoid (EMC) | 1/3 | 2/3 |

One in three rounds to 33.3% at one decimal. Both the journal PDF and XML print 33.4%. The more important [count discrepancy](../../2026-12-16-emc-systematic/landmark/README.md) remains unresolved. Confirmation could account for the difference. No overall or lung response should be inferred from the target bars alone.

**Exact check.** Fix all five group sizes and the total number of responses. Under equal response probability, each possible table has weight equal to the product of five binomial coefficients choosing the responders in each group. Divide by the number of ways of choosing all responders among 33. Adding the probabilities of tables no more probable than the observed one gives the two-sided Fisher–Freeman–Halton p-value. There are 120 tables for six responses and 186 for eight.

- The published six give **p = 0.7769**. Pearson’s approximation gives 0.9162, with sparse expected counts making the exact test preferable.
- All eight appendix labels give **p = 0.5163**. Even allowing any six of those eight to qualify, all eight distinct allocations among subtypes give p between 0.1464 and 1. This conditional exercise cannot recover confirmation status.
- On p. 3514 the authors use similar language about a separate [chemotherapy cohort](https://pubmed.ncbi.nlm.nih.gov/24099780/). The p-value of 0.04 there belongs to that study. Its abstract specifies clear-cell **chondrosarcoma** where Xie writes clear-cell sarcoma. Keep both the treatment and diagnosis attached to the original comparison. No claim about how the wording arose is warranted.

**Suggested reading.** Give response counts by diagnosis, stating which source and definition were used. Remove the assertion of statistical significance unless a different analysis can substantiate it. Sparse data also prevent concluding that response probabilities are equal.

## A six-month estimate fails a subgroup check

[Xie p. 3518](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf#page=6) gives **50.5%** progression-free survival at six months among 20 conventional cases. How low could this number be under [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf#page=5)?

The pooled graph starts with 33, with seven events and 19 remaining at six months. Under ordinary unweighted Kaplan–Meier analysis from treatment start with no delayed entry or boundary ambiguity, this leaves seven censors. There are 3,432 orders of those seven events and seven censors. Only one gives the Table 2 pooled limits of 55.90% and 87.75% after rounding under a log–log Greenwood interval. The risk counts at those events are 31, 29, 28, 26, 25, 24 and 21. These independently match the [earlier graphical reading](../../2026-12-16-emc-survival/apatinib/README.md). The resulting pooled estimate is 75.91%, retaining the earlier discrepancy.

At each event at most 13 of those at risk can be outside the conventional group. Hence at least 18, 16, 15, 13, 12, 11 and 8 conventional cases respectively remain at risk. A group event multiplies its survival by one minus the reciprocal of that count. Other events leave group survival unchanged. Giving the group every early departure attains the lowest product, **55.62%**. No individual pairing is needed.

To drop the confidence-interval assumption, keep only the first seven pooled curve heights. Of all 3,432 orders, two fit within two pixels, 82 within seven and 1,329 within twenty. Their minimum conventional estimates are 55.62%, 54.26% and 51.76%. These checks even allow early orders inconsistent with later steps or the three-month risk table. They still rule out 50.5% under the assumptions. The counts at month six alone do not. Different analysis versions, denominators, timing or weighting require clarification. No individual or EMC estimate follows.

## Does the forest plot hold up?

**Yes, under a plausible ordering.** The [Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/CMAR-12-3513-g0004.jpg) subtype model can be reproduced without requiring an event assignment to any specific conventional patient.

1. Use the [appendix fields](appendix.csv) in published order. Codes follow Appendix Table 1. The interval runs from treatment start to the date field, substituting 2 February 2020 only for the five blanks. The lag runs from diagnosis to treatment, retaining one negative value. Progression patterns are separate from survival events.
2. Locate falls and crosses in Figure 2 using the embedded 4499 × 3771 image. The interval from column 436.5 to 4429 corresponds to 42 months. Rows 209.5 and 3092 represent 100% and 0%. The [script](check.py) gives the fitted risk sequence and approximate day positions using 30 days per month. It checks marks against the original pixels. Some overlap. The horizontal resolution does not determine all exact days or resolve adjacent events around days 642–643.
3. Align the 13 nonconventional intervals to the compatible positions and assign all others to the conventional group. This assumes a common analysis clock and that the near-coincident mesenchymal and conventional events occurred in the order of their appendix dates. Fit a categorical Cox model with conventional type as reference and two-sided Wald tests. The lone clear-cell interval ends at the last event with nobody else at risk. Its coefficient has no finite maximum here. Taking the limiting fit removes this case from earlier denominators and leaves a constant final term. The printed p = 0.99 for clear cell merits caution.
4. For EMC the estimated hazard ratio is **0.30977**, with 95% limits 0.06657–1.44159 and **p = 0.13524**. Rounding gives every printed number. The mesenchymal and dedifferentiated rows also agree to displayed precision. The conventional curve in this example crosses half at 210 days, matching the seven-month median, while its six-month height is 64.20%. Use it only to test feasibility.

**What could explain p = 0.08?** The same EMC contrast gives score and likelihood-ratio p-values of 0.1171 and 0.0938. Reversing the two late events gives Wald p = 0.0975. Treating them as tied and conditioning on the two failures among three at risk in the limiting subtype fit gives likelihood-ratio p = 0.0841 but changes the hazard ratio to 0.28. A separate binary contrast pooling all 13 rare variants against conventional disease gives Wald p = 0.0813 under the day ordering. The paper reports 0.06 for that pooled comparison. Several tests can give numbers near 0.08. The source of the prose value is unresolved. A swap is unproven.

The methods use 0.05 for entering variables in the multivariable model. That is a screening rule. Both p-values reported for EMC exceed it. Describe the finding as an uncertain association within the treated group and withhold claims of a specific drug advantage.

### A check on time before treatment

Under the same scenario, 29 of 33 displayed or cutoff-derived intervals align to candidate day positions. Leave four conventional intervals ambiguous, including the close alternatives near the first censor. Of 24 permutations into four residual slots, one reproduces all nine Figure 4 contrasts for sex, performance, disease location, primary site and prior treatment to two decimals. This combines maxillofacial and rib sites as “others.” Absolute differences between interval and graph in the four remaining positions are about 1, 163, 365 and 365 days. These are discrepancies under fitted assumptions. Do not infer exact dates, event causes or year corrections.

**Test against a row kept out of that matching step.** Eleven of 33 appendix lags exceed 24 months using 720 or 730 days. Their fitted hazard ratio is 1.34673 with limits 0.53821–3.36984 and p = 0.52469. All four values match Figure 4 after rounding. Table 1 gives 17 of 33. The earlier illustrative two-year repair to the isolated negative lag leaves the 24-month split unchanged. A 12-month split recovering 17 under that repair gives 0.93 instead of 1.35. Favor the appendix split for reproducing the plot, leaving true dates and model input unresolved.

## Versions and next checks

The [preceding citation table](../../2026-12-16-emc-survival/apatinib/citations.csv) records coverage gaps. Rechecking three actual passages, [Stacchiotti, ref 61](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) retains the one partial and two stable EMC cases, [Albarrán, ref 117](https://pmc.ncbi.nlm.nih.gov/articles/PMC9697271/) preserves six overall responders and [Remiszewski, ref 42](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650801/) reports one of four mesenchymal responses. These passages do not repeat the specific response significance claim. Do not extrapolate beyond them. The same-day Crossref update query returned zero. This does not establish absence of all notices.

Run `python -B check.py` with NumPy and SciPy or append the external archive directory for hash, XML, Word, registry, graph and PDF checks with PyMuPDF and Pillow. The plotted numbers and legends require separate human reading. This AI reconstruction extends the prior study family. It cannot determine actual individual trajectories. A human should independently mark the close steps, check test names and confirm manuscript versions. The original analysis set, dated endpoints, tied-event handling, response confirmation log and model output would resolve the remaining disputes.
