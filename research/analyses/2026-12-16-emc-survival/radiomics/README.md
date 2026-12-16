---
id: DOC-EMC-SURVIVAL-RADIOMICS-20261216
title: What can a three-millimeter MRI model tell us about progression in EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile the patient groups, test-set comparisons and endpoints in an imaging study that included three EMC cases.
scope: Zhang et al. 2026, the public supplement, selected source claims, possible study-family links and linked-notice checks.
audience: [external reviewers, maintainers]
---

# Which progression events belong to people with EMC?

**Three people with extraskeletal myxoid chondrosarcoma (EMC) appear in Table 1. Two were classified as having progression.** The definition combines local recurrence and distant spread. The number with lung events could be anywhere from zero to two. Published summaries cannot identify which of these patients entered the validation set, how long each was followed, or how accurately MRI predicted their outcomes. The 3 mm refers to the width of an imaging region around a tumor. It provides no surgical clearance recommendation.

[Zhang et al.](https://doi.org/10.1186/s40644-026-01123-8) studied untreated adult patients with limb or trunk soft tissue sarcomas at Liaoning Cancer Hospital from January 2017 to June 2024. Surgical specimens confirmed sarcoma. Individual molecular verification is unavailable. [Supplementary Methods S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13798919.1/40644_2026_1123_MOESM1_ESM.docx) excludes incomplete clinical data, poor scans and resections without negative microscopic margins. The number screened before exclusions is absent. Figure 1 depicts an analysis workflow. The clock starts at surgery and ends with progression confirmed by pathology or imaging. Follow-up ran through 30 June 2025 and ranged from 2 to 102 months. Death without progression, competing events and individual censoring dates are unspecified.

## What changes on recounting?

Use [PDF page 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC13798919.1/PMC13798919.1.pdf#page=5), the phenotype definitions on pages 2–3, the subgroup paragraph on page 4 and Table S3 in the supplement. The publisher PDF and PMC PDF are byte-identical.

| Population | Reported people and progressions | Addition of Table 1 cells |
|---|---:|---:|
| Entire cohort | 305 and 149 | 305 and 154 |
| Cellular | 221 and 125 | 220 and 130 |
| Non-cellular, including EMC | 81 and 23 | 82 and 21 |
| Three cases left out of the phenotype analysis | Three people, one event implied by 149 minus 148 | Three people and three events |

The EMC row itself adds up. It sits within a larger inconsistency. The 19 diagnosis rows sum to 152 free of progression and 154 with progression. The rhabdomyosarcoma row splits 10 into six and five. A single extra classification cannot explain both column differences. Site totals reverse exactly. The size row has 134 large tumors among people with progression alone against 109 in the whole cohort. The rule for tumors exactly 5 cm also differs. Age, necrosis, tumor margin, surrounding high signal, lesion count and postoperative treatment pass the stated arithmetic checks.

**An alternative grouping only partly helps.** The non-cellular diagnoses of dermatofibrosarcoma protuberans, myxoid liposarcoma and EMC total 39 people and 15 events, exactly matching the Discussion's myxoid group. The remaining named subtype, well-differentiated liposarcoma, has 43 people and six events against the Discussion's 42 and eight for the lipomatous group. The subgroup counts agree between prose and supplement, which may reproduce the same upstream summary. The actual phenotype assignments remain open.

## Did the models use the same validation patients?

The 3 mm models have the largest reported validation concordance in both MRI sequences for each of the two phenotypes and the full cohort among 3, 5 and 10 mm. The combined model's 0.888 (95% interval 0.857–0.921) is also the largest in Table 2. These are internal results across diagnoses. The authors acknowledge small samples and the need for external validation. Two checks make the exact comparisons important to verify.

1. **Test-set size and possible scores.** Concordance measures how often patients' predicted risks rank in the right order. For one fixed test set with an ordinary unweighted pair count, all models share the number of comparable pairs. Crediting tied predictions by half permits scores in steps of one divided by twice that number. The non-cellular group in Supplement Table S3 has 81 people and a planned 20% holdout. Even rounding up to 17 gives only 136 distinct pairs before censoring. To round simultaneously to 0.885, 0.865, 0.822, 0.846, 0.833 and 0.795 needs at least **312** comparable pairs with half credit or **557** with whole credit only. Even 25 patients would give just 300. A second AI calculation independently reproduced both minima. The cellular values pass this feasibility test.
2. **Event times across predictions.** [Figure 4, right panels, PDF p. 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC13798919.1/PMC13798919.1.pdf#page=8) shows a step down near time 59 in A (high risk) and C (low risk). Neither curve steps down there in B or D. In B the higher-risk curve already reached zero. In D both curves are flat. The axis says time without units. If the same patients, observations and endpoint were used, regrouping by predicted risk alone should preserve a step somewhere at each event time. Different splits, missing predictions or figure preparation could explain this. These panels describe the whole validation cohort. They do not establish which calculation produced the subgroup values.

**Challenge to the first result.** Only a denominator of 78 accommodates five of six at once within the pair bound. In order, 69, 67.5, an unresolved third value, 66, 65 and 62 points would work. The nearest third numerator of 64 gives 0.821 after rounding. A change that small would preserve the ranking. No such correction is established. Different denominators can fit all six exactly at printed precision, for example 52, 52, 45, 78, 78 and 78. Weighting for censoring or averaging across fits could also remove the constraint. The report names the software but omits the estimator, validation membership, treatment of ties and interval procedure. A paired comparison requires those details. No individual predictions are recoverable from these bounds.

## Further checks before relying on a risk estimate

- In Table 3, page 10, **multiple lesions** has 0.128 in the hazard ratio column and 0.743 (0.507–1.089) under the p-value heading. The interval's geometric center and the usual Wald test support an estimate of **0.743** and p of **0.128**. After exchanging the entries all nine rows admit rounded Wald summaries. The script checks for feasible values inside each rounding range. It does not recover the study's original fitted models.
- The Figure 5A nomogram assigns different relative contributions from Table 3. Under a linear Cox scale, its two ten-unit score axes span 478 and 755 pixels, and the enhancement axis spans 116. The 100-point ruler spans 755 pixels. The 180 total points and 13 linear predictor units span 755 and 673 pixels respectively. Allowing four pixels in either direction on each width gives implied per-unit hazard ratios of 1.65–1.69, 2.21–2.29 and 3.26–3.70. These differ from 1.484, 2.516 and 2.944. A separately fitted three-variable model is plausible. Obtain its coefficients and baseline survival before attempting implementation.
- The claim of perfect calibration conflicts with the visible curves. At a predicted 0.50 in Figure 5B the dark blue line is above 0.60. Figure 3A also has visible departures. Its decision panels are B and D. The calibration horizon and clinical utility at a given threshold need clarification. No clinical utility claim is derived from the image. Table S2 preserves the six correlations. S1a and S1b list 27 and 31 distinct features as stated. The [comparison ledger](checks.csv) separates feature labels from the underlying families.
- The paper's Data availability statement says no datasets were generated or analysed. Its own Methods describe analysis of patient records and scans. The retrieved supplement supplies no model code, patient-level outcomes, split list or reproducible coefficients. The dates of normalization, feature selection and model choice relative to the split cannot be established. No leakage is inferred.

## Related reports, citations and limits

The regional search found [Hu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11376009/), 122 patients from July 2017 to March 2021 with approval at the same hospital, and an [earlier lung prediction study](https://pubmed.ncbi.nlm.nih.gov/36433749/) reporting 122 primary and 32 external patients. The studies may overlap. Site, era and similar numbers cannot identify shared patients. Hu's mixed lung counts cannot resolve the two EMC outcomes. The [nearby public correction](https://doi.org/10.1007/s11307-022-01761-x) addresses equal contribution in a separate diagnostic report.

The [2026 article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13798919/) calls reference 11 a clear cell example. [Li et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10792153/) report CT prognosis in chondrosarcoma generally. No clear cell-specific estimate was located. Reference 11 supports 3 mm and [reference 14](https://doi.org/10.1186/s40644-023-00622-2) supports 10 mm. The page 7 discussion cites [reference 28](https://doi.org/10.3390/diagnostics14192220) and [reference 29](https://doi.org/10.3389/fnhum.2025.1592543) for worse local recurrence, metastasis and survival with enhancement in soft tissue sarcoma. The first investigates grade and the second brain invasion in meningiomas and metastases. These comparisons do not resolve the underlying clinical association.

As of 16 December 2026 PubMed, the Crossref updates query and the PMC object listing identified no linked repair for Zhang. PubMed Citedin provided no citing entry and Europe PMC and OpenAlex showed zero citations. The separate forward searches timed out or were rate limited. Reference review was targeted and full texts for references 4 and 12 remain open. Further priority is a public split list or supplementary code to reconcile the predictors and groups. Keep the two EMC progression entries as reported with explicit uncertainty. Independent human review is pending.

**Reproduction.** See the [dated plan](plan.txt) and [retrieval log](sources.json). Run `python -B check.py` for the arithmetic and integer search. Pass the directory of originals named by receipt keys as an argument for hashes, text, supplement and plot tests with Pillow, NumPy and Poppler. The image checks read original pixel arrays. In Figure 4 each horizontal scale uses its own 20 and 60 ticks. The search spans 57–61. A count of at least 12 pixels of one curve color in a vertical column marks the large steps at issue. A flat curve or an absent line cannot reconstruct a risk table. These checks are AI-assisted.
