---
id: DOC-EMC-SURVIVAL-POSTHOC-20261216
title: Who was still being followed at six months in the Italian trabectedin study?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile the response and follow-up populations in the TrObs subgroup and parent study.
scope: Three author-labeled EMC cases, mixed-population survival analyses and selected linked reporting.
audience: [external reviewers, maintainers]
---

# Which patients do the six-month figures describe?

**Two of the three bars labeled EMC extend beyond six months.** The lower panel of [Palmerini et al., Figure 1, PDF p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9780071.1/PMC9780071.1.pdf#page=6) shows progression-free observation times of approximately 1.8, 6.4 and 8.5 months. The bars lack individual event and censor labels. Table 2 independently reports two stable cases and one progression. The paper does not link these categories to the three durations or to lung lesions. We cannot measure benefit or make a population estimate from these observations.

## A heading changes the denominator

The [published article](https://doi.org/10.3389/fonc.2022.1042479), abstract, Results and Table 3, describes six-month progression-free survival (PFS) by histology **among objective responders**. Table 2 has only one responder per listed diagnosis. Single-person Kaplan–Meier curves cannot give the two interior probabilities. Figure 1 marks the three responses with stars, all on bars extending beyond 14 months. The pooled response row in Table 3 gives 100% at six months.

| Diagnosis | Response table | PFS bars | Published six-month estimate | Reconstruction using all plotted patients in that diagnosis |
|---|---:|---:|---:|---|
| Alveolar soft part sarcoma | 1 response in 2 | 2 | 100% | Both observed beyond six months |
| Solitary fibrous tumor | 1 in 11 | 10 | 45.7% | Two failures, one censor, three more failures. (8/10) × (4/7) = 45.7% |
| Desmoplastic small round cell tumor | 1 in 3 | 3 | 33.3% | Two failures, one still followed |

**Proposed wording.** Among the three histologies in which at least one objective response occurred, six-month PFS estimates for the evaluable histology groups were 100%, 45.7% and 33.3%, respectively. This comparison does not include EMC. The heading conflict is direct. The repair is conditional, strongly supported by reproducing all three estimates and the three-group log-rank p-value of 0.9358.

**Who is missing?** Tables 1–2 list 36 patients and 35 response assessments. The missing histology is dermatofibrosarcoma protuberans, also missing an assessment in [parent Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7958606.1/cancers-13-01053-s001.pdf). That patient appears in the 34 PFS bars. One solitary fibrous tumor and one malignant peripheral nerve sheath tumor fall away instead. With stable labels, 33 patients appear in both sets. Three responses, 12 stable and 20 progressing reproduce all 35 assessments. The two published binomial intervals match logit Wald limits. PFS comparisons defined by best response group patients using information observed during follow-up, leaving selection and timing biases.

## How the reconstruction was challenged

The [parent Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958606/) start time at first trabectedin, counting progression or death, whichever occurs first. Living patients lost without progression are censored at last visit. Assessments were local, first after two cycles. Assume the same rule here. [Bar coordinates](bars.csv) are frame-specific measurements from the original PDF. In the 2,572-pixel image the 33 ticks are spaced approximately 59.09 pixels per month. Subtract 658.5 pixels from each right edge before dividing. A three-pixel shift in either direction preserves both EMC bars above six months. All nine printed risk counts agree at three-month intervals from zero to 24 months, although the observation nearest 24 months is sensitive to rounding.

The top panel reports 29 events and five censors. The code tests possible censor positions in order, grouping coincident times at their plotted resolution. It requires agreement with 18 interior samples on the 1,101-pixel survival image within 2.5 vertical pixels. It uses the ordinary unweighted product limit, with no delayed entry. Six patterns pass before the last three observations. One also reproduces the reported three-group log-rank test using whole histologies. This last constraint selects on the printed statistic. It supports a feasible interpretation, and cannot independently validate the original data. Censoring is allowed at any two of the final three endpoints to meet the overall count.

Under that fit the three earlier censorings involve the third and eighth solitary fibrous tumor bars and the longest EMC bar. This makes a claim of progression at exactly 8.5 months particularly unsafe. Small timing shifts, different censor rules, ties or errors in the published graph may change that assignment. The pooled median of 3.3 months and six-month probability of 36.9% reproduce. The ASPS median of 11.2 months fits a midpoint convention at exactly 50%.

With Greenwood variance and complementary log-log limits the solitary fibrous tumor interval matches 14.3–73%. Using the same method gives **0.9–77.4%** for desmoplastic small round cell tumor, printed as 9.0–77.4%. The full group gives **21.0–52.9%**, printed as 21–51.9%. Neither correction is established without knowing the interval method.

## Identity, parent evidence and scope

The [prior overlap analysis](../../2026-12-13-emc-audit/overlap/README.md) remains applicable. Parent Table S1 explicitly names only one EMC. A myxoid chondrosarcoma and a separate extraskeletal mesenchymal chondrosarcoma complete the arithmetic, but their identity cannot be inferred. Central pathology review covered 188 of 512 in the parent, without individual EMC mapping. The post hoc report supplies no individual fusion results. Retain one family, leave overlap with the other Italian series at zero to three and avoid pooling. No EMC-specific adverse events, prior lines or lung measurements can be inferred.

[Registry NCT02793050](https://clinicaltrials.gov/study/NCT02793050) reports 510 actual participants and a primary outcome of treatment lines after trabectedin. Both papers describe 512 and a primary clinical description. The 2016 registry study start is compatible with retrospective collection of 2010–2015 treatments. Registry eligibility does not require a specific prior drug. The [parent abstract](https://doi.org/10.3390/cancers13051053) implies prior anthracycline for all. Section 3.1 gives 59.4%, identical to the fraction with one prior line. Preserve the discrepancy until a drug-specific breakdown is available.

The parent compares 16.6% versus 9.0% response in L-sarcoma versus other diagnoses, giving p below 0.0001. Given 348 versus 164 enrolled, 70 responses and 20 unknown outcomes, only **56/337 versus 14/155** rounds to the two percentages when excluding all unknowns. No split works with all 512. Fisher's two-sided test gives 0.0263 for the assessed binary split. All feasible intermediate exclusions also give p above 0.01 by Fisher and Pearson tests. The difference retains nominal significance in the assessed split. A different table or analysis could yield another test. This result cannot quantify an EMC effect.

## Linked use and verification

The [source receipts](sources.json) include the publisher, PubMed, registry, PMC archive, parent supplement and Crossref checks. No standalone subgroup supplement was identified in the PMC listing. No linked repair was identified for these issues. PubMed Citedin, Europe PMC and Semantic Scholar returned five, seven and seven records respectively, eight distinct in union. OpenAlex listed nine but result retrieval was rate limited. No negative inference follows from missing passages.

* [Clear cell case](https://pmc.ncbi.nlm.nih.gov/articles/PMC10699832/), refs 10–13, invokes activity in other histologies. Its separate refs 36–37 mix a 13% reduction from the [interim randomized trial](https://pubmed.ncbi.nlm.nih.gov/26371143/) with the [final hazard ratio](https://pmc.ncbi.nlm.nih.gov/articles/PMC6771856/) of 0.93. Neither comparison established a survival advantage. A preliminary check confused identically numbered references in two articles. Rechecking the original XML withdrew the proposed attribution of this comparison to TrObs.
* [NUT sarcoma report](https://pmc.ncbi.nlm.nih.gov/articles/PMC11896019/), refs 36–38, and [radiological series](https://pmc.ncbi.nlm.nih.gov/articles/PMC11368780/), B15, cite broad activity. The [DSRCT review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13255668/) ref 155 correctly gives one complete response in three but calls the retrospective series a clinical trial. The [epithelioid review](https://doi.org/10.5603/njo.a2023.0021) puts ref 65 in a case-report discussion. No repeat of the responder-only PFS figures was established in those passages. A book reference lacked an assessable passage and two DOI routes were blocked.
* Discussion refs 27–28 require caution. [Ref 28](https://pubmed.ncbi.nlm.nih.gov/11872347/) describes 14% at six months with active agents. Its abstract proposes a different second-line benchmark at three months. Verify the full text before calling 14% a decision threshold.

Run `python -B check.py` with NumPy and SciPy, optionally adding the receipt directory with Pillow and Poppler installed. The second mode verifies hashes, key text, graph dimensions, original pixel positions and plotted risk support. [Claim ledger](checks.csv) and [plan](plan.txt) are AI work requiring independent human review. Next obtain the histology recoding, original analysis denominators, censor counts by subtype, interval methods and the exact parent comparison table from public versions if available.
