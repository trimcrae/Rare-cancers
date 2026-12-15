---
id: DOC-EMC-FOLLOWUP-20261215
title: What the chest scans show and two corrections worth checking
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check whether follow-up records add an attributable lung response or resolve missing trial results.
scope: Sunitinib studies, two Michigan trial leads and related primary reports and guidelines.
audience: [external reviewers, maintainers]
---

# What the chest scans show and two corrections worth checking

**There is more visual evidence of change in the chest during a sunitinib study of extraskeletal myxoid chondrosarcoma (EMC). We still cannot estimate how often lung metastases shrink.** In [the publisher's Figure 2](https://ars.els-cdn.com/content/image/1-s2.0-S0959804914002561-gr2_lrg.jpg), two sequences show a marked area that looks smaller on the last image. The labels reach 24 months in one sequence and six months in the other. The available image lacks the legend needed to confirm the exact sites, case assignments and treatment histories. These are selected views. There is no reliable way to measure the change from them or classify a patient's overall response.

## What changed since the last check?

| Question | Best supported finding |
|---|---|
| Did sunitinib work in the Cleveland case? | The [individual history](clocks/README.md) ends when treatment starts. The eight months before lung progression were measured from treatment of the primary tumor. The [later reports](parsai/README.md) do not identify a post-drug scan in the material we could verify. The Italian images cannot be assigned to this case. |
| Do six responses in the Italian series mean six lung responses? | No. The [longer follow-up](italy/README.md) reports six overall partial responses among eleven people, four at the starting dose and two at a higher dose. It also describes regained responses after restarting treatment. These reports overlap. The [survival plot](panels/README.md) and selected chest scans cannot establish the duration of a first uninterrupted lung response. |
| What would a negative outcome look like? | In [Cork](world/README.md), a local recurrence grew from 2.5 to approximately 4.1 cm after six months of sunitinib. Suspicious lung nodules appeared later during another treatment. Neither their growth nor their disappearance establishes a lung effect of sunitinib. |
| What about switching drugs? | [An Ohio State report](switch/README.md) documents prior sunitinib and later stable disease on pazopanib. Nineteen months was time on the latter drug. The prospective pazopanib trial excluded previous drugs of this class. No evidence identifies an optimal sequence. |
| Did either Michigan participant benefit from sirolimus and cyclophosphamide? | [Ten of 47 evaluable patients across diagnoses](ocrtrial/README.md) reached the six-month endpoint. A review lists one stable case among two chondrosarcomas. We cannot equate that pair with the two EMC participants or infer 55 months without progression in the [separate history](../2026-12-15-emc-profiling/README.md). |
| Could the Michigan nodule history be in the R1507 trial? | [The trial and a separate paper](r1507/README.md) give the same number of non-Ewing responses overall but distribute them differently across diagnoses and use different populations. No source links the history. Retain the registry's zero confirmed responses among 11 people with EMC. |

## Priorities for independent human verification

1. **Drug units.** Open [the 2012 publisher PDF](https://link.springer.com/content/pdf/10.1186/2045-3329-2-22.pdf). Compare the abstract on p. 1 and second case on p. 3. The same numeral is followed by milligrams per day and grams per day. The units differ by a factor of 1,000. This establishes a reporting inconsistency. Only the authors or underlying record could confirm what was administered. [Other discrepancies and correction checks](italy/README.md).
2. **Gene name.** Compare [the UK guideline, Table 2](https://www.nature.com/articles/s41416-024-02674-y/tables/5) with [its source, Table 2](https://scholarlypublications.universiteitleiden.nl/download/1887/3714734/1?col=81522199720002711#page=15). The guideline prints EWSR1-NR3A3. The source and [gene and trial records](parsai/README.md) support EWSR1-NR4A3. The proposed change is one character. It would help readers match the name to a pathology report. Other fusion partners occur in EMC.

These were incidental discoveries. Neither changes treatment advice. No linked correction was found in the checked records. Recheck current publisher versions before any inquiry. Keep each issue separate from the existing six-month clinical letter.

## Research decision and handoff

Keep the [fixed retrieval study](../2026-12-13-emc-validation/README.md) at five trial groups with assignable best overall response. The chest images are an example of how a figure can add useful evidence without settling an endpoint. The Michigan pairs illustrate the danger of matching subgroups by count. Use these as candidates for a **separate** validation set. They were found while following specific leads and cannot be added to the original comparison. Independent human assessment remains necessary.

**Next search.** Seek a publicly accessible copy of the 2014 Figure 2 legend and case table or a meeting presentation reproducing its exact panels with captions. Check whether A and B are explicitly called lung metastases, whether their treatment interruptions or dose changes are documented, and whether any earlier scans give pretreatment measurements. Confirm the endpoint and time unit in Figure 4 before citing the conditional reconstruction. [The 2012 and 2016 sources](italy/README.md) alone cannot do that. If unavailable, prioritize the histology and stable disease tables in the Michigan full report using the [specific unresolved pair](ocrtrial/README.md). Revisit closed publisher routes only with a new lead.

## Reproduction

Run `python -B replay.py` from this directory to check the stored data and calculations. Add the path to a cache containing each section's `raw` directory to verify source hashes and selected extractions. Receipts in each section, [PubMed record checks](pubmed.json), screening files and code document public sources, access failures, assumptions and limitations. Some receipts use snapshots from earlier runs. Source files are excluded. Python 3.12, lxml, PyMuPDF, NumPy, Pillow, OpenCV, pdftotext and Tesseract were used. Automated replays cannot validate clinical readings, image identity or unscreened reports.

The [plan](plan.txt) began on 15 December 2026 at 16:59 UTC on 115f35f8d9, following the [profiling handoff](../2026-12-15-emc-profiling/README.md). Integration included an unrelated update through 2c58a1d8f0. Seven slots covered coordination and image checks, Cleveland follow-up, Italy, other sunitinib cases, drug sequencing, the Michigan sirolimus trial and R1507. The discrepancies and follow-up calculations arose during review. Two AI readers checked the chest figure with shared context. Two independently spotted the Ohio State labeling issue. No independent human review. AI reviewers inherited model and effort. Usage unavailable. Approximately 13 minutes before checkpoint checks. This is a targeted public evidence review with incomplete full-text coverage.
