---
id: DOC-EMC-GOUNDER-2012-2022
title: Can the early 56-week observation resolve the Gounder trial?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Compare the early meeting report with the article, figure labels and trial record.
scope: RO4929097 with or without vismodegib in advanced sarcoma.
audience: [maintainers, external reviewers]
---

# Can the early 56-week observation resolve the Gounder trial?

**The early report explicitly mentions prolonged stable disease. The subtype and individual link remain uncertain.** The [2012 meeting abstract](https://doi.org/10.1200/jco.2012.30.15_suppl.10004), recovered from [Crossref](https://api.crossref.org/works/10.1200/jco.2012.30.15_suppl.10004) and checked against [OpenAlex](https://openalex.org/W2403058190), describes 34 participants including seven with chondrosarcoma. It reports stable disease in “myxoid chondrosarcoma (56 wks)”. It does not specify extraskeletal disease, fusion, site, arm or how the interval was measured.

The [2022 article](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187109/) shares the first author, drug pair, initial vismodegib period and six-week scan schedule. The abstract includes participants treated without the initial period and with RO4929097 alone despite the phase Ib title. The [registry search](sources.json) for both drugs with sarcoma as a condition returned only [NCT01154452](https://clinicaltrials.gov/study/NCT01154452?tab=results). Treat the reports as likely overlapping without adding patients.

| Later observation | Check against the earlier report |
|---|---|
| Phase Ib, [Figure 5A](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/f5be1f166ecf/nihms-1813171-f0005.jpg) | One EMC label has stable **target lesions** and 51 weeks on study. The five-week difference from 56 cannot be explained simply by adding either 21 days in Methods or the two weeks in [Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/555ef811cb55/nihms-1813171-f0001.jpg). |
| Phase II, [Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/8797cb831f20/nihms-1813171-f0003.jpg) | [All 67 treatment bars](figure3.csv) include 18 weeks for EMC alone and six for EMC on the combination. No chondrosarcoma or EMC bar in either arm exceeds 30 weeks. The 56-week observation cannot be matched by printed treatment length. |
| Phase II, [Supplementary Table 1](https://ndownloader.figshare.com/files/39939546) and Figure 5C–D | One EMC per arm. The combination EMC is labeled −1% and 18 weeks on study in 5D but about +26% and six weeks of treatment in 3B. [Earlier comparison](../../2026-12-13-emc-trials/unclear/README.md). The different clocks could contribute to the duration discrepancy. There is no reliable basis to relabel either case. |

For phase II, Results names the subtypes treated at least 24 weeks and omits EMC in both arms. Figure 3 shows five monotherapy and seven combination bars labeled at least 24, compared with five and six in Results. Two combination desmoid bars read exactly 24. Rounding near the threshold could explain the extra count. No disease-wide or lung response follows from time on study, nor does stability establish benefit without pretreatment growth.

## What the original records clarify

* **Phase Ib denominator.** The registry records ten starters, one untreated and three other noncompletions. Nine treated in the article is compatible with those counts. The article's biopsy denominator of ten could reflect starters. However, the registry codes three noncompletions as adverse events, while the article describes three replacements after early progression. Aggregate counts cannot establish whether these were the same people. Table 1 also gives three liposarcomas and eight “Other” in nine people. Six would fit the printed 66.7%, but the correct counts require confirmation.
* **Treatment labels.** Figure 5B places clear cell sarcoma under the single drug and chordoma under the combination. Its caption and Results give the opposite assignments. Supplementary Table 1 places the only clear cell sarcoma in the combination group. This concerns a different diagnosis. It is a check against taking panel labels alone as definitive for EMC.

## One time point extends beyond the trial's possible history

[Figure 4B](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/090cbf7b0227/nihms-1813171-f0004.jpg) labels the horizontal axis as months since randomization. The last combination-arm censor mark lies near **209 months**, while even June 1, 2010 (first day of the registry start month) to April 30, 2022 (end of the print issue month) spans less than 143 months. The mark indicates an end of observation. It cannot support a survival claim about any particular participant.

The 0 and 200 ticks in the 1800 × 827 image are centered at x = 1080.5 and 1737.5 pixels, with the terminal mark at 1768. Shifting all three coordinates by up to four pixels in the direction that minimizes elapsed time still gives more than 206 months. The two 50% crossings read approximately 11.7 and 21.8, close to the reported 11.9 and 21.5 months. Changing the entire axis to weeks would break this agreement. A plotting or time-entry error is possible. No corrected value or effect on the analysis can be inferred.

## Decision and verification

Keep the [five trial groups](../../2026-12-13-emc-validation/README.md) unchanged. Prioritize a human comparison of the accepted manuscript with the typeset figures and a check of the underlying survival times. Data are available by request according to the paper. The most useful clarification is whether the 2012 observation was molecularly or histologically confirmed EMC and whether it corresponds to Figure 5A, with a best overall response and dated treatment and progression records.

[Plan](plan.txt) · [Queries, dates, access failures and source hashes](sources.json). The 2012 abstract and final article were checked alongside trial aliases, the publisher supplement, registry flow and citation trails. Screening included 39 PubMed citing titles for the final report and seven OpenCitations plus eight Semantic Scholar records for the abstract, with overlap. Selected follow-up texts [before](https://pmc.ncbi.nlm.nih.gov/articles/PMC6562674/) and [after](https://pmc.ncbi.nlm.nih.gov/articles/PMC10657326/) the final article lack the individual link. No linked correction surfaced in PubMed or Crossref. Direct conference and publisher pages were inaccessible. This is targeted AI review, pending human checking.

Run `python -B check.py` for arithmetic or append the cache directory to verify source hashes, study text and counts, image ticks, survival crossings and bar lengths using lxml, Pillow, NumPy and Tesseract. Bar lengths corroborate approximate durations. Row names, signs in panel 5D and interpretation of the plots require visual review.
