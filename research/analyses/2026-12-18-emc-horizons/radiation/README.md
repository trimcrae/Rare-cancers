---
id: DOC-EMC-RT29-20261218
title: Which way did local recurrence-free survival move at ESTRO?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Compare the conclusion with the curves and test response and survival statistics.
scope: Tier 1 AI review of one proceedings abstract and two unresolved meeting reports. Human verification pending.
audience: [external reviewers, maintainers]
---

# Which way did local recurrence-free survival move at ESTRO?

**Five-year local recurrence-free survival was higher in the radiotherapy group.** Stelmes reports 86% after perioperative radiation plus surgery and 68% after surgery alone. The [2022 ESTRO abstract](https://user-swndwmf.cld.bz/ESTRO-2022-Abstract-Book/135/) ends by saying “lower recurrence free survival” on [S122](https://user-swndwmf.cld.bz/ESTRO-2022-Abstract-Book/136/). The [original figure panels](https://pages.cld.bz/data/byiiPZ/common/page-html5-substrates/page0136_5.jpg) help distinguish two possible readings.

- Figure 1a, the stated primary endpoint, agrees with the percentages. Lower *hazard of recurrence or death* would fit the adjusted result. A death counts even without local recurrence.
- Figure 1b shows lower observed disease-free survival with radiation at five years. The curves later cross. The unadjusted comparison has P = .76 and the adjusted hazard ratio is below one. This alternate reading needs a different endpoint and a stated horizon.

The conflict concerns the primary endpoint as printed. The intended wording is unknown. Treatment selection and incomplete adjustment details preclude a causal interpretation. The abstract describes 78 patients, only 71 classified as localized, and permits relapsed presentations.

**Keep two further questions open.** Eighteen extensive pathological responses yield 54.5% only with 33 assessed. The 45 recipients could include postoperative patients outside that assessment. The authors do not supply the subset size. For adjusted disease-free survival, HR 0.37 and 95% CI 0.15–0.93 imply approximately .033 under a common log-Wald calculation. Ordinary rounding cannot produce P below .01 under that assumption. A different test could. The overall model test cannot resolve this.

## Two meeting reports still need original text

[Hartvigson, E752](https://doi.org/10.1016/j.ijrobp.2017.06.2411) appears in [reference 6 of the midfoot report](https://api.crossref.org/works/10.2106/jbjs.cc.18.00458). That reference verifies the citation only. The passage and both reports’ patient linkage remain open.

[Bishop, E803](https://doi.org/10.1016/j.ijrobp.2019.06.2498) shares all twelve surnames in order with the [October 2019 paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/), which adds Patel. Treat as a possible study family. Only the paper establishes 41 localized cases at MD Anderson in 1990–2016. Its Figure 2 gives combined therapy versus surgery local control of **100% versus 75% at five years** and **100% versus 63% at ten years**. The combined relapse at month 143 falls after both horizons. The distant failure model compares local relapse status. Its HR 3.9 does not establish that radiation prevented metastasis. Do not transfer any of these estimates to E803. The ESTRO dates overlap but seven sites are unnamed and its composite endpoint differs. Do not add cohorts.

## Evidence boundaries

[Coverage](coverage.csv) and [checks](checks.csv) refer to the complete MO-0147 abstract in the meeting book, including both panels. No supplement is cited there. Crossref matches author, pages and title. Separate journal versions could not be verified. Reopen for variant text, supplements, patient or model detail, or corrections.

The [retrieval log](sources.json) records URLs, dates, status and hashes. Journal abstract, full text and PDF routes returned 403. ASTRO archive routes and MD Anderson repository candidates failed. OpenAlex and Semantic Scholar supplied no abstract for these DOIs. Europe PMC author queries returned 503. OpenAlex author and disease searches identified [a review](https://doi.org/10.1080/14737140.2024.2384584) for follow-up, with no verified citing passage. No Crossref correction relation surfaced. Run `python check.py` offline or supply the response directory as an argument. Plot readings are approximate and checked against manually recorded coordinates.
