---
id: DOC-EMC-FFPE-DESIGN
title: Paired preservation check design
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Fix the preservation contrasts before reading expression values.
scope: Public paired tumor RNA datasets.
audience: [external reviewers, maintainers]
---

# Paired preservation check

Written 13 December UTC after reading Yamada results, series metadata and file headers, before extracting expression values or any score. This is a local design note, not a preregistration.

**Primary question.** Does the Table 2-1 signed score shift higher in formalin-fixed paraffin-embedded (FFPE) material relative to fresh-frozen material from the same sarcoma case? This direction is motivated by the Yamada association with lower detectable signal. The preservation contrast does not assume FFPE inevitably reduces measured signal.

Use all reciprocal pairs in GSE71119 and GSE71120 with linked expression data, regardless of quality score. Require the FFPE matrix columns to match counterpart frozen sample IDs. Check for mismatches. Also show each quality category separately, without assuming its order until verified. Calculate rank correlation between the category code and paired change. Inspect gene coverage, nonzero features and any unclear scale.

Keep the existing trial signs and normal-lung exclusion exactly as in the 12 December analysis. Score all pairs together within each series comparison. Collapse multiple measurements per exact gene symbol by sample median. Rank each gene across all paired samples using mean ranks for ties, scaled by sample count. Average the positive ranks and subtract the mean negative rank for a two-sided list. Use complete measurements only. Report FFPE wins, ties and losses, median paired shift, exact two-sided sign-test benchmark on nonties and leave-one-pair-out stability. Report the no-lung-peak subset, ten Figure 2C genes and 52 Table 2-4 genes as secondary checks. Include gene direction concordance based on the median paired difference and both sign subsets separately. Use all-pairs win rates as context only.

Additional array checks, analyzed separately without pooling, are paired colorectal GSE86557 and GSE86559 if sufficient mapping is available, and distinct breast cancer deposits GSE234686 and GSE236723 (research-only data with source caveats). GSE236725 could overlap and will not add independent subjects. Use platform annotation exact single symbols. Report mapping shortfalls, assay and processing differences. Withhold conclusions for very sparse panels. No response labels, clinical prediction or claim about what specifically caused any trial result.

## Additional checks specified before scoring

Metadata show different library preparation and sequencing depth between preservation arms. RNA-seq values include a repeated negative floor in the first rows. Use the global minimum as a lower-limit indicator when shared by both series. Count genes above that floor, show a sensitivity restricted to genes above it in at least 80% of specimens, and check Spearman association between paired broad changes and paired numbers above floor. For the primary series only, compare all four mean paired score shifts with 5,000 signed panels matched on pooled mean and standard deviation deciles, excluding the union of tested genes. Include both tails separately and use a fixed seed. Use original (unfiltered) score ranks for quality strata.
