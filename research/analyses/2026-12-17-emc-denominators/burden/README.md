---
id: DOC-EMC-DENOMINATORS-BURDEN-20261217
title: Heart monitoring, lung treatment and recurrence after surgery
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check clinical and diagnostic claims against the complete reports and dated public guidance.
scope: Sixteen selected primary and secondary reports including mixed cohorts. AI review only.
audience: [external reviewers, maintainers]
---

# Heart monitoring, lung treatment and recurrence after surgery

## A specific discrepancy in how cardiac guidance was described

[Gent et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9830299/) describe four patients with symptomatic cardiac dysfunction. Discussion, reference 16, says the European Medicines Agency gives no interval for repeat scans. The [agency’s public regulatory history](https://www.ema.europa.eu/en/documents/procedural-steps-after/yondelis-epar-procedural-steps-taken-scientific-information-after-authorisation_en.pdf) records variation II/0058, pp 4–5, opinion 12 December 2019, Commission decision 24 September 2020. It specifies assessment of left ventricular ejection fraction, a measure of heart pumping function, before treatment and **every two to three months until trabectedin is discontinued**. It identifies echocardiography or a nuclear scan (MUGA). [European product information §4.4](https://www.ema.europa.eu/en/documents/product-information/yondelis-epar-product-information_en.pdf) carries that interval.

The dated decision precedes both the 2021 source year cited in the paper and publication in 2022. It addresses the possibility of a later change in guidance. The exact archived copy the authors consulted remains unavailable. The agency also says “should be discontinued” and specifies cardiac events and conditions involving the lower limit of normal and absolute decreases. The paper uses “withheld” and a different formulation. Refer to the full official text for the criteria. This comparison applies to European guidance. It cannot establish what happened in an individual clinical decision.

Case 2 had metastatic EMC, prior doxorubicin and pazopanib exposure and pre-existing ventricular impairment. Symptoms improved at follow-up while ejection fraction changed from 32% to 29%, strain worsened and NT-proBNP rose from 647 to 873 ng/L. Figure 1's shorthand could refer to cardiac function. Separate symptoms, imaging and laboratory measurements. The case establishes neither a unique drug cause nor preventability. Earlier pazopanib response lacks an organ-specific measurement.

**Transfer.** Of [five citing records](../additions/discovery.csv), [reference 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11476495/) concerns toxicity and [reference 82](https://pmc.ncbi.nlm.nih.gov/articles/PMC12813574/) concerns drug background. Neither passage repeats the missing-interval claim. Reference-list matches for [a review](https://pubmed.ncbi.nlm.nih.gov/37647693/) and [a preprint](https://doi.org/10.1101/2025.08.22.25334220) cannot establish what their authors said. Keep those passages and [the journal version](https://pubmed.ncbi.nlm.nih.gov/41735186/) open. See [version checks](../imaging/README.md). Count the regulatory interpretation once when tracing it.

## Surgery and prognosis

In the [surgical series](https://pmc.ncbi.nlm.nih.gov/articles/PMC13465277/), Tables 2 and 4 separate seven EMC cases. Five had negative margins, six received radiotherapy and two had flap reconstruction. There were two local recurrences, one regional recurrence and two distant recurrences. Five were alive and two had died of disease. The recurrence counts can overlap. The paper does not link EMC recurrences to individual margin widths or name lung involvement for those two distant events. A one-millimeter threshold and a strict greater-than-one-millimeter threshold differ.

Reconstruction of all sixteen high-risk rows gives 242 people and 27, 12 and 79 local, regional and distant events. The following checks concern that **mixed group**.

| Event | Median in months | Mean in months | Smallest ordinary mean with the given count, median and range |
|---|---:|---:|---:|
| Local | 48.6 | 23.5 | 28.48 |
| Regional | 48.2 | 18.1 | 33.49 |
| Distant | 44.0 | 20.5 | 23.58 |

Sections 3.3 and 3.8, [inputs](bounds.csv) and [calculation](check.py). In a sample of nonnegative times at least half must reach the median, so the ordinary mean must be at least half the median. All three pairs fail even allowing ±0.05 month rounding. Fixing the extremes and count strengthens the bound. Place as many observations as possible at the minimum, both middle observations at the median for an even sample, the remaining observations at the median and one at the maximum. Lowering the earlier middle observation forces the later ones up. The check uses exact fractions.

Could these instead be survival medians for the full group? Five-year local recurrence-free and distant metastasis-free survival exceed 50% (87.9% and 66.8%, Figure 4 and §3.3). Those curves cannot have reached their median at 48.6 and 44 months. Other estimators, different samples or time origins remain possible. **Seek the definitions and risk sets. No replacement times are established.**

The observed 79/242 gives 32.6% across follow-up extending beyond five years. The complement of the reported five-year distant metastasis-free survival is 33.2%. A competing-risk estimate would require a separate definition. The text's 62 disease deaths and 14 other deaths give 31.4% of 242 rather than the printed 31.0%. Table 4 already has 63 disease deaths before its parenthetical counts. The aggregate discrepancy cannot be assigned to EMC.

## Lung radiation and diagnostic boundaries

The [lung radiation study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/) includes five EMC patients within a soft tissue stratum of 51, separate from five bone chondrosarcomas. Mixed response categories total 271 for 276 irradiated nodules. Three unevaluable **patients** could account for more than three nodules. Seek the patient-to-nodule flow before using any rate. Both 102 minus 60 deaths and 22 plus 20 survivors give 42, while the text gives 40. Table 4's 20 disease-free rows give nine bone and eleven soft tissue tumors and four initially metastatic entries. Compare the prose counts of nine plus twelve and two initially metastatic. No row identifies an individual EMC outcome.

The [plasma study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7761870/) pairs an EMC label with MEAF6-PHF1 in M2. [Other literature](https://pubmed.ncbi.nlm.nih.gov/24285434/) associates that fusion with ossifying fibromyxoid tumor. Keep the original label flagged until pathology and the specimen key are available. In a [different study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11240402/) the supplementary diagnostic fields distinguish an initial EMC with insufficient material from a different tumor reassigned to EMC after molecular testing. Replay reads only relevant diagnostic fields and discloses no participant identifiers.

[Report and version ledger](versions.csv) · [Section coverage](coverage.csv) · [All 46 comparisons](checks.csv) · [Source receipts](sources.json). Run `python -B check.py` in this folder for internal tests or append the path to the external raw files for source checks including the archived regulator text, XML, PDFs and diagnostic workbook. The latter requires pdftotext and xlrd. Human verification remains pending.
