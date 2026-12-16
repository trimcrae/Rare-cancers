---
id: DOC-EMC-SAFETY-GEDDIS-20261216
title: A survival interval repeated beyond GeDDiS and what the trial tells us about EMC
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Compare published and registered endpoints, test the survival plot and verify exposure after histology review.
scope: Rank 211, GeDDiS, two trial registrations, the supplement and selected subsequent uses.
audience: [maintainers, external reviewers]
---

# A public alternative for the GeDDiS survival interval

**The registered result is 23.7 weeks with a 95% confidence interval of 18.1 to 28.0 weeks.** This is median progression-free survival in the entire gemcitabine and docetaxel arm of a mixed soft tissue sarcoma trial. Both the Summary and Results of [Seddon et al.](https://doi.org/10.1016/S1470-2045(17)30622-8) put the upper limit at **20.0 weeks**, below the estimated median. The same interval appears on [printed pages 1397 and 1402](https://pmc-oa-opendata.s3.amazonaws.com/PMC5622179.1/PMC5622179.1.pdf) and in [PubMed](https://pubmed.ncbi.nlm.nih.gov/28882536/). A [later article](https://doi.org/10.1186/s13569-020-00131-x) repeats it.

The [EU trial results](https://www.clinicaltrialsregister.eu/ctr-search/trial/2009-014907-29/results) give the 28.0 limit under **Secondary, Progression free survival**. The register places the combination arm first. Both medians, the other three interval limits, the 12- and 24-week rates, unadjusted and adjusted hazard ratios, and response counts match after reordering. The registry gives 7 April 2017 as analysis date, 8 May 2019 as global completion and 21 May 2020 as the first publication of results. The paper names a dataset dated 8 September 2015. Identical underlying analysis files cannot be assumed. Cite the registry explicitly. We found no journal notice confirming a correction. The difference concerns uncertainty around a secondary endpoint. The primary 24-week comparison remains unchanged.

## What happened to the patient with EMC?

[Earlier work](../../2026-12-15-emc-criteria/paired/README.md) established treatment and the change in diagnosis. These checks add an important limit on drug attribution.

* [Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5622179/), the [UK EudraCT record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2009-014907-29/GB) and [ISRCTN exclusion 7](https://www.isrctn.com/pdf/ISRCTN07742377) exclude extraskeletal myxoid chondrosarcoma. The trial enrolled on local pathology. [Appendix Tables 2 and 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC5622179.1/mmc1.pdf#page=3) show a local malignant solitary fibrous tumour reclassified centrally as EMC. The two reclassifications to ineligible types fit within 36 major changes among 244 reviewed. The subgroup analyses use baseline local diagnoses. No EMC fusion confirmation is supplied.
* [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5622179.1/gr1.jpg) and the opening Results explicitly retain both ineligible patients in the efficacy analysis and say both received treatment. The EMC patient was among the combination arm's **128 assigned and 126 treated**. Safety required at least one dose. Appendix Table 4 gives 126 gemcitabine starts and only 118 docetaxel starts in cycle one. Docetaxel was scheduled for day eight. Receipt of both drugs by this particular patient remains unknown. The case cannot be assigned to any of the 25 responses, 26 unevaluable outcomes or other individual endpoints.
* The paper and EU eligibility record allow prior imaging within six months or a clinical progression exception after consultation. ISRCTN inclusion 2 specifies evidence of progression in the previous six weeks. The age of earlier imaging and the date progression was recognised can differ. Verify protocol versions before inferring a breach. Neither entry supplies patient-specific growth or lung measurements.

## What does the survival plot support?

[Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC5622179.1/gr2.jpg) has a fall close to 28 weeks. We checked the actual vector paths on PDF page 7. The horizontal scale is 43.428 points per 24 weeks from x = 348.014. The vertical distance from 100% to zero is 128.332 points, starting at y = 136.956. Just before and after the drop, combination survival is about 0.423 and 0.408. We tested whether a standard pointwise log-log Greenwood band would cross 50% there. This comparison is conditional on the interval method.

For a Kaplan–Meier risk set of size r before d events with survival S just before the drop, the Greenwood increment d/[r(r−d)] equals the increment in 1/S multiplied by S/r. The ratio r/S starts at 128, stays constant over events and decreases by 1/S at each censoring. By 48 weeks Figure 2 shows two and four censored at successive ticks. Allow up to six by 28 weeks to cover either cumulative or interval counts. At a plateau of height s, this bounds the cumulative Greenwood sum G between (1/s−1)/128 and (1/s−1)/(128−6/s). This assumes ordinary unweighted survival with no delayed entry. The upper pointwise limit is s raised to exp(1.96√G/log(s)). The code varies each measured height by ±0.001 as a sensitivity check.

| Plateau | Approximate range for upper survival limit |
|---|---|
| Immediately before 28 weeks | 0.505 to 0.513 |
| Immediately after | 0.490 to 0.498 |

The crossover supports the registered upper time limit under this approach. It cannot recover the exact trial analysis. Both 24-week rates and the [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC5622179.1/gr3.jpg) overall survival medians reproduce from the paths. Near 50% the combination progression curve includes short irregular or overlapping segments. We did not substitute a digitised median for the consistent published and registered median.

## Other checks and later use

[The comparison table](checks.csv) separates all assigned participants from safety denominators and counts of serious events from affected people. Appendix Table 5 includes nonstarters among the discontinuations. Appendix Table 7 attributes one death in each arm jointly to treatment and disease. These qualifications matter for safety summaries.

For quality of life the paper's positive 5.1 difference becomes negative 5.1 using Table 4's combination-minus-doxorubicin convention. [Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC5622179.1/gr4.jpg) agrees with the table for global health. The EU record gives the same negative estimate and limits but labels them 95%, with 127 observations. The paper specifies 99% and a model size of 120. A simple normal approximation using half-width 9.85 yields two-sided P near 0.18 under 99% and 0.31 under 95%, compared with reported 0.17. This favours checking the registry label first. Rounded estimates, regression details and incomplete scores limit reconstruction.

* [Gennatas et al., Discussion, PDF page 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC7203838/) repeat the 18.1–20.0 interval with reference 12. Link this use to the source issue. Its arm median and hazard ratio agree.
* [Liu et al., Discussion, pages 7–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC9326030/) first reverse response percentages relative to the order of the medians, then pair the combination with 20% correctly. [Tan et al., Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13092240/) give doxorubicin percentages reproducible by adding rounded cells. Use counts first.
* [Desar et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5842271/) correctly reproduce the trial medians. An [adjusted comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC11240800/) also checks out. A [later metastatic discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6881752/) uses the correct 24-week rate with less precise timing and population language.

## Reproduction and human verification

AI assessment, 16 December 2026. See [plan](plan.txt) and [receipts](sources.json). PubMed cited-in supplied 298 records, 279 with PMC identifiers. Of 261 XML files obtained, 247 had body paragraphs or table rows mentioning GeDDiS or linking an identified reference. A proximity search for 18.1 followed by 20.0 or 28.0 found one such record, Gennatas. This targeted screen misses images, other units, indirect citations and some formatting. These are retrieval counts only. The publisher route failed, Europe PMC calls timed out and some PMC files were unavailable. PubMed links commentary. Crossref update filters returned no linked notices for the primary report or selected later uses.

Run `python -B check.py` locally. For the source checks use Python 3.11+, lxml and PyMuPDF and run `python -B check.py /path/to/raw` with the successful files named by receipt keys. This checks hashes, registry values, selected passages and vector curves, and reruns the citing-record screen. Human review should compare both printed interval occurrences against the EU result and the later paper, verify Figure 2 censor labels and interval calculation, and check whether the original protocol or a public analysis plan resolves the progression window and quality-of-life model. Retain the indirect EMC evidence and keep all mixed-trial discrepancies outside the EMC outcome count.
