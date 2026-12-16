---
id: DOC-EMC-XIE-LANDMARK
title: What the apatinib counts can tell us at three and six months
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check response categories, follow-up and pooled survival against the archived appendix.
scope: Xie 2020, all 33 cases including the three labelled extraskeletal myxoid chondrosarcoma.
audience: [maintainers, external reviewers]
---

# Does the three-month count need correcting?

**Withhold a numerical correction.** The 26 patients reported to have disease control at three months exceed the 24 suggested by adding response categories. There are several ways to get 26 under different rules. A clearer conflict concerns survival without progression at six months. The same [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/) gives two percentages for all 33 patients and its graph raises a third question. **None is a rate specific to EMC.**

## The categories and the clock

On pp. 3515–16, six partial responses plus 18 stable cases lasting at least three months give 24. Five shorter stable cases and four progressive cases complete the 33. Even 24 assumes all responders still qualified at three months. The authors define disease control by absence of recorded progression and generally scanned every two months. A patient progressing on the first reassessment after the landmark might have progressive disease as best response but no earlier record of progression. Similarly, a short documented stable interval may precede a later progression scan. Figure 2 reports 26 at risk at month three. Membership in a risk set need not imply a qualifying scan.

All 40 treated were identified retrospectively. Seven lost to follow-up are outside the 33. Table 1 shows 28 stopped treatment. Their reported reasons agree at aggregate level with 17 progression or new-lesion codes and 11 deterioration codes in Appendix Table 1. Five more rows have code 0 and no date of progression. Death, stopping treatment, deterioration and a progression scan are different events. Individual last contacts and death dates are missing.

We calculated [intervals](intervals.csv) from treatment start to the appendix date field, substituting the 2 February 2020 cutoff only for blanks. This is a timing test, not endpoint reconstruction. Columns retain published row and subtype (0 conventional, 1 mesenchymal, 2 dedifferentiated, 3 clear cell, 4 myxoid), best label and pattern (0 no progression, 1 musculoskeletal, 2 pulmonary, 3 both, 4 deterioration, 6 new lesion). Calendar columns are days to the respective anniversaries.

| Illustrative criterion | Three months | Six months |
|---|---:|---:|
| Reported disease control then clinical benefit | 26 | 18 |
| Reached calendar anniversary | 23 | 18 |
| Reached 90 or 180 days | 24 | 18 |
| Exceeded 90 or 180 days | 23 | 18 |
| Reached 12 or 24 weeks | 26 | 19 |
| Reached 90 or 180 days, also credit all undated code 0 | 26 | 21 |
| Also credit deterioration without recorded progression | 28 | 24 |
| Reached 90 or 180 days, exclude appendix best progression | 21 | 18 |

Rows 19 and 30 have only 61 and 73 possible days to cutoff. Row 18 has 153. Absence of progression by cutoff cannot establish later control. Row 26 sits exactly at 90 days. The integer inclusive thresholds giving 26 and 18 are respectively 79–88 and 172–188 days. Thus even an arbitrary 29-day month can fit both. No evidence establishes that convention. The six-month calendar match combines 15 stable and three partial labels, including records with deterioration or assumed dates. The [registration](https://clinicaltrials.gov/study/NCT04260113) describes complete or partial response or stable disease at six months. First posted 7 February 2020 after cutoff, it has no posted results to adjudicate these rows.

## A separate six-month survival conflict

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/#T0002) gives **72.90%** progression-free survival. [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/#T0003), present study, gives **76.40%** for the same 33. The text agrees with Table 2. The simple 18/33 clinical benefit fraction need not equal either survival estimate because Kaplan–Meier accounts for censored follow-up.

- [Figure 2 on p. 3517](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf#page=5) lists 33 at baseline, 19 still at risk and seven cumulative events at six months. With ordinary unweighted Kaplan–Meier, no delayed entry and no event at the boundary (the step is flat there), the other seven departures are censors. Even putting all seven censors first gives 19/26 or **73.08%**. Putting all events first gives 26/33. The 3,432 possible orders using these six-month totals cannot produce 72.90%. Different landmark conventions or inconsistent risk and event rows would require clarification.
- Appendix rows 3, 4, 5, 9, 22, 26, 28, 31 and 32 carry progression or new-lesion codes within 161 days. Taking all nine dates as progression-free survival events gives at most 24/33 or **72.73%**, even without prior censoring. Neither counting further deaths nor changing between a 24-week and six-calendar-month boundary removes these nine. The figure reports only seven. Check the dates, event coding and data versions before using any of them as event times.
- The plotted line center is about **75.9%**. In the embedded 4499 × 3771 image, ticks for 100% and 0% are at vertical pixels 209.5 and 3092. The six-month step near horizontal pixel 1006 occupies vertical pixels 897–910, approximately 75.7–76.2%. Nearby columns and three blue-channel contrasts gave similar centers. At 12 and 24 months the centers agree with the table to within line thickness. These readings are approximate checks, never a replacement estimate.

## Keep the three EMC cases visible

Treatment Activity reports one partial response and two stable cases. Appendix rows **6 and 14** carry partial response and **33** stable. The [target-lesion checks](../../2026-12-13-emc-validation/letters/README.md) support only one myxoid bar reaching 30% shrinkage. Figure 1 gives no row key or confirmation histories. Lung involvement in all three does not identify which lesions changed. No individual molecular confirmation was recovered. Six confirmed responses overall versus eight best partial responses could involve confirmation, but simply moving two into stable disease leaves 24 stable and three progressive, disagreeing with 23 and four. Check conventional responses too, three in text versus four in Table 2.

The 327, 636 and assumed 843 days reproduce the reported myxoid range and median using 30-day months. These are intervals from treatment start, while response duration begins at first documented objective response. See the [timing analysis](../../2026-12-13-emc-trials/apatinib/README.md) for the dates and potential earlier cohort overlap. No single EMC response estimate or duration is selected.

## Verification and decision

**Shelve a standalone paper on these counts.** Retain the [individual checks](checks.csv) for the wider review. Obtain the analysis-specific scan dates, status at each landmark, confirmation rules, last contact, death and censor flags before revising estimates. An updated public event table or clarification of differing analysis versions would reopen adjudication.

Run `python -B check.py` here. Add `../raw` in scratch for hash, Word, registry, XML and PDF checks with PyMuPDF, Pillow and NumPy. [Sources](sources.json) identify exact cache keys, retrieval dates and hashes. The [2020](https://web.archive.org/web/20200627202040id_/https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) and [2022](https://web.archive.org/web/20220616050509id_/https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) copies match each other and all 442 transcription cells after whitespace removal. Both describe one table. Archive bytes are cache-only. Public metadata may change. To check figure labels independently, extract page 5 with `pdfimages -f 5 -l 5 -j xiepdf pr` and read `pr-001.jpg` using Tesseract page segmentation modes 6 and 11. Replayed the earlier appendix and Figure 1 checks. Current Crossref and Europe PMC responses matched the [previous correction search](../../2026-12-13-emc-clinical-search/appendix/README.md) with no linked resolution. The possible conference overlap remains unresolved. These scope-limited checks are AI-assisted and require independent human verification.
