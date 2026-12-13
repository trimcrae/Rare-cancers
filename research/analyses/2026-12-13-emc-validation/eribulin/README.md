---
id: DOC-EMC-ERIBULIN-SURVEILLANCE
title: A reported EMC outcome in Japanese eribulin surveillance
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Link the interim figure to a subsequent supplement and distinguish observation from intervention.
scope: One Japanese prospective post-marketing cohort, registry cross-checks and selected related series.
audience: [external reviewers, maintainers]
---

# One reported EMC outcome in eribulin surveillance

**One person with extraskeletal myxoid chondrosarcoma (EMC) had stable disease as the best recorded response.** The final report gives 8.0 months to treatment failure in that one-person subgroup. It does not give eight months of confirmed stability or progression-free survival. Neither report establishes that treatment slowed the cancer.

## Two reports of one study

- [Kobayashi et al., 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6886464/), Table 2 notes b and d, Results and [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6886464.1/hyz096f01.jpg). The text uses “extra-skeletal myxochondrosarcoma” and the image spells out the EMC diagnosis. The printed SD ≥11 weeks flag measures elapsed treatment time until imaging confirmed stability. The footnote specifies longer than 11 weeks. The row shows two prior chemotherapies, a stability marker at about 13 weeks and a continuing-treatment symbol around 18 weeks. These are approximate readings from the horizontal scale.
- [Kawai et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092704/), Table 4 and [Additional file 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9092704.1/12885_2022_9527_MOESM1_ESM.docx), ninth diagnosis row. The single EMC entry records one stable case including one in the longer-stability column. All other response categories are zero. The separate chondrosarcoma and mesenchymal chondrosarcoma rows are excluded. Time to treatment failure runs from first dose to discontinuation for any cause, with censoring if alive on treatment at last follow-up. The reason for stopping is unreported. Local clinicians used RECIST 1.1 with discretionary imaging. No case-specific molecular confirmation is supplied.

Both reports identify the same registration, 256 enrollments and 102 institutions. The final article cites the interim methods. Safety and effectiveness sets fell from 255 and 253 to 254 and 252, respectively. The final study excluded a transfer duplicate. Do not count two independent EMC cases or assert proven person-level linkage. The interim imaging population of 226 and final 235 differ. Subtracting the six large non-L-type rows from the final total leaves 35 response records, exactly matching the 28 supplementary rows combined. Their time-to-failure denominators total 40.

## Why keep it separate?

[Eisai’s registry record](https://clinicaltrials.gov/study/NCT03058406) classifies HAL03T as a prospective observational cohort. Keep it outside an interventional trial count. The interim report gives enrollment from 29 February 2016 through March 2017 and a 14 November 2017 analysis cutoff. The final study window spans February 2016 through January 2019. The registry instead lists 1 March 2016 through 4 November 2018 and was first posted 20 February 2017. These are imperfectly aligned dates. The registry prioritizes adverse events, with two-year survival secondary, and has no posted results. The final paper prioritizes overall survival. Do not describe the subgroup response as a preregistered primary endpoint.

The [Japanese regulator’s product page](https://www.pmda.go.jp/PmdaSearch/iyakuDetail/GeneralList/4291420A1) links the [manufacturer’s interview form](https://www.info.pmda.go.jp/go/interview/1/170033_4291420A1022_1_008_1F.pdf), printed pages 21–22, which confirms the final study counts and cites Kawai as reference 45. The [risk management plan](https://www.pmda.go.jp/RMP/www/170033/a4741fae-ea56-4730-92d2-9b79eb1995e0/170033_4291420A1022_003RMP.pdf), pages 16–17, shows the 160-person target and completed survey. The [clinical guide](https://www.pmda.go.jp/RMP/www/170033/a4741fae-ea56-4730-92d2-9b79eb1995e0/170033_4291420A1022_02_002RMPm.pdf), page 4, marks EMC outside the compared trials. Those trials do not invalidate the broader post-marketing inclusion.

## Limits and replay

Europe PMC returned both reports for the registration. Targeted Japanese literature, citation and sponsor checks yielded no verified additional linked EMC result. A [retrospective study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7709564/) uses “myxoid chondrosarcoma” without establishing the extraskeletal subtype. Another [mixed-drug report](https://pmc.ncbi.nlm.nih.gov/articles/PMC10621442/) gives no eribulin assignment for the EMC partial response in Table II. Keep both separate. No exhaustive search or patient deduplication across independent studies is claimed.

Run `python3 check.py` for arithmetic. Add a folder with files named by [receipt key](sources.json) to check hashes, registry fields, XML and the original Word table. Figure coordinates and Japanese document interpretation require visual review.
