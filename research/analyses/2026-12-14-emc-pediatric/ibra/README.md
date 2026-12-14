---
id: DOC-EMC-IBRAHIM-SARAWAK
title: Looking for another account of the pediatric lung operation
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether a second report links the lung findings, operation and later follow-up.
scope: Indexed titles and abstracts, institutional searches and local journal archives.
audience: [external reviewers, maintainers]
---

# Is there a companion report from Malaysia?

The [2014 case report](https://doi.org/10.1177/230949901402200331) describes a small right lower lobe mass and then a right middle lobectomy **and** excision of the mass. The pathology sentence uses the plural “nodules.” A second procedure, more than one focus, or differences in wording might explain this. **The descriptions are insufficient to count lesions or assign the positive pathology to a particular lobe.** No companion account was identified in the sources below. Keep the reported lung metastasis, with the number of lesions, response before surgery and origin of the two-year interval unresolved.

## Evidence checked on 14 December 2026

- [PubMed searches and results](sources.json) yielded 45 distinct indexed records. Beginning with the 2011 presentation year, team names with broad tumor or procedure terms returned 36 and regional affiliations with chondrosarcoma, myxoid or lung surgery terms returned nine. Only the 2014 paper appeared in both. An additional myxoid chondrosarcoma search combining affiliations and author names returned this paper alone. The separate alias query including NR4A3 and NOR1 returned one unrelated record. We screened titles and available abstract text. Author initials include unrelated teams and a place name can also match a hospital elsewhere. This screen cannot exclude EMC in pooled cohorts.
- [UNIMAS research data](https://data4research.unimas.my/api/search?q=chondrosarcoma) and [university journal search](https://publisher.unimas.my/ojs/index.php/index/search/search?query=chondrosarcoma) each returned no results for chondrosarcoma. The [institutional article archive](https://ir.unimas.my/) and Malaysian repository search returned service errors. The [faculty publication page](https://www.fmhs.unimas.my/myfmhs/faculty-publication) lists bulletins and magazines. It does not provide complete coverage of author publications.
- For 2011–2016, 34 issue and supplement listings from the [Malaysian Journal of Pathology](https://www.mjpath.org.my/past-issue.php) and [Malaysian Orthopaedic Journal](https://www.morthoj.org/past-issues.php) led to ten meeting PDFs and three articles with chondrosarcoma in the PDF link text. All three describe adults. An apparent match for a right lower lobe nodule and a myxoid lesion in [poster P37, 2011](https://www.mjpath.org.my/2011.2/Annual_Meeting.pdf) concerns an adult with a heel lesion diagnosed as clear cell sarcoma. The meeting text search for chondrosarcoma, extraskeletal, NR4A3, metastasectomy and lobectomy gave no hits.

## A distinct observation for the margins review

Across 71 subsequent listing records from the two archives (2017–2026), searching the link text for “myxoid chondrosarcoma” or NR4A3 located [Tan et al., poster EC27, 2022](https://www.morthoj.org/supplements/moa-2022/Poster/Oncology/EC27.pdf). A 25-year-old man had an ankle EMC with no reported distant spread at staging. The authors describe planned marginal surgery, a focally positive margin and radiotherapy scheduled for 33 fractions. A minor wound problem occurred during treatment. Completion of all fractions is unclear. No recurrence was observed at 20 months. No fusion confirmation was identified.

This is a different case from the pediatric report. Keep the observation separate from molecularly verified cohorts until diagnostic and overlap checks are complete. It shows why a positive margin and a later recurrence need distinct fields. One short observation cannot establish an effect of radiotherapy. Check later Penang surgical series for overlap before including this case.

## Limits and replay

The searches were AI-assisted, subject to human verification and incomplete. Later issue pages were searched by link text only. Unindexed abstracts, image-only text, material under other terms and local follow-up remain open. Recheck the institutional archive when available. Run `python check.py` for the offline set checks or `python check.py DIRECTORY` with lxml, Poppler and cached responses named by [receipt key](sources.json). Archived hashes identify the versions checked. Live pages and query results can change.
