---
id: DOC-EMC-FFPE
title: RNA scores in paired frozen and preserved tumors
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test whether preservation and processing can move the published gene sets within a single sarcoma case.
scope: Public paired tumor expression profiles without treatment-response contrasts.
audience: [external reviewers, maintainers]
---

# Can processing move the RNA scores in the same person?

**Yes, especially for the ten signaling genes. The broad responder pattern was much less reproducible.** In 41 sarcoma cases we compared two preparations of tumor material from the same case. This holds the person constant. Nothing in the calculation uses their treatment or response. Tissue regions and laboratory methods can still differ.

These exploratory results make it worth asking the trial investigators about specimen quality. They do not establish why the [original EMC groups](../../2026-12-12-emc-lung/figure/README.md) differed or whether anyone benefited from pazopanib. No EMC subset was identifiable in these paired metadata.

## The sarcoma result

For each gene, rank the 82 samples together. Compare each patient's score in formalin-fixed paraffin-embedded material (FFPE) with that patient's fresh-frozen material. A higher score follows the sign convention from the [2019 supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf). The broad score subtracts the average rank of genes expected to fall from that of genes expected to rise. Both groups of genes can fall together and still produce a higher score.

| Published list | Genes available | FFPE higher | FFPE lower | Median change in score |
|---|---:|---:|---:|---:|
| Table 2-1, broad, primary check | 198/200 | 25 | 16 | +0.008 |
| Broad excluding normal lung peaks | 157/159 | 29 | 12 | +0.033 |
| Figure 2C, signaling | 10/10 | 2 | 39 | −0.349 |
| Table 2-4, blood vessel formation | 52/52 | 3 | 38 | −0.104 |

The median change is in units of fractional ranks. It does not measure a percentage change in RNA or a clinical effect.

* **The full broad list gave little evidence of a consistent increase.** The two-sided sign test gave 0.21. Of 198 genes, 53 had median changes in the trial direction, 63 had zero median change and 82 went the other way. Of 5,000 unrelated panels matched on average expression and variability, 2,499 had a mean signed change at least as large. Restricting to the 193 genes scored in [Yamada](../../2026-12-12-emc-lung/drug/README.md) gave 23/41 higher.
* **Weak measurements matter.** FFPE had fewer genes above the shared measurement floor in 38/41 pairs. Keeping only genes above that floor in at least 80% of specimens left 64 broad genes and 13/41 higher scores. For the version excluding lung peaks, the apparent advantage fell from 29/41 to 17/41, with 51 genes left. This changes the panel and could discard real biology.
* **The signaling genes fell together.** All ten had lower median measurements in FFPE. Their score change tracked change in the number of genes above the floor (Spearman 0.78). Even after first ranking genes within each specimen to reduce global scale shifts, the ten-gene score was lower in 34/41. The original fall was part of a broader effect. Of 5,000 matched panels, 228 fell by at least as much on average.

The [Yamada comparison](../../2026-12-12-emc-lung/drug/README.md) used FFPE specimens in **both** response groups. Its raw array signal metric differs from an RNA sequencing floor. The ten-gene score barely tracked that array metric. In the paired sarcomas the strongest finding was a **decrease** in that score, while the original EMC dimensional responders scored **higher**. This would fit a processing explanation only under a particular imbalance in handling or signal, which these data cannot establish. The 2019 supplement's mention of FFPE for a diagnostic assay alone does not establish identical processing for the ten RNA samples.

## Can we transfer the direction to other studies?

Here each cell is the number of pairs where FFPE scored higher. No cohorts were pooled.

| Other paired arrays | Broad | Without lung peaks | Ten signaling genes | Blood vessel formation |
|---|---:|---:|---:|---:|
| Colorectal, 54 pairs | 29 | 34 | 0 | 12 |
| Breast J04, 31 pairs | 12 | 12 | 27 | 31 |
| Breast J05, 14 pairs | 4 | 6 | 13, one tie | 14 |

