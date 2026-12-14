---
id: DOC-EMC-TOHOKU-AUTHORS
title: Which volume and author searches can locate the 1987 lung report?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test the abbreviated journal title, added coauthors and possible related reports.
scope: A targeted search in Japanese and English public bibliographic sources.
audience: [external reviewers, maintainers]
---

# Which volume and author searches can locate the 1987 lung report?

**Use both titles and check volume 31 under 1987 and 1988.** The [1987 record](https://cir.nii.ac.jp/crid/1573105975743576576) starts on p. 182. It has no issue, ending page or description in the retrieved CiNii search data. Neither the number of pages nor the publication type can be inferred. The original treatment account remains unavailable.

## A problem with searching by journal

On 14 December 2026 the [catalog](https://ci.nii.ac.jp/ncid/AN00167987) identified 東北整形災害外科紀要, ISSN 0040-8751. A CiNii articles search by that ISSN and volume 31 returned zero records. The full Japanese journal name and volume returned one unrelated record. The abbreviated 東北整災紀要 and volume returned nine records, including the target. A [broader title search](https://cir.nii.ac.jp/opensearch/articles?publicationTitle=東北整災&volume=31&from=1986&until=1989&count=200&format=json) returned 11 records.

* The four marked 1987 start at pp. 88, 90, 106 and 182.
* The seven marked 1988 start at pp. 240 (twice), 262, 265, 271, 296 and 388.

These records contain several journal abbreviations and at least one likely duplicate. They do not establish the page ranges of individual issues. The 1987 date agrees with both retrospective citations. Keep 1988 as a catalog search fallback only. The university catalog links inspected yielded generic pages or access errors, and National Diet Library requests were rate-limited. These are access limits, not evidence of missing holdings.

## Could a coauthor lead to a fuller account?

[Hara, p. 402, reference 10](https://doi.org/10.11164/jjsps.28.2_398) lists 山本正洋, 佐藤光三 and 小林顕. The title has 肺転移巣 and omits the myxoid qualifier present in the [2002 reference 5, p. 282](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf#page=4). Shared author, volume, page, year and subject make a common source plausible. The original is needed to resolve the diagnostic wording.

Using these three names without intervening spaces in the CiNii creator field for 1981–1999 returned 32, 325 and 41 records respectively. [Across 384 distinct IDs](ids.csv), 382 have titles. Only two titles contain 軟骨肉腫. One is the 1987 report under Yamamoto alone, the other a [1995 mesenchymal chondrosarcoma of bone](https://doi.org/10.11477/mf.1408901685). The two untitled records have unrelated journal or book labels. A search for Yamamoto and Sato together yields eight records. A [1993 report](https://doi.org/10.11477/mf.1408901179) links those names to orthopedics at Akita Rosai Hospital and Akita University respectively. This suggests a region to investigate, without proving authorship or affiliation in 1987. A separate PubMed query by Yamamoto and the quoted English disease name returned seven records, none with a Yamamoto initial M. Name searches can conflate people and miss variant spellings or unlisted coauthors.

**A regional false lead.** Searching Akita and chondrosarcoma recovered a [1992 meeting abstract](https://www.jstage.jst.go.jp/article/jjscc1962/31/2/31_2_151/_pdf/-char/ja#page=164) explicitly describing EMC. Printed p. 314, right column, item 276 reports excisions in 1982 and July 1990, then local recurrence and ankle amputation in March 1991. The 2.0 × 1.5 cm measurement refers to a local nodule. 山本 is part of a hospital name here. Neither a lung measurement nor a chemotherapy history is reported. Keep this separate.

## Decision and checks

Do not count the variant citations as independent lung responses. No expanded primary account with treatment details or diagnostic methods was verified. The drug names remain secondary evidence. Reopen with a scanned table of contents or the actual p. 182 and any continuation. This was an exploratory metadata and title check, with selected source readings. Missing and uninspected full texts remain a limitation. Independent human review is pending.

[Source receipts](sources.json) include retrieval dates, URLs, hashes and access failures. Run `python check.py` for the saved identifier counts or `python check.py --fetch` to repeat the author, journal and PDF checks with Poppler installed. Live records can change. The ledger labels v3a, i4 and i4b, and i3 refer to Yamamoto, Sato pages 1 and 2, and Kobayashi, respectively.
