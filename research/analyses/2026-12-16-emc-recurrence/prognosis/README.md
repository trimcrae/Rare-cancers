---
id: DOC-EMC-PROGNOSIS-INTERVALS-20261216
title: How much uncertainty surrounds two EMC survival estimates?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test two published survival intervals against the analysis described by the investigators.
scope: Conditional reanalysis of Table S1 and the survival figures for a 12-person EMC cohort.
audience: [maintainers, external reviewers]
---

# How much uncertainty surrounds two EMC survival estimates?

**Both confidence intervals in the two special survival models may have been converted to the same scale twice.** A single extra calculation recreates all four printed limits in [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s001.docx). The estimated hazard ratios and p-values themselves are reproducible. For spread at diagnosis, the distinction matters because the printed limits appear to rule out equal hazards. The reconstruction allows equal hazards, consistent with the paper's own description of an inconclusive result.

| Predictor of death | Reported hazard ratio and p-value | Printed 95% limits | Conditional reconstruction |
|---|---|---|---|
| Metastasis at diagnosis | 5.28, p = 0.179 | 1.71 to infinity | 0.536 to 709.84 |
| Positive surgical margins (R1 or R2 versus R0) | 14.13, p = 0.021 | 4.06 to infinity | 1.402 to 1,913.69 |

**How to cite the results.** The small sample gave very imprecise estimates. The positive-margin association remains in the same direction and its reconstructed interval still excludes 1. Withhold both printed intervals pending verification. These reconstructions are conditional estimates, unsuitable as official replacements or as guidance about surgery. The study does not establish the benefit of changing an operation.

## What the records establish

[Chaiboonchoe et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/) (PeerJ 2026, DOI 10.7717/peerj.21497, [PubMed](https://pubmed.ncbi.nlm.nih.gov/42465974/)) collected tumor specimens from 21 April 2008 to 19 June 2018 at Siriraj Hospital in Bangkok and Columbia University in New York. These are specimen dates. The survival clock starts at diagnosis and runs to last follow-up, with five recorded deaths. No case-level operation, progression or treatment dates are available here to assess the interval between diagnosis and margin assessment. Treating surgical margins as known at diagnosis may use information obtained later.

* Histological review preceded analysis. Eight of 12 showed EWSR1 rearrangement. The break-apart assay alone cannot name the fusion partner. Of 22 identified people, seven were removed for sample quality, one as an outlier, one for unrelated death and one for missing prognostic data. This limits generalization of overall survival.
* Table 1 describes six poor-prognosis cases as deaths after spread. The last status rows give five deaths from disease and seven people alive. Methods use death within eight years of diagnosis, while Results permit progression or death. [Figure S3C](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s005.png) shows three early deaths and three censored observations in the poor group, with two later deaths in the good group. Censoring leaves future survival unknown. The broader rule could fit if progression were documented.
* These issues were already identified in the [systematic biomarker audit](../../2026-12-16-emc-systematic/biomarkers/README.md). This [targeted extension](plan.txt) reuses that cohort and figure extraction. It links the interval findings to the prior metastasis concern and retains the earlier margin significance check. Do not count another study or two separate processing errors. Prior flags were known. The new transformation hypothesis emerged while testing the models.

## How the test works

[Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-g003.jpg) and S3C report different group labels as documented previously. No risk label is needed here. The successive numbers still under observation just before the five deaths are 12, 11, 10, 5 and 4. Four censorings fall between the third and fourth deaths, three after the last. Distinct event times, complete data, common starting rules and no delayed entry are assumed.

Methods describe two separate Firth Cox regressions with zero deaths in each reference group. For each binary comparison, therefore, the reference group can include any nonempty subset of the seven censored observations. The 127 assignments reduce to 19 distinct risk patterns. With four R0 margins, only four patterns apply. Exactly one pattern per comparison reproduces the published hazard ratio and p-value to printed precision.

| Matching pattern only | At death 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Reference for spread at diagnosis | 2 | 2 | 2 | 2 | 2 |
| R0 | 4 | 4 | 4 | 3 | 3 |

These are model inputs consistent with the summary statistics. They cannot establish how many patients actually presented with metastases, their identities, which organs were involved or when spread occurred.

For total at risk n, reference count r and log hazard ratio b, let D = r + (n − r) exp(b) and q = (n − r) exp(b) / D at each event. With all five deaths outside the reference group, maximize 5b − Σ log(D) + 0.5 log[Σ q(1 − q)]. Use a one-degree-of-freedom likelihood ratio test against b = 0. Both 95% bounds are where twice the log likelihood drop is 3.84146. Exponentiate each b bound once to express it as a hazard ratio.

The [CRAN coxphf 1.13.4 source](https://cran.r-project.org/src/contrib/coxphf_1.13.4.tar.gz), R/coxphf.R lines 125–134 and 228–248, defaults to this profile method and already exponentiates both limits returned in ci.lower and ci.upper. See src/coxphf.f90 lines 554–567 for the penalty. Applying exp again to the unrounded lower limits gives 1.70909 and 4.06207. Both upper limits exceed 709.7827, the approximate natural log of the largest finite double. Applying exp again overflows in ordinary double precision. The smaller upper limit, 709.83987, lies very close to that boundary. Fit precision could affect overflow.

**Checks against alternative explanations.** Ordinary Cox estimates using [Figure 1D](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-g001.jpg) FISH counts reproduce HR 0.84, Wald interval 0.14 to 5.19 and p = 0.85. For ethnicity, cellularity, location and block age, each published set of statistics is possible under some binary coding. This leaves the actual coding open. The extra conversion explains both special-model rows, including the otherwise puzzling mismatch for metastasis. Other confidence procedures, different analysis sets, ties hidden by the figure, coding choices or convergence problems could affect the result. We cannot establish which code the authors ran.

## Verification and next decision

Run `python -B check.py` for the offline enumeration and `python -B check.py ../raw` with Pillow and the hashed [public files](sources.json) for the source checks. [verify.R](verify.R) provides a package comparison with synthetic event ranks. Both Python and two runs of the [original package](verified.txt) reproduced these values. The [second AI implementation](crosscheck.py) also searched all 4,094 nonconstant binary assignments without imposing a zero-death reference group. Across 542 distinct patterns, each point estimate and p-value selected one pattern. Three possible assignments for metastasis and four for margins remain. This does not identify individual status or recover author code. [Checks](checks.csv) distinguish the direct death-count conflict from the conditional interval findings. AI work awaits independent human review.

The same-day Crossref updates query, PubMed record and Europe PMC search yielded no linked correction. Europe PMC reported no citing records. These routes can miss notices and downstream citations. Direct publisher HTML and PDF retrieval had returned 403 in the earlier check. The PMC version and supplements were available. Next compare against the original model summaries, exact binary coding, event dates, package version, convergence warnings and table-generation steps if made public. Confirm the interval scale before proposing corrected values.
