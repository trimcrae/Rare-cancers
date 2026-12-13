---
id: DOC-EMC-TRIAL-VALIDATION
title: How many EMC trial outcomes can a reader verify?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Correct the previous trial count and test whether fuller reading supports a useful clinical research note.
scope: Fixed 659-paper frame, supplementary files, selected related literature and five clinical clarification topics.
audience: [external reviewers, maintainers]
---

# How many EMC trial outcomes can a reader verify?

**In the same 659 papers, the title and abstract gave a clear result for one trial group. Checking the full reports brought the total to five.** Each group had at least one person with extraskeletal myxoid chondrosarcoma (EMC) whose best overall scan response could be identified. This updates the [first analysis](../2026-12-13-emc-trials/README.md), which counted a stable measurement of selected tumors as a stable result for the person. Other tumors can grow or new ones can appear.

[Updated evidence index](outcomes.csv) · [Paired decisions](reread/assessments.csv) · [Earlier search plan](../2026-12-13-emc-trials/survey/plan.md) · [Reproduction](replay.py)

## What the five results say

| Treatment and source | Observation | Why it qualifies |
| --- | --- | --- |
| [Trabectedin, Japanese study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) | Two stable cases | The abstract attributes the only partial response to another diagnosis and reports all others stable. Table 2 confirms both. |
| [Cabozantinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) | One confirmed partial response | The abstract mentions activity. The Results give a category. Figure 2C shows chest scans in a person with lung disease. |
| [Nivolumab and sunitinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) | One partial response | Central review in the phase II results names the diagnosis. |
| [Sorafenib](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/) | One stable case | Appendix A3 lists selected patients without progression for at least six months. It cannot give the probability of that outcome. |
| [First-line anlotinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443219/) | One stable case | Table 1 identifies one EMC participant. Figure 3 labels the response stable. The 40 labels reproduce the totals in Table 3. |

Stable disease can include modest growth or shrinkage. A response category is different from a length of time, and neither alone measures whether the medicine helped. Nothing here establishes that lung disease predicts sensitivity to a particular drug.

## How the count changes

- **Four from explicit writing alone.** With no deductions or graph reading, there are zero from titles and abstracts and four after prose and tables. The Japanese abstract needs a deduction, and anlotinib needs a graph.
- **Five with a named diagnosis and a secure category.** Both electronic rereads found the same five groups. [Gounder Figure 5A](reread/README.md) labels target lesions stable and reports 51 weeks on study. It does not give the overall category. The original six therefore overstated what could be assigned.
- **A different sixth group is plausible.** In the [Pollack supplement](adjudication/README.md), five plotted lines for chondrosarcoma appear stable. The table lists five such participants including one with EMC. This would support stability if every person appears once in that panel. No subtype key verifies that assumption. Keep it out of the main count.

## How we checked

The [fixed PubMed search](../2026-12-13-emc-trials/survey/README.md) required a PubMed Central link. We started with titles and abstracts, then added full articles, tables, figures, supplementary files and registry checks. We counted each trial group once. A group needed a treated EMC participant with a specific best overall response. Enrollment alone, a different diagnosis and the absence of an objective response were insufficient. We kept disputed results separate.

Search terms flagged 44 papers. Two AI readers checked them. One [knew the previous findings](reread/README.md), and the other [started without those findings](adjudication/README.md). They agreed on 44 of 44 title and abstract decisions and 41 of 44 fuller readings before reconciliation. This is an internal consistency check. Both used the same candidate list. Neither provides independent human verification or tests whether all eligible reports were found. The initial study followed earlier known leads and lacked external registration.

Thirty of the 659 papers overlapped the earlier 59-paper search. These 30 covered all five interventional groups. The 629 additional papers contributed a different kind of evidence. We found [one prospective observational eribulin study](eribulin/README.md) in Japan. Neither report was in the original 44. A supplementary table and the spelling “myxochondrosarcoma” exposed the missed observation. The interim paper reports stable disease at an assessment about 13 weeks after treatment began. A later supplement gives 8.0 months to treatment failure. This interval ends at discontinuation for any reason or is censored. It cannot be interpreted as eight months of stability. Both reports describe the same cohort.

The [attachment search](attachments/README.md) found 722 file links. We could search text in 410 files from 193 papers. The remaining files, unexamined images and papers without usable links leave room for additional cases. New primary evidence [resolves several missing appendices](supplements/README.md) and [excludes EMC from the 50 analyzed ALTER-S007 cases](updates/README.md). The ineligible 51st person's diagnosis remains unknown.

## What to do with the clinical discrepancies

First clarify [38 and 41 months in the Japanese registry](../2026-12-13-emc-trials/japan/README.md). Both five-year disease-specific survival estimates exceed half. Neither number can be the conventional median for its curve. Also clarify [surgical margins](../2026-12-13-emc-trials/margins/README.md) and the [lung and second-line groups](../2026-12-13-emc-trials/italy/README.md). Different definitions could explain some of the discrepancies.

A [second check within the apatinib paper](letters/README.md) supports the main text’s count of tumor shrinkage. Six of 33 bars reach the shrinkage threshold, including one of three EMC bars. The text gives one EMC response and an archived appendix transcription gives two. A graph cannot establish which responses were confirmed. The [15-month observation with trabectedin and docetaxel](../2026-12-13-emc-trials/mixed/README.md) remains explicit despite unresolved aggregate counts.

## Decision

**Keep this as a research report pending independent review.** A comparison of [earlier methods](novelty/README.md) supports a narrow contribution. The useful result is an auditable account of which EMC outcomes can be attributed, how a reader can find them and how much depends on inference. The original authors reported the observations. These data cannot estimate treatment effectiveness, the frequency of publication errors or the sensitivity of a search engine.

Before submission, obtain an independent human read of the pivotal assignments, especially the two disputed figure interpretations. Revisit the original Kelly and hyperthermia supplements and the unpublished or inaccessible NRG efficacy detail if released. Resolve new discrepancies against the underlying tables and preserve exclusions where the links remain unverified. These examples were selected for checking, so they cannot estimate how common reporting errors are. Responses to the five clinical questions can improve individual entries without holding up the rest of the evidence work.

Run `python3 replay.py` for offline checks. The optional arguments are the prior and current retrieval cache roots. They enable source and graph checks as detailed in the modules. The original files are not bundled. Each module identifies sources and limits. Software checks reproduce calculations and observed labels. Clinical judgments and the correspondence between curves and participants still require review.
