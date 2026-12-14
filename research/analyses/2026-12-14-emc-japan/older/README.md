---
id: DOC-EMC-OLDER-JAPAN-SUPPLEMENTS
title: Recovering EMC reports inside Japanese meeting supplements
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether old abstracts missing from an English query contain lung treatment measurements.
scope: The 29 additional Japanese CiNii records without a listed DOI, with eight primary abstracts recovered.
audience: [maintainers, external reviewers]
---

# Recovering EMC reports inside Japanese meeting supplements

**Search by journal, issue and printed page as well as by name.** Eight original meeting abstracts recovered this way describe 12 observations of extraskeletal myxoid chondrosarcoma (EMC), including local recurrences and a soft tissue metastasis. None of these eight provides a measurable lung response. A chest wall tumor can be mistaken for lung disease and two CiNii records point to a different first author from the printed page. These are selected retrieval examples. There is no independent patient count or estimate of how common the discrepancies are.

## Two first-author discrepancies

| Source | Index | Printed page and linked metadata |
|---|---|---|
| [Recurrent tumor near the chest wall](https://cir.nii.ac.jp/crid/1570854175863515904) | CiNii gives 小池洋一. | [P-630, p. 770, lower left](https://www.jstage.jst.go.jp/article/ringe1998/64/supplement/64_supplement_763/_pdf/-char/ja#page=8) gives 小島洋一. The [linked Ichushi citation](https://search.jamas.or.jp/link/ui/2004074132) agrees with print. |
| [Five cases assessed by cytology](https://cir.nii.ac.jp/crid/1573105976745512832) | CiNii's first listed creator is 小高亜紀子. 酒井えり appears later. | [Item 201, p. 199, left](https://www.jstage.jst.go.jp/article/jjscc1962/42/Supplement1/42_Supplement1_65/_pdf/-char/ja#page=135) and [Ichushi](https://search.jamas.or.jp/link/ui/2003234853) give 酒井えり first and 小高亜紀子 fifth. |

Each pair agrees on title, volume, year and page. Each CiNii entry links directly to the corresponding Ichushi ID. The five-case report also has a character difference in one other author's given name. Do not create separate reports from these differences or assume that a metadata creator order necessarily asserts authorship priority. In the five cases, four underwent wide excision and were under observation, one was untreated at reporting. No lung measurements or durations are given for these groups.

### Counting events in P-630

The authors describe operations on 6 October 1992, 22 May 1995 and 2 September 2002. The first diagnosis was benign extraskeletal chondroma. The second was chondrosarcoma invading a rib. The third was EMC with unclear surgical margins. The last mass was described as separate from the chest wall on MRI and beneath the latissimus muscle at operation. No obvious recurrence was reported as of May 2003. The intervening years use the Japanese Heisei calendar, converted by adding 1988.

The concluding sentence refers to **three recurrences** in about ten years. The dated account describes the initial removal and **two subsequent presentations** near the prior operative site. A further unreported event, an earlier history or different counting could explain this. The earlier diagnoses were not explicitly reclassified on a pathology reread. Record three operations, leave the exact recurrence count open and avoid treating the sizes of separate excised masses as growth of a single lung lesion. The nearby P-629 and P-631 concern other diseases.

## The other six primary reports

| Meeting page | Finding and endpoint limits |
|---|---|
| [1991, p. 945, item 195](https://www.jstage.jst.go.jp/article/jjscc1962/30/5/30_5_841/_pdf/-char/ja#page=105) | Lower leg mass removed in 1987 with limited detail. Local recurrence, a 1990 assessment and another operation. |
| [1992, p. 314, item 276](https://www.jstage.jst.go.jp/article/jjscc1962/31/2/31_2_151/_pdf/-char/ja#page=164) | Foot mass removed in 1982, excised again in July 1990, recurrent in March 1991 with amputation. |
| [1998, p. 204, item 230](https://www.jstage.jst.go.jp/article/jjscc1962/37/Supplement1/37_Supplement1_71/_pdf/-char/en#page=134) | Thigh EMC excised June 1997 with observation ongoing. The fatal illness in the left column is a different case, item 229. |
| [2000, p. 507, item 301](https://www.jstage.jst.go.jp/article/jjscc1962/39/Supplement2/39_Supplement2_317/_pdf/-char/ja#page=191) | Increasing gluteal mass from August 1996, evaluation June 1997 and resection after biopsy diagnosis. |
| [2004, p. 136, item 11](https://www.jstage.jst.go.jp/article/juoeh/26/1/26_123/_pdf/-char/ja#page=13) | A thigh metastasis five years after excision of an upper arm primary. Both had a TAF2N-NOR1 fusion as named in print, despite different cell appearances. |
| [2005, p. 1153, P-1-243](https://www.jstage.jst.go.jp/article/jjgs1969/38/7/38_7_1123/_pdf/-char/ja#page=31) | Omental mass with imaging and surgical measurements. No measured lung outcome. |

Only the target abstracts are included. Grouped PDFs can contain hundreds of unrelated reports. The examples have different diagnostic methods and some historical labels cannot be independently authenticated.

## Coverage and next step

The [ledger](records.csv) starts with all 29 IDs from the [earlier screen](../../2026-12-14-emc-mie/variants/README.md) absent by identifier from the English comparator and lacking a DOI in the retrieved metadata. This says nothing about a DOI for an entire issue. Grouping probable repeats for the two 1992 titles and the 1996 embolism title leaves 24 provisional groups, before checking translations, cross-index repeats or serial installments. The three patient narratives are outside the scope of primary clinical publications. A postoperative pulmonary embolism is a separate endpoint.

- The [1990 review](https://cir.nii.ac.jp/crid/1572261549267387520) was also found through the [National Diet Library](https://ndlsearch.ndl.go.jp/books/R100000136-I1572261549267387520), pointing to the same record. Do not count its 90 literature cases. For [the 1992 pair](https://search.jamas.or.jp/link/ui/1993060219), four CiNii IDs have the same author, volume and pages. The [1998 report, reference 5](https://www.jstage.jst.go.jp/article/nishiseisai1951/47/1/47_1_113/_pdf/-char/ja) supports the citation. Neither older surgical text was recovered. The 2008 cytology supplement was absent from the checked J-STAGE issue list. [A related 2009 paper](https://www.jstage.jst.go.jp/article/jjscc/48/2/48_2_75/_pdf/-char/ja) overlaps in authors and institution. No direct linkage was established.
- The remaining titles include a post-transplant presentation, two lower-extremity reports and pathology studies. Accessible catalogues do not settle their follow-up. Molecular and pathology reports with possible counterparts remain pending. The 1987 chemotherapy lead and the four-case bone-invasion abstract are handled separately. Reopen first on obtaining the 1990 review, especially its cited references, and the 1992 surgical report. No quantitative treatment evidence should be added from this subset.

[Receipts](sources.json) cover the reused CiNii records and selected searches, journal issue lists, linked citations and original texts. Retrieval on 14 December 2026 included Japanese author and disease variants. Some catalogue calls returned empty or throttled responses. Ichushi provided citation previews. Run `python check.py` for counts and dates, optionally appending `--cache DIR1 DIR2` with PyMuPDF for files named by receipt key. The eight pages were read visually by AI. Have a Japanese reader verify them before using the discrepancies in a paper.
