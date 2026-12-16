---
id: DOC-EMC-COMBINATION-20261216
title: Checking EMC survival, treatment and lung outcomes against the original reports
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish reportable corrections from unresolved claims and preserve accurate results.
scope: Seventh systematic checkpoint, linked clinical, secondary, pathology and research evidence.
audience: [external reviewers, maintainers]
---

# Checking EMC survival, treatment and lung outcomes against the original reports

**A widely repeated survival estimate deserves another look.** [Drilon and colleagues](https://pubmed.ncbi.nlm.nih.gov/18951519/) report 58% overall survival at 15 years. Their [archived Figure 2D](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/d9a30dd2a67e/nihms139129f2.jpg) appears closer to 52%. Two AI readings and a pixel check agree that the discrepancy survives a wider reading window. It remains unknown which estimate is correct. Avoid using either as a personal prognosis.

[Live review tracker](../../emc-review-progress/README.md) · [Claim comparisons](evidence.csv) · [Reports](reports.csv) · [Human verification questions](priorities.csv) · [Handoff](handoff.txt)

## What can a reader safely carry forward?

| Report or stream | Claim and test | Best-supported interpretation | What still matters |
|---|---|---|---|
| [Survival and recurrence](courses/README.md) | Published survival 82%, 65% and 58% at five, ten and fifteen years. A later report gives local and distant recurrence of 63% and 13%. | Retain the survival figures as **reported in text** with a warning at 15 years. The ten-year reading is sensitive to a nearby drop. Table 2 gives local recurrence in 27 of 73 and distant recurrence in 19 of 73 after curative-intent treatment. | Check the final artwork and survival output. Site of spread and disease at presentation answer different questions. |
| [Chemotherapy units](courses/README.md) | The abstract and two later articles say 25% of patients had prolonged stable disease. | **8 of 32 evaluable courses** in 21 people lasted at least six months with stable disease. Repeated courses can belong to one person. | The patient fraction is unknown. This differs from estimated six-month progression-free survival of 40%. |
| [GEIS trial](screen/README.md) | The abstract reports 22% activity. A full-text search recovered one enrolled EMC case. | That person was excluded from all analyses. The result was eight responses in 36 other participants. | The individual's exposure and reason for exclusion are unknown. |
| [Trabectedin and docetaxel](doublet/README.md) | The 15-month EMC observation survives the new table checks. Drug concentration denominators vary by parameter. | One prolonged period of stability was reported. | No lung-specific measurements, reliable subtype rate or drug attribution. Verify blood-count units in the final version. |
| [Massive lung involvement](masslung/README.md) | The two reported size reductions are 32.2% and 19.9% along the larger dimension. | The irradiated masses were in the pelvis and groin. No paired lung measurements are given. The cited cancer-specific survival comparison gives P = 0.01 where the case report prints a negative value. | Do not attribute local changes to systemic control of lung disease. |
| [Radiation](localrt/README.md) and [regression](regress/README.md) | Four radiation courses treated eight sites. A different case describes more than five years after surgery. | Seven irradiated targets have dated follow-up. Scans also showed new disease. Time from surgery can exceed five years without five documented years of clear scans. | Verify the eighth site and date of clearance separately. No causal benefit follows from either sequence. |
| [Surgery](periart/README.md) | Two EMC cases have clear margins. A later review uses 33/95 in a different trial row. | Lung events cannot be assigned to these two individuals. Replacing the other trial row by 31/88 changes the mixed pooled estimate only from 18.40% to 18.42%. | Check outcome definitions and duplicated study material. The mixed rate cannot estimate EMC-specific risk. |
| [Blood testing](twoblood/README.md) | A later review describes 40 patients. A separate metastatic case has no detected tumor DNA despite progression. | The first denominator was 40 serial samples from nine people with mixed tumors. One negative test coexisted with progressive EMC in the other study. | Neither establishes the ability of a blood test to rule out progression in EMC. |
| [Pathology and reconstruction](maxgraft/README.md) | The hip report assigns confirmation to biopsy in its abstract. The case narrative describes a provisional lung diagnosis. | The narrative supports confirmation after wedge resection. Check the chromosome label against the figure. In another study a reconstruction discrepancy concerns a different diagnosis. | The linked public notice addresses declarations. It supplies no clinical correction. |

## Progress against the previous checkpoint

This run follows the [dated protocol and amendments](../2026-12-16-emc-systematic/protocol.md) and the [plan](plan.txt). The original search closes on 15 December 2026. Keep later evidence in a separate stratum. The [paired screen](screen/decisions.csv) added 120 original candidates and 30 previously discovered records. Paired original coverage rose from 2,121 to **2,241 of 2,930**. Another [78 records](additions/README.md) entered the queue, bringing tracking from 3,036 to **3,114** including contextual reports. Searches and eligibility remain open.

The 307 new checks span 35 report keys, including eight checked previously. Across seven packets 263 records have at least one of 1,786 checks. The [report decisions](../../emc-review-progress/audits.csv) support **seven full AI audits**, six reports and one linked notice, plus 256 partial and 2,851 pending. No independent human verification has been logged. Full refers to coverage of the public report. Unresolved source claims, unpublished data and unavailable citing texts remain open independently. A record can be fully covered even when its conclusions remain in doubt.

The new [evidence table](evidence.csv) includes 113 compatible, 100 conditional, 44 unresolved and 50 conflicting rows as printed. Rows can concern one root problem, one study, the same patient or a non-EMC comparator. They cannot estimate error prevalence. The Drilon treatment rows share the earlier root. The survival plot and its reproductions have a separate root. Check only explicit uses when tracing transmission. An accurate quotation of a disputed value remains an accurate quotation.

**Decision.** Keep building the systematic correction paper. The discrepancies span clinical prognosis, treatment, reporting, pathology and specimen counts. No basis yet for synthesis or submission. Prioritize the [independent checks](priorities.csv), especially the original survival estimates. This is public evidence reviewed with AI. No private correspondence informs these decisions. No treatment recommendation follows.

## Reproduce

Use Python 3.11 or later, NumPy and SciPy. Source replay additionally uses lxml, Pillow, openpyxl, PyMuPDF and OpenCV as described by the sections. Run from this directory within the repository or extracted archive.

```sh
python -B replay.py
python -B replay.py /path/to/external-archive
python -B workbook.py /path/to/EMC-combination.xlsx
python -B ../../emc-review-progress/track.py
python -B ../../emc-review-progress/verify.py
```

Only the second command needs original external files under each section name followed by /raw/ and its receipt key. The section logs include links, checksums and failed routes. Some inputs are shared between sections. The original papers are not redistributed. The optional reader workbook has separate tabs for independent questions, selected findings, cumulative evidence, the current paired screen, coverage and Drilon citations. The tracker requires XlsxWriter 3.2.9 and openpyxl for validation. The [catalogue](catalogue.py) reconciles stable records, screen selection and unique claim IDs against earlier ledgers. Replays test recorded data, selected original passages and calculations. They cannot establish biological truth or provide independent human review.
