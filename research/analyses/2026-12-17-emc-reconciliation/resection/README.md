---
id: DOC-EMC-RECONCILIATION-RESECTION-20261217
title: What the surgery reports actually establish about survival and residual tumor
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check the original localized EMC meeting abstract and four mixed surgical series against their own results and linked reporting.
scope: Public report coverage with conditional arithmetic and selective downstream checks. Human adjudication pending.
audience: [external reviewers, maintainers]
---

# A survival estimate of 47 months cannot describe the same curve as 82% alive at ten years

We recovered the [journal's archived version of Paioli et al., abstract 10589](https://web.archive.org/web/20220322162826/https://ascopubs.org/doi/abs/10.1200/jco.2014.32.15_suppl.10589). The [2014 JCO publication](https://doi.org/10.1200/jco.2014.32.15_suppl.10589) covers 69 people operated on for localized extraskeletal myxoid chondrosarcoma (EMC). The Results paragraph directly after the number with recurrent disease contains all three values previously available here through indexing. The two archive renderings and the ordered OpenAlex reconstruction agree across all 331 whitespace-delimited tokens. These are versions of **one report**.

If five-year overall survival was 88% and ten-year survival 82%, median survival on that curve would have to fall **after ten years or remain unreached**. A finite median would exceed the quoted 47 months by more than 73 months. This conditional bound cannot identify which number or label needs correction. For example, median observation time could coexist with high survival. The range ending at 284 months exceeds the window from qualifying surgery to publication. Earlier diagnosis could explain that range in a recurrent case. Neither explanation is documented.

With all 69 entering together and standard unweighted Kaplan–Meier estimation, censoring before a death makes its proportional drop at least as large as with complete follow-up. The landmarks after rounding allow at most eight deaths through five years and twelve through ten. These bounds illustrate dependence on assumptions. They do not estimate deaths or confidence intervals.

The abstract gives 20 lung recurrences and three partial responses among 13 patients who received systemic treatment for metastatic disease. The response sites, treatment names and evaluable denominator remain unknown. Do not infer a lung response rate. The [later 67-person study](https://pubmed.ncbi.nlm.nih.gov/32572850/) could overlap. Differences in center, sex and site counts prevent direct substitution.

## What the four mixed series add

| Source and location | What checks out or needs qualification | Relevance for a reader |
|---|---|---|
| [Gingrich et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5180207/), Tables 1–3 and MRI Results | Of 76 referrals, 64 had repeat surgery. Even among 17 negative scans, six had residual tumor on pathology. The two EMC cases are pooled in Other. | Keep the imaging limitation. There is no separate EMC test performance estimate. |
| [Nishimura et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3253054/), Methods, Table 1 and Figures 1–2 | One clear EMC entry with disease at 12 months. The paper defines overall survival by death attributed to sarcoma. A subsequent analysis appears to count the other-cause death as well. | Distinguish disease-specific survival, death from any cause and recurrence. The EMC case cannot supply five years of observed survival. |
| [Chen et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11046795/), Methods, Tables 1–4 and Figure 1 | Its R1 rule covers a margin within 1 mm. This could include some clear margins. Its one EMC lies in that group without an individual result. | Tumor on ink and a narrow clearance can have different definitions. The paper cannot establish equivalent strategies. |
| [Terao et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13005408/), Cases 1–3 and Tables 1–2 | Residual EMC on pathology despite a negative hand scan, then clear surgical margins and no recurrence reported through 64 months. Every case needed more surgery. | Reusing bone and tendon still involved flap surgery. A favorable function score does not capture every complication. Irradiating the removed graft differs from giving the patient radiation therapy. |

### Could a different scan threshold explain the regression?

In Gingrich Table 2, a positive scan has reported odds ratio 10.59 for residual tumor. Table 3A uses the stated reference combining negative and equivocal reads. Its pathology-positive and pathology-negative counts are 26 and 2 for positive scans, 19 and 17 for the rest. This gives **11.63**, with a conventional 95% Wald interval of 2.40–56.47. Including equivocal scans among positives gives 8.94. Omitting them gives 23.83. All three interpretations retain the direction of association.

An exhaustive check of strictly positive integer tables up to 45 residual and 19 clear specimens yields only one fit to the printed 10.59 and limits 2.14–52.49 under ordinary unweighted single-predictor logistic regression with two-sided Wald inference. Its cells in the same order would be 24, 2, 17 and 15, totaling **58**. The six-person difference is tempting given four interval radiation and two chemotherapy recipients, but Discussion explicitly describes retaining these cases. Fragmentation fits a different total of 61 and the depth interval resists that reconstruction. **This is a model question. No patient exclusion has been demonstrated.** Seek the model denominators, estimator and missingness rule. Further questions include the 74 final margins and the residual-disease column headings above distant recurrence and survival models.

For Chen, a complementary check finds feasible unrounded log hazard ratios and standard errors simultaneously consistent with all 21 finite estimate, interval and p-value combinations in Tables 3 and 4. It uses linear inequalities for rounding bins on the log scale and for the ratio of coefficient magnitude to standard error. The earlier concern about copying local results into the distant paragraph remains. [Ahmad](https://pubmed.ncbi.nlm.nih.gov/27440063/) and [Harati](https://pubmed.ncbi.nlm.nih.gov/28739867/) compare widths among negative margins. Neither comparison addresses the safety of leaving tumor at the cut surface.

### What changed between the foot paper and later reports?

* Nishimura Figure 1 has the event-free axis despite the caption. Under common entry, ordinary right censoring and percentages rounded to a tenth of a point, nine planned cases require event risk sets of 9, 7 and 6 for 63.5% at five years. Among five unplanned cases both (5, 2) and (5, 4, 3) permit 40% and the pooled 55%. Only the latter permits the later step to 20% visible on the graph. This conditionally supports three first events in each group through year five. The program enumerates ordered event risks and possible censoring between events. Tied events telescope before censoring. Dates, event types and the identities of affected people remain unknown.
* [A later meta-analysis](https://pubmed.ncbi.nlm.nih.gov/38275885/), Table 3, repeats planned and unplanned survival of 65.6% and 60%. Its [Figure 2, Nishimura row](https://pmc-oa-opendata.s3.amazonaws.com/PMC10814439.1/cancers-16-00443-g002.jpg) instead uses 2/5 versus 3/9, giving a death risk ratio of 1.20 with limits 0.29–4.95. These counts match all deaths, including one from another cause. A crude ratio using only deaths attributed to sarcoma would be 1.80. Neither crude ratio incorporates censoring. The reviewers' conversion method and any impact on their pooled estimate remain unresolved.
* Nishimura Discussion cites [Clasby, ref 9](https://pubmed.ncbi.nlm.nih.gov/9448617/) for 21.3% treated inadequately. The source abstract assigns 21.3% to **optimal investigation**, with adequate treatment reported separately at 60%. The same paragraph's statement about recurrence after marginal excision is supported. The preceding prognosis discussion narrows [ref 16](https://pubmed.ncbi.nlm.nih.gov/15134614/) to the foot, although it compared 175 distal lower limb lesions with 2,367 at other sites. Both are secondary issues within a mixed report.
* Two further source mismatches sit in citing articles. [Ref 31 in a pulmonary nodule discussion](https://pubmed.ncbi.nlm.nih.gov/32340113/) leads to Gingrich's residual tumor study for a thin-section CT claim. [The Allignet radiotherapy passage](https://pubmed.ncbi.nlm.nih.gov/40002605/) points to Gingrich at 15 while [Allignet](https://pubmed.ncbi.nlm.nih.gov/36971503/) appears at 16. These observations concern references. They do not disprove a treatment effect or imaging claim.

## Scope and replay

[Checks](checks.csv), [coverage by report component](coverage.csv), [citation passages](passages.csv) and [receipts](sources.json) are AI readings. Human verification remains pending. Coverage refers to the published abstract and the four public full reports, including the archived author manuscript of Gingrich. Endpoint uncertainty, absent individual data and unverified external comparisons remain visible. We found no indexed correction in the five successful Crossref update searches or the four PubMed relation checks. No separate analytical supplement appeared with these versions. These checks cannot exclude unindexed material.

Europe PMC returned 13, 23, 6 and 0 citing links for Nishimura, Gingrich, Chen and Terao. We assessed passages in 18 of these 42 links with accessible XML. Others remain unverified. OpenCitations supplied further DOI leads. We checked PubMed records for selected earlier references including mixed surgical cohorts. Scope and findings in these sources require their own review. The [educational chapter](https://pubmed.ncbi.nlm.nih.gov/25993236/) still has only a citation link to Paioli after the archive search. For [Giner](https://pubmed.ncbi.nlm.nih.gov/36376703/), the publisher PDF archive search and open-location check supplied no usable new report. Keep it partial.

Shared issues remain attached to their earlier work.

* [Paioli](../../2026-12-17-emc-local/paioli/checks.csv) rows 01–13, especially paioli-os and the already suspected cohort overlap.
* [Foot](../../2026-12-16-emc-tables/foot/checks.csv) foot-events, foot-survival and earlier case and treatment discrepancies.
* [Hand](../../2026-12-16-emc-recurrence/hand/checks.csv) hand-threshold, hand-revision and hand-followup.
* [Margins](../../2026-12-16-emc-survival/subsets/checks.csv) chen24-hazard and chen24-adjustment.

Run `python -B check.py` with SciPy and lxml in this directory. Add a directory of local downloads keyed by the receipts as the first argument for hash, original abstract, article structure, selected table and link checks. Files marked inaccessible have no content to verify. Visual curve readings, endpoint interpretation and model assumptions require separate inspection.

Next, independently compare the printed survival sentence with its neighboring time origins, then verify the Gingrich regression denominator in any accessible final version. Revisit the forest plot's event construction before any quantitative synthesis.