Large differences in overall intensity make direct comparisons uncertain. Ranking probes within each colorectal specimen first changed the ten-gene result from 0 to 43/54. The breast arrays moved in the opposite direction from the original sarcoma sequencing comparison. Tissue, platform, preservation and processing are entangled. Applying one correction factor across studies would be unjustified.

**Decision.** Preserve the ten-gene and broad questions separately. Before training a predictor, check the trial's RNA handling, material age, quality measurements, collection site and response for the same specimens. A reproducible score difference in another dataset would still need a relevant treatment comparator to establish specific benefit.

## Sources and audit

1. [Lesluyes et al.](https://pubmed.ncbi.nlm.nih.gov/26916546/) and [GSE71119](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE71119) with [GSE71120](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE71120) provide the paired sarcomas. Of 136 frozen profiles, 41 had reciprocal links to all 41 FFPE profiles. The FFPE matrix header contains the frozen counterpart IDs. The script verifies both directions and reorders by ID. Frozen samples used poly-A enrichment and FFPE samples used ribosomal RNA depletion. Extraction, library preparation and sequencing depth also differ. This comparison cannot isolate fixation, storage time or degradation alone.
2. The sarcoma matrices share 18,986 rows complete in paired samples. The common minimum of −9.965784 is a repeated numerical floor. It serves as a descriptive signal check, with no claim that it is an experimental detection limit. [Strata](strata.csv) retain GEO's FFPE quality codes as given. Their grading thresholds were not verified. The Spearman coefficients use numerical codes. Counts above floor are separate observations.
3. [GSE86557](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE86557) and [GSE86559](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE86559) share 54 DS identifiers and GPL15048. [GSE234686](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234686) and [GSE236723](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE236723) use GPL570. These breast data are research-only checks. The [study](https://doi.org/10.3892/or.2019.7358) depositors caution that archival records were revised. J04 relies on matching title identifiers, J05 also supplies pair labels. Distinct deposits may overlap.
4. Files in [sources.tsv](sources.tsv) list URLs and SHA-256 checksums. Gene signs and normal lung peaks come unchanged from the [12 December inputs](../../2026-12-12-emc-lung/inputs/) and [mapping](../../2026-12-12-emc-lung/results/mapping.csv). Use exact symbols and complete measurements. For arrays, retain probes shared between preparations, remove incomplete probes and combine multiple probes per symbol by their median. Assign average ranks to ties and divide each rank by the sample count. Separate positive and negative means receive equal weight where both exist. The program rounds changes to 12 decimals for ties. Unadjusted sign tests on nonties, leave-one-pair-out reranking and all-pairs descriptive fractions are in [summary](summary.csv). Each all-pairs fraction reuses observations. It is a context check only.
5. [Matched](matched.csv) panels share sign counts within crossed pooled mean and standard deviation deciles, without replacement within a draw. Background excludes the union of the four panels. These checks do not match on coexpression and original gene selection. [Sensitivity](sensitivity.csv) and [identity checks](checks.csv) address follow-up concerns. Nineteen of 41 FFPE RNA profiles had their named counterpart as the highest genome-wide rank correlation among frozen samples. The median counterpart rank was second. This cannot independently authenticate the pairs. No cases were reassigned or removed.
6. See the [design note](design.md) and [subsequent choices](followup.md) for timing. [Per-pair changes](changes.csv), [coverage](coverage.csv) and [gene directions](directions.csv) contain derived results only. This targeted search does not guarantee coverage of every paired dataset.

Run `python analyze.py` with Python 3.12 and the [existing versions](../../2026-12-12-emc-lung/requirements.txt) of NumPy, pandas and SciPy. The default verifies all eight CSVs and downloads roughly 78 MiB. Use `--cache DIRECTORY` to reuse data or `--base PATH` to locate the original analysis elsewhere. Only `--write` updates the processed CSVs.
