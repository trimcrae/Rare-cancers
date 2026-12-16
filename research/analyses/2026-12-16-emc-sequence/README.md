---
id: DOC-EMC-SEQUENCE-20261216
title: A first-line treatment table and the limits of treatment sequencing evidence in EMC
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check clinical claims against their sources and distinguish a known treatment history from an inferred one.
scope: Two sunitinib plus nivolumab cohorts, their citing literature, cabozantinib and relevant comparisons.
audience: [external reviewers, maintainers]
---

# Which treatment claims hold up in the original reports?

**A 2026 treatment table appears to combine two different cancers.** It lists Ewing sarcoma-type chemotherapy as the first-line standard for extraskeletal myxoid chondrosarcoma (EMC). The guideline it cites makes that statement about mesenchymal chondrosarcoma in the setting of surgery. This is the highest priority for independent human review from this search.

## The two pages to compare

Open [Szkandera, p. 213, right column and Table 1](https://link.springer.com/content/pdf/10.1007/s12254-026-01116-0.pdf) and [reference 28, guideline Table 2, p. iv89](https://ddd.uab.cat/pub/artpub/2018/286851/286851.pdf#page=11). The [publisher's online table](https://link.springer.com/article/10.1007/s12254-026-01116-0/tables/1) also lists an emerging treatment backed by an actual EMC trial in that same row. A simple row rename would risk assigning the trial to the wrong diagnosis.

**Recommended action if confirmed.** Ask the journal to distinguish the diagnoses and treatment settings or supply a source specific to EMC for the first-line designation. [The evidence check](guidance/README.md) includes the updated European and UK guidelines and two reports of similar chemotherapy actually being used in EMC. Those cases cannot establish a standard. Nothing here determines an individual's treatment.

## What we learned about patients with previous treatment

| Evidence | What can be said |
|---|---|
| [Cabozantinib, original report](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) and [Supplementary Figure S1B](https://ndownloader.figshare.com/files/39935460) | The participant with a confirmed partial response and improvement on chest scans is marked **no prior VEGF-targeting therapy**. The color meaning changes between panels. [All 54 paired rows](switches/README.md) reconcile with the reported totals and two prior-treatment examples. A separate history of an unnamed kinase inhibitor cannot be assigned to this responder. |
| [Initial IMMUNOSARC study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) | The [prior clue](../2026-12-15-emc-criteria/median/README.md) about previous antiangiogenic treatment in the EMC responder remains conditional. [All 11 previously exposed participants](prior/README.md) appear to have entered the efficacy analysis under standard survival assumptions. [Five to seven of 49](firstprior/README.md) appear to have received no previous systemic therapy. These counts are across diagnoses. They do not identify the responder's earlier drug or line of treatment. |
| [Separate 24-person EMC study](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) | The comparison was by prior exposure to drugs that target blood supply. Of the 17 without that exposure, at least four had other prior treatments. [Two synthetic examples](recheck/README.md) keep the published comparison and key survival summaries yet reverse the apparent first-line advantage. They illustrate missing information. They are not patient data and do not reproduce every reported uncertainty interval. |
| [Earlier pazopanib study](pazosequence/README.md) | At least 17 of 23 plotted participants were still being followed without progression at ten months. Consequently any 22 of those 23 would have cleared the later combination study's final count threshold of 15 at six months. This guarantee disappears if drawn from all 26 starters. Enrollment and eligibility differed. No added effect or comparative ranking can be estimated this way. |

No new paired lung measurements or pretreatment growth rate could be assigned. The chest images do not supply a lung-specific response rate. The prior-treatment labels in the two trials describe different drugs and study populations.

## Why the later reports matter

[Dey et al., p. 8](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/114539/91845#page=8) repeat 77% alongside 16 of 23 at six months and the suggestion of upfront use. The [two newly located reviews](poster/README.md) provide no new patient breakdown. One also reports 91% clinical benefit, consistent with two partial responses plus 18 stable results among 22 classified patients. That calculation requires no minimum duration of stability. Keep these descriptions distinct from the 77% estimate and the count of 16. A separate conference-news account describes a treatment schedule that conflicts with the protocol.

In the earlier mixed trial, [reconstructing PFS by diagnosis](markers/README.md) shows how much the results depend on which cancers are grouped together. The Methods list gives about 60% versus 26% progression-free at six months after excluding alveolar soft part sarcoma. Changing the classification of angiosarcoma changes the statistical interpretation. The later biomarker analysis omitted histology. This motivates a sensitivity analysis by subtype, not a claim that the biomarker fails or that the original statistical analysis was wrong.

## Decisions and next step

- **Clinical corrections.** Verify the treatment table independently first and check for publisher updates. Keep this separate from the six-month letter. The later repetition of the unexplained figures demonstrates why clarification matters. It cannot settle the original estimand. Keep the existing letter unchanged.
- **Retrieval study.** Retain five trial groups with an assignable best response. Cabozantinib was already included. Add a check for prior treatment, a common row identifier and the correct legend for each panel when designing an independent validation set. The original retrieval study still needs fresh records and human review.
- **Next public source.** Seek the full material for [2021 abstract 1536P](https://doi.org/10.1016/j.annonc.2021.08.866) identified in the [biomarker search](markers/README.md). Check the actual analysis population, histologies included, treatment history and earlier scan data before linking this to the original 49. For the later trial, seek the rapid oral presentation from [ASCO 2025](poster/README.md), specifically a first-line versus later-line table. Avoid repeating blocked searches absent a new route. No sequencing or efficacy paper is ready.

## Verification

Run `python -B replay.py` in this directory to check all eight sections. Add a cache root containing one `<section>/raw` folder per analysis for the recorded source and extraction checks. Raw material is excluded. Linked sections include search cutoffs, reused evidence, source URLs and hashes, failed routes, assumptions and limitations. Environment included Python 3.12, NumPy, SciPy, PyMuPDF, Pillow, lxml and pdftotext. Some evidence came from figures and indexed abstracts. Coverage is incomplete.

The [plan](plan.txt) followed the [previous handoff](../2026-12-15-emc-criteria/README.md) on 16 December at 01:59 UTC from 7d26593f57. Seven slots covered coordination and prior exposure, prior lines, translational studies, the expansion presentation, statistical challenge, pazopanib and other treatment sequences. The review table surfaced during citation tracing. A separate AI challenge identified real uses of similar regimens in EMC. Inherited model and effort, shared context, usage unavailable. About 16 minutes before repository checks. AI checks do not substitute for clinical or statistical human review.
