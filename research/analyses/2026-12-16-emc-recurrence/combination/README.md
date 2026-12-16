---
id: DOC-EMC-RECURRENCE-COMBINATION-20261216
title: Checking the reported outcomes in a 39-person sarcoma combination study
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test progression timing, regimen assignment and response denominators against the article and supplement.
scope: One mixed sarcoma cohort containing EMC and selected later uses.
audience: [maintainers, external reviewers]
---

# Which results can readers keep?

**The overall figure supports about half of participants remaining alive without progression at six months and a median of about seven months. The printed 48% at both three and nine months disagrees with the curve.** The study cannot establish a response rate, a specific regimen or an effect on lung metastases for extraskeletal myxoid chondrosarcoma (EMC).

[Liu et al.](https://doi.org/10.3389/fonc.2023.1124517) retrospectively studied 39 people with metastatic soft tissue sarcoma treated in three Henan hospitals from June 2019 through May 2022. The data cutoff was November 15, 2022. All received at least one cycle of an antiangiogenic drug and a PD-1 inhibitor. Scans were scheduled every two to four cycles. The report uses RECIST 1.1, a standard for classifying response across the person’s disease. The [earlier examination](../../2026-12-13-emc-trials/retrospective/README.md) identified the mixed-group counting problem and two apparent EMC bars. This targeted follow-up tests the outcome, safety and treatment claims within the paper. The [comparison table](checks.csv) groups related questions by root. They are not independent errors. Review is by AI only.

## The survival plot separates conflicting claims

Progression-free survival (PFS) runs from treatment start until progression or death. For the same cohort a Kaplan–Meier curve can only stay level or fall. Even without reading a graph, the three-month 48% cannot precede 51.3% at six months on this curve. Rounding cannot bridge that gap.

| Overall PFS | Results, efficacy paragraph | [Figure 1A](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/fonc-13-1124517-g001.jpg), conservative reading |
|---|---|---|
| Three months | 48% | 61–68% |
| Six months | 51.3% | 50–52% |
| Nine months | 48% | 35–39% |
| Median | 7.0 months | Crosses 50% around month seven |

These are ranges for reading the ink, not confidence intervals. At three and nine months a small horizontal shift crosses a step. Keep the direction of each discrepancy and leave exact percentages open. The six-month subgroup percentages in Table 2 are also consistent with crude counts of 4, 5, 2, 1 and 8 in the five groups, summing to 20/39. That arithmetic does not recover censoring. No individual EMC event times or risk sets are given. In a different subgroup, the same five undifferentiated pleomorphic sarcomas have median PFS of two months in Table 2 and three in prose, with the same interval.

## Response counts constrain the repair

The whole-cohort counts give eight responses (20.5%) and 30 people with disease control including stable disease (76.9%). The sole complete response and all seven partial responses are described by histology. None is labeled EMC there. Of 23 participants with lung metastases, no named EMC lung response can be recovered. Histology is reported without case-linked fusion confirmation. The [earlier plot check](../../2026-12-13-emc-trials/retrospective/measurements.json) was replayed against the identical PDF. The two bars matching the EMC swatch indicate roughly 18% growth in measured diameters. That cannot distinguish stable disease from progression by another criterion. Figure 3 uses a different key and has no reliable EMC linkage.

Table 2 puts EMC in a group of 15 with two partial responses, eleven stable and three progressing. The discrepancy of one is also visible when summing stable cases across all non-ASPS columns, 21 versus 20. Treat blank counts as zero where the totals require it.

- Holding fixed the non-ASPS totals and the three separately named non-ASPS subgroups leaves two partial, **ten** stable and three progressing. This gives 12/15 controlled (80%), below the printed 86.7%.
- A different reconciliation leaves eleven stable and two progressing there, giving 13/15 controlled (86.7%). Changing the leiomyosarcoma column from four stable and one progressing to three stable and two progressing would balance both margins. Its original control figure is already inconsistent with its own counts, five of six versus 80%. This alternative illustrates uncertainty and would change that percentage too.
- The prose describes seven synovial cases in a subgroup analysis versus eight in Tables 1–2. A later size-reduction sentence uses 21 stable cases versus 22 earlier. Different analysis subsets are possible. Neither difference identifies which participant or cell to change.

## Treatment and safety

Table 1 assigns four people to anlotinib plus camrelizumab. Results repeats apatinib plus camrelizumab for both ten and four people. Initial doses provide another check. The two anlotinib groups total 18 + 6 = 24, matching 20 with sintilimab plus four with camrelizumab. The two apatinib groups total 10 + 5 = 15. **The table is better supported**, assuming the first three regimen labels and the same starting population. Its ten-person entry uses the undefined abbreviation Car, apparently Cam given the Methods and prose. No individual dispensing record confirms these assignments.

The Discussion uses eight as the denominator for both a camrelizumab safety comparison and an apatinib plus camrelizumab comparison. The regimen data suggest 14 with either partner and ten with apatinib. An unexplained subset could account for this. Withhold the subgroup risks. The severe event counts overall agree. A patient might experience the same event at different grades, so summing grade categories could overcount.

## What the supplement changes

[Figure S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/Image_1.jpeg) and [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/Table_1.docx) concern prognostic factors. Neither resolves the patient mapping. The Results describe excluding three participants, leaving 36. Bars in B through E appear to add to 39, while A and F through H give 36. Different analysis groups could explain some of the apparent statistical conflicts.

- For the lymphocyte-to-monocyte ratio, Results describes a response association at p = .036 and later denies one. Panel A shows response with p = .103, reproducible by a two-sided Fisher test. Panel E prints .036 against six-month progression status. Its displayed counts yield about .343 by Fisher and .264 by uncorrected Pearson. Leave the association unresolved.
- For alveolar soft part sarcoma (ASPS), panel C visually supports three responders among five. Using the displayed counts gives Fisher p ≈ .049. Removing three nonresponders outside ASPS gives p ≈ .061, as printed. Likewise, removing three from the last bar in B reproduces .041. These are sensitivity examples. The excluded cases are unknown. No biomarker inference is warranted.

## What later papers repeated

ASPS is a separate disease. The ASPS counts in Table 2 and Results give one complete response, two partial and two stable. This supports **60% overall response and 100% disease control**. The narrative gives 80% response and the table 80% control. The table separately gives 80% response at six months, difficult to reconcile with only three ever responding if definitions and denominators match. Six-month PFS is also 80%, a different endpoint.

[Li et al.](https://doi.org/10.1186/s12885-024-12810-9), Discussion reference 11, repeat 80% as ASPS response alongside 19.3 months median PFS. They preserve the approximate whole-cohort response and median PFS. Their own patients came from Zhejiang, January 2014 to October 2022. Repeating Liu's estimate is not a replication. [Kokkali et al.](https://doi.org/10.2340/1651-226X.2025.43135), reference 24, preserve the seven-month median. [Bao et al.](https://doi.org/10.3389/fimmu.2024.1372279), reference 18, discuss activity generally. [Sun et al.](https://doi.org/10.1186/s13018-025-06344-4) include the source within references 34–36 on prognostic markers. No EMC outcome was established through these citations. Patient overlap across studies remains unknown.

## Verification and limits

[Sources](sources.json) include matching PMC and publisher PDFs, version 1 XML, both supplements, index checks and four selected citing full texts. Crossref updates returned zero and no corrective notice was identified in the inspected versions. This is a bounded check. Europe PMC and OpenAlex returned eight and ten citation records respectively, with overlap. The four accessible reports carried forward from the December 13 review were checked for usage, not a census of citations. No publication action or author confirmation is implied.

Run `python -B check.py` for the stored checks or `python -B check.py ../raw` with files downloaded by source key, Pillow and Poppler pdfimages for archive verification. On [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/PMC9992731.1.pdf) page 5 the embedded image is 1709 by 599. Major ticks give x = 135 to 711.5 for 0–30 months and y = 475.5 to 68.5 for 0–100%. [Trace bounds](curve.csv) take all dark pixels within two columns each side, with three intensity thresholds and a further one-pixel vertical margin. Rounded ranges extend outward. [Supplement measurements](s1.csv) use bar centers from left to right, nearest whole counts, Fisher probability ordering and Pearson without continuity correction. Manual calibration and source interpretation need independent human verification.

Next, check an independent reading of the plotted step boundaries, Table 2 margins and Supplement C. A public corrected key or patient-level table with linked regimen, histology, best response, six-month status and censoring is needed before changing EMC outcome estimates.
