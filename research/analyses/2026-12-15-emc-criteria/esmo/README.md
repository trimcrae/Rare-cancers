---
id: DOC-EMC-IMMUNOSARC-EXTENT-20261215
title: How many people with EMC had metastatic disease in the original IMMUNOSARC trial?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Bound baseline spread and test a possible prior exposure in the four initial EMC cases.
scope: The phase II soft tissue group in the original study, its earlier reports and eligibility history.
audience: [external reviewers, maintainers]
---

# At least three of the four appear to have had metastases

**At least three people with EMC appear to have entered the original sunitinib plus nivolumab study with metastatic disease and remained under observation without progression for more than 11 months.** At least two appear to have done so for over 15 months. These bounds require the published tables and figure to describe the same people and the same progression assessment. We do not know whether the metastases were in the lung or which sites responded. The study had no untreated comparison.

## The limit on locally advanced cases

1. [Table 1, p. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/#T1) divides the 52 phase II participants at study entry into 48 with metastatic and four with locally advanced disease. Use baseline status, since extent at original diagnosis could have changed.
2. [Table 3, p. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/#T3) gives progression-free survival (PFS) at six months of **25%** in the locally advanced subgroup of the 49 participants assessed for efficacy. For any starting number from one to four, a standard Kaplan–Meier calculation rounded to 25% requires four starters and three events before any censoring. Even two people still under observation without progression would force the estimate to be at least 2/4. Among those followed beyond month six without progression, at most one could therefore have had locally advanced disease.
3. [Figure 3, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=6) shows four such EMC participants. All four bars go beyond 11 months and three pass 15 months even moving each end three pixels earlier. Three have arrows meaning no progression at last central assessment. At least two of those three also had metastases. The one with a star indicating a response could be in **either** baseline group.

This uses the [earlier chart reading](../../2026-12-14-emc-lung-growth/mixed/README.md) and the [earlier check of uncertainty](../../2026-12-14-emc-lung-growth/precision/README.md). The printed confidence limits remain questionable. The bound uses the point estimate only. If the [paired tumor and blood profiles](../../2026-12-14-emc-pediatric/immune/README.md) came from these same four people, at least two of the three EMC participants in each paired group had metastases. At least one with **both** paired profiles had metastases, as previously found.

## A separate clue to earlier treatment

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/#T3) gives median central PFS of **15.5 months** among participants who had previously taken an antiangiogenic drug, a treatment targeting tumor blood supply. A conventional Kaplan–Meier median is the first event time at which estimated survival falls to half or lower. Only one bar in the entire chart ends close enough to that time to round to 15.5 months, allowing three pixels of uncertainty. It is the **ninth bar from the top**, dark blue for EMC, with a response star and no censoring arrow. The next closest ends are around 14.9 and 16.3 months. The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) explicitly reports one partial response in EMC.

This suggests prior exposure for that responder **if** the printed median uses the first crossing, the same time origin and central events as the figure, and the plotted durations are accurate. The paper does not explicitly link the two. Interpolation, a table or chart error, or an analysis of different records could break the inference. Keep prior exposure conditional. No drug name, previous response or prior resistance follows. PFS is measured from enrollment and does not give the duration of the partial response.

### Could the published summaries coexist?

The [calculation](check.py) tests two partitions of the same [49 bars](bars.csv) separately. Time in months is 25 times the distance in pixels from column 36, divided by 961. After inspecting the nominal medians we moved every bar end one pixel to the right to test feasibility. This gives 5.57 months overall, rounding to 5.6, and 48% at six months. Censor at arrows. Match only the central medians and six-month percentages, rounded as printed. This exercise establishes compatibility. It does not estimate probabilities, identify exact event times or fit all reported statistics.

| Baseline split | Required subgroup medians and six-month PFS | Compatible assignments in this example |
|---|---|---|
| Locally advanced vs metastatic | 3.8 months and 25% vs 6.1 months and 50% | Among 2,268 assignments, 1,836 put all four EMC cases in the metastatic group. Each of the four could instead be the sole locally advanced EMC case in 108 assignments. |
| Prior antiangiogenic drug vs none | 15.5 months and 73% vs 4.4 months and 41% | Table 1 has 11 exposed among 52, so 8 to 11 among 49 if status is complete. Only 11 fit this particular reconstruction. Every combination of the three other EMC bars is possible alongside the starred case. |

For the exposure comparison, 27 bars end by six months including two censors. Four early events would already preclude 73% even among 11. Enumerating up to three events and both possible censors leaves 1,330 early allocations with eight exposed participants still at risk and 1,140 with seven. All have survival 8/11. No subsequent positive survival step can equal exactly half because risk sets of eight or fewer cannot cancel the factor 11. Enumerating the remaining 22 bars yields 37,194 and 18,595 compatible late allocations for eight and seven respectively. Details such as the counts can change with endpoint readings. Neither the baseline spread bound nor the unique candidate near 15.5 months depends on choosing this one-pixel shift.

## Which eligibility rules applied?

The [Spanish registration, E.3–4](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/ES) omits EMC, requires earlier anthracyclines and excludes prior antiangiogenic treatment. The [protocol history on p. 2](https://www.italiansarcomagroup.org/documenti/immunosarc2-protocollo/#page=2) records the addition of EMC and allowance of prior antiangiogenic therapy on 5 February 2018. On 21 March 2018 the anthracycline requirement was removed. The [Italian registry](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/IT) and English version 8 protocol pp. 19–21 reflect the changes. The [Italian synopsis, p. 9](https://www.italiansarcomagroup.org/documenti/immunosarc2-sinossi/#page=9) still lists antiangiogenic agents as an exclusion for Stage 1. Both documents are dated 3 July 2020. Extracted text of the full protocol matches the [CTIS copy](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download). Site-specific amendment dates are unknown.

The [2019 abstract](https://doi.org/10.1093/annonc/mdz283.002) describes pretreated patients. The [final supplement, p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf#page=9) reports 45 of 52 with previous systemic therapy and 11 of 52 with prior antiangiogenic treatment. Even excluding three participants, at least four in the efficacy population had no previous systemic line. The histories of the four EMC participants cannot be assigned from eligibility rules. Do not infer a protocol violation.

## Conference follow-up and reproduction

[Portuguese meeting coverage](https://www.mocbrasil.com/canais-moc/congressos/pub/esmo-2019-dr-rodrigo-coutinho-mariano-estudo-immunosarc) identifies an oral presentation and [English coverage](https://www.esanum.com/today/posts/sarcoma-new-data-on-ripretinib-regorafenib-sunitinib-and-nivolumab) gives the presentation number as 16690. Both repeat the interim 50% six-month PFS and 5.9-month median. Neither text resolves the Choi result by diagnosis. The [indexed abstract and review comparison](../../2026-12-15-emc-linkage/interim/README.md) therefore stands. No usable slide deck or video was recovered. Congress and Spanish group routes were incomplete, several queries returned challenges, and the Italian group's search led to the protocol. See [source receipts](sources.json) and [plan amendments](plan.txt).

Run `python -B check.py` for arithmetic and enumeration or add a source directory with files keyed by receipt for digest and source checks including the figure pixels. The second mode uses lxml, PyMuPDF and pdftotext. The star and legend were also read visually by AI. The next discriminating evidence would be an independent review of the chart and median calculation, or a published cross-tabulation linking EMC, baseline extent and prior exposure. Keep these exploratory deductions out of treatment recommendations and individual-level evidence counts.
