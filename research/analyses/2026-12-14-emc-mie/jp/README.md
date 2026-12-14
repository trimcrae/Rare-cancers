---
id: DOC-EMC-MIE-JAPANESE-SERIES
title: How one Japanese EMC report disappears from an English search
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test retrieval of the 2011 Mie series and check for linked lung measurements.
scope: CiNii, Chubu congresses, Mie repository and selected clinical reports.
audience: [external reviewers, maintainers]
---

# How one Japanese EMC report disappears from an English search

**Add a spelling variant and a Japanese search to future retrieval.** Neither this search nor the additional treatment reports resolved the discrepancy in the reported outcomes or supplied a lung response specific to EMC.

## A test that can be repeated

The [printed first page](https://webview.isho.jp/cover/first?img=J00764.2011288556.png) uses both spellings. The English keywords say *extraskeletal myxoid chondrosarcoma*. The English title in the footnote directly below them says *extraskeletal myxoid chondrosaroma*. The [National Diet Library](https://ndlsearch.ndl.go.jp/books/R000000004-I11125713) parallel title and the [CiNii record](https://cir.nii.ac.jp/crid/1390564238033849472) subject field use *chondrosaroma*, missing the second c. The [Japan Link Center](https://api.japanlinkcenter.org/v2/dois/10.15106/J00764.2011288556) confirms the Japanese article and pages. It does not establish who wrote the web summary.

On 14 December 2026 we used the same CiNii Research articles endpoint, unquoted q field, JSON format and page size 200. We compared one known article ID across all returned records. The spelling test was added after seeing the catalog entry. On enlarged inspection the same spelling appears in the printed footnote. The source of the indexing choice is unknown. It is exploratory.

| Query | Distinct article records | 2011 report retrieved |
|---|---:|---|
| extraskeletal myxoid chondrosarcoma | 361 across two pages | No |
| extraskeletal myxoid chondrosaroma | 3 | Yes |
| 軟骨肉腫 中村 知樹 | 1 | Yes |

This documents a missed paper in this search. It cannot measure database sensitivity, establish the indexing mechanism or assign blame. The other results served only to check for this identifier. Do not count them as screened clinical studies. A supplementary example in the retrieval paper is reasonable after independent replication.

## What additional reports can tell us

The [2011 summary](https://doi.org/10.15106/J00764.2011288556) reports three with no evidence of disease. Printed Table 1 has one. The respective totals are 13 and 11 for 11 patients. Three living patients after radiofrequency ablation (RFA) of lung metastases in the summary do not establish three clear scans. The first page credits the 114th Chubu meeting. [J-STAGE lists meetings 105–109](https://www.jstage.jst.go.jp/browse/cjaost/list/-char/ja) in its trial series. Its [notice](https://www.jstage.jst.go.jp/browse/cjaost/-char/ja/) says subsequent journal supplements begin with meeting 135. This gap limits what can be verified online.

| Source and locator | Finding and limit |
|---|---|
| [105th meeting, session 2-D-O-8](https://doi.org/10.11359/cjaost.105.0.268.0), case description | A Mie report used the shorter name 骨外性粘液軟骨肉腫 and detected EWS-CHN. It describes no local recurrence at three years after resection and postoperative drugs. No lung measurement is reported. |
| [109th meeting, p. 42](https://www.jstage.jst.go.jp/article/cjaost/109/0/109_0_42/_pdf/-char/ja/), session 1-C-1-4 | Mie lung RFA in 2004–2006 covered 10 patients and 52 sites. One chondrosarcoma lacks a subtype. The separate myxoid diagnosis is liposarcoma. Most treated masses shrank or stayed stable overall. Pleural fluid or post-treatment granulation sometimes complicated assessment. No individual response is linked to EMC. |
| [Tempaku et al. 2013](https://doi.org/10.15106/J00349.2013219801), [p. 311](https://webview.isho.jp/cover/first?img=J00349.2013219801.png), sections I–II | Of 43 treated in 2001–2010, 12 had surgery alone, 16 RFA alone, 13 both and two radiation. Six chondrosarcomas and eight other tumors are listed without further specification on this page. The summary and preview do not cross-tabulate histology and treatment. |
| [Nakamura et al. 2013](https://pubmed.ncbi.nlm.nih.gov/23771362/), abstract | In 2001–2010, 12 of 25 older and 20 of 41 younger adults received surgery and/or ablation. No EMC outcome was separated in the abstract. Full text unavailable here. |
| [Tokai Consortium 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8590959/), methods and clinicopathological characteristics | Nine hospitals contributed 92 patients in 2008–2018. Four were labeled extra-skeletal chondrosarcoma. Overall 70 had surgery alone, 13 RFA alone and nine both. No myxoid subtype or treatment allocation for those four appears in the article. |
| [Mie degree summary 7716](https://mie-u.repo.nii.ac.jp/record/7716/files/30D16414.pdf), methods and results | Complications after 1,000 lung RFA sessions in 420 patients, 283 with metastatic tumors. No separate EMC results. |

The Matsumine search also returned a [chemotherapy report on lung lesions](https://cir.nii.ac.jp/crid/1573105974173398400) explicitly labeled mesenchymal chondrosarcoma. Exclude that distinct diagnosis. Shared investigators and overlapping dates allow patient duplication. Do not pool these series or infer individual matches. The 2021 report further shows why a generic label alone cannot identify the EMC patients.

## Stop and reopen

The bounded search covered author and diagnosis variants, J-STAGE, Mie repository metadata and selected primary texts. Some requests timed out or were rate-limited. No public copy of pp. 514–516 or the matching 114th meeting report was located by these routes. Reopen with the remaining pages or matching proceedings to check final outcomes and dates. Require a published link between confirmed EMC, lung treatment and serial lung measurements before assigning growth or response. No new correction request is supported.

[Receipts](sources.json) list queries, dates, access limits, locators and SHA-256 digests. Run `python check.py` for query and arithmetic checks or `python check.py --fetch` to repeat the CiNii comparison and Tokai XML check. Live timestamps and counts can change. The two printed preview pages were read visually. This is an AI-assisted extraction pending human review.
