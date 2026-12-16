---
id: DOC-EMC-COMBINATION-TWOBLOOD-20261216
title: What did the two Eastley blood studies actually measure in EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate the two explicit EMC observations from pooled claims, test the underlying calculations and document changes in later reports.
scope: Two primary mixed sarcoma studies, their public supplementary files, a linked registry and selected citing passages.
audience: [external reviewers, maintainers]
---

# A negative blood test during documented progression

In [Eastley 2018](https://doi.org/10.18632/oncotarget.24278), the only participant explicitly labeled with extraskeletal myxoid chondrosarcoma (EMC) had **progressive metastatic disease and no detected tumor DNA** on the study blood test. There was no matching tumor sample available to test whether this panel could detect that person's cancer. This is one missed signal in a person known to have disease. It cannot tell us how often this happens. No organ-specific progression or treatment response is established.

The [2020 study](https://doi.org/10.3390/ijms21124483) followed one person with localized EMC through surgery and adjuvant radiation. Total cell-free DNA in plasma fell from 15 to 7.8 ng/mL between surgery and first follow-up. **The 48% drop describes DNA from all sources in blood.** A separate assay that looked for one variant observed in the tumor was negative. No recurrence was reported through 30.1 months. Neither measure quantifies tumor shrinkage.

These reports describe two distinct observations with different recorded sex, clinical setting and assay. Both cite ethics reference 14/NE/1192. The later study explicitly reuses the earlier metastatic and control data in supplementary Figure S1. Count those comparisons once. The two illustrated pulmonary recurrences in the later paper were in undifferentiated pleomorphic sarcoma (UPS).

## Where to verify the two observations

| Source | Look together | Interpretation |
|---|---|---|
| [2018 full report and files](https://pmc.ncbi.nlm.nih.gov/articles/PMC5828212/) | Table 1 rows 4 and 8, Figures 2 and 4, Results for participants 6–11 | Figure 4 groups two points under extraskeletal chondrosarcoma. Only the 40.6 ng/mL point with 97 mm burden explicitly identifies myxoid disease in the table. The positive assay at 9 ng/mL belongs to a more broadly labeled case. Reclassification would require diagnostic evidence. |
| [2020 full report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7349923/) and [ZIP](https://pmc-oa-opendata.s3.amazonaws.com/PMC7349923.1/ijms-21-04483-s001.zip) | Tables 1, 3, S1 and S3 row or target for case 3, Figure S2c | ExMC is spelled out in the supplement. The planned marginal operation, grade unknown, one tumor target and five listed plasma specimens belong together. The time of the first visit and radiation relative to the blood draw are unspecified. |
| [ClinicalTrials.gov NCT02547376](https://clinicaltrials.gov/study/NCT02547376) | Eligibility, enrollment and outcome fields vs 2020 §§4.1–4.3 and Table S6 | The registry lists 77 actual participants, high-grade eligibility and 18-month outcomes. The publication analyzes 29 with variable follow-up including one grade 1 and two unknown. This registry snapshot postdates the paper. There is no basis here for treating 48 as excluded or assuming the number with EMC in the registry. |

## Corrections that change how the mixed results read

The comparisons below concern the wider sarcoma literature. They do not establish additional EMC cases. See [checks.csv](checks.csv) for source positions, alternative explanations and uncertainty. Each row is a test. Linked manifestations share an issue key where the comparison is the same.

- **Specimens became patients.** The 2020 abstract reports one of 40 **samples** on its first panel. Table 1 totals nine operative plus 31 later specimens from **nine people**. A [later review, reference 13](https://pmc.ncbi.nlm.nih.gov/articles/PMC12423128/#CR13), calls this one in 40 patients. Preserve the sample unit even while the numerator remains uncertain. Table 1 footnote a reverses the timing of two changes relative to §2.2.1, Figure 2a and Table 2. The only nonsilent circulating change in that screen is 12/2407 reads, just below the provisional greater-than-0.5% rule in §4.8. The ratios concern sequence reads within one sample. They are a third denominator.
- **Tumor detection and mutation counts diverged.** The 2018 paper reports four clear detections by its rule and one ambiguous result. Two of the four have tumor matches. Table 1 marks five positive. Figure 2 explicitly tests both choices. The [later account at reference 50](https://pmc.ncbi.nlm.nih.gov/articles/PMC7391194/#B50) describes five with cancer-related mutations. The correlation plotted in the original uses total DNA concentration. R² changes from 0.34 for four to 0.61 when the ambiguous person is included.
- **Coverage expanded in retelling.** A [review table, reference 107](https://pmc.ncbi.nlm.nih.gov/articles/PMC6968778/#R107), lists 57 genes. Supplementary Table 1 of the 2018 paper contains 57 regions across 13 gene labels. Supplementary Table 2 has 9,600 populated rows but 3,521 distinct COSM identifiers. The spreadsheet does not establish why records repeat.
- **Uncertainty was understated in a subgroup.** For the nine with any recurrence, the 2020 Figure S3b caption gives a postoperative standard error of 1.2 ng/mL. Table S1 yields 2.95. Even if all eight other readings were equal, a value of 30 with mean 9.5 forces a standard error of at least (30 − 9.5)/8, or 2.56. The comparison between group means remains nonsignificant.
- **Several analyses stand up.** Figure 1 of 2020 reproduces a mean fall of 1.32 ng/mL in 22 pairs. The mean rise at metastatic recurrence of 2.17 in eight pairs becomes 4.37 after excluding one outlier. The two-sided paired probabilities reproduce at 0.412 and 0.017. The authors describe possible contamination, which remains unverified. One cannot infer an early-warning test from that exclusion.

## Scope and verification

[Coverage](coverage.csv) maps both complete main texts, seven main figures, six main tables, both documents in the 2020 ZIP and the 2018 supplementary PDF and two spreadsheets. This is a report-level AI assessment of the public results under the [dated protocol](../../2026-12-16-emc-systematic/protocol.md). Raw reads, scan adjudication, diagnosis, unpublished time origins, individual consent and the explanation for discordant cells cannot be independently verified. The comparisons to other diseases are context. No independent human verification has occurred. No PubMed correction cross-link or Crossref update was found in the returned metadata. That search cannot exclude a correction elsewhere.

[Passages](passages.csv) maps 32 PubMed citing links across 27 records. It uses direct XML cross-references and records three unavailable links. Grouped citations and missing full texts limit completeness. These are passage checks, with no whole-paper decision for any additional report. The [source log](sources.json) gives public identifiers, URLs, hashes, failed routes and dates. Cached XML dates record retrieval rather than this reading.

Run from this directory with Python, NumPy and SciPy. The second command also needs lxml and openpyxl and a local set of downloads named by successful item keys in the log. No network access is used by the checks. Figures were inspected visually. The code compares reported and reconstructed values and checks file hashes, source tables, citation links and registry fields in the second mode.

```sh
python -B check.py
python -B check.py /path/to/raw
```

The replay uses available pairs, sample standard errors, two-sided equal-variance tests between groups unless otherwise marked, paired tests within people, ordinary one-way ANOVA and unadjusted Pearson correlations. The change calculation uses postoperative minus operative concentration. For multiple surgeries the margin comparison uses the final listed margin. Approximating controls with their mean and standard error reproduces the earlier comparison. No multiple-testing plan was identified for Figure S2. The alternative three-test adjustment is illustrative. No survival curves are supplied.

**Next step.** Seek a dated registry version and participant flow to reconcile the 29 and 77 populations. For independent human review first pair the two Figure 4 points with Table 1 and then compare the V2 specimens, thresholds and later review wording. Verify whether the broader diagnosis can ever be narrowed and which sample the original authors counted.
