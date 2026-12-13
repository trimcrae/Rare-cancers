---
id: DOC-EMC-CLINICAL-AUDIT-20261213
title: Which published EMC numbers can patients and researchers use?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Record a parallel public evidence audit and decisions for follow-up research.
scope: Treatment, lung surgery, citation accuracy, repeated cohorts and prognosis in extraskeletal myxoid chondrosarcoma.
audience: [maintainers, external reviewers, collaborators]
---

# Which published EMC numbers can we use?

**The strongest research opportunity is to recover treatment outcomes buried in trials that included many kinds of sarcoma.** A focused search found [seven additional prospective trial groups](screen/additional.csv) with information about response in extraskeletal myxoid chondrosarcoma (EMC). Two reported a partial response in EMC. One reported zero confirmed responses among eleven participants. Others contain useful pieces of information in figures or subgroup totals. These results would be easy to miss in a review centered on EMC titles.

**The most important error to prevent is turning follow-up time into a life expectancy.** A Japanese registry gives 38 and 41 months as both follow-up and disease-specific survival medians. Its own five-year estimates show that well over half of each group had survived without dying of EMC. Neither number can tell a patient how long they are likely to live.

[19 questions, answers and source links](findings.csv) · [59 publications screened](screen/studies.csv) · [30 registry records screened](screen/registry.csv) · [22 citation comparisons](citations/claims.csv) · [Run the checks](replay.py)

## Three questions worth clarifying

| Priority | What the source says | What the check shows | Smallest useful clarification |
| --- | --- | --- | --- |
| 1. [Survival in Japan](prognosis/README.md) | The median is 38 months overall and 41 with spread at diagnosis. | The same groups have 88.6% and 75.8% disease-specific survival at 60 months. A survival curve cannot cross below half and then climb back. | Did these summaries count observation time, including those alive at last contact? Were either of the actual survival medians reached? |
| 2. [Cancer returning near the surgical site](citations/README.md) | Two reviews report recurrence in 58% with involved margins versus 7% with clear margins. | [Giner’s published table](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/2) gives **freedom from recurrence** in 58% with clear margins versus 7% with involved margins. The worse group stays the same. Both the group labels and the outcome changed. | Does a separate analysis support the quoted risks? If the table is the source, preserve the original endpoint and state the time point. |
| 3. [Second-line treatment](coherence/README.md) | Chiusole reports 46.1% disease control. | The text gives five stable, eight progressing and one unclear. Even counting the unclear case as controlled gives 6/14 or 42.9% under consistent definitions. The first-line figure passes the same check. | Which people were assessable in each regimen, and how were their outcomes counted in the total? |

These are questions about specific statements. Each may have an explanation that is missing from the accessible material. The original margin tables were available separately from a restricted article. [The only identified paper citing the registry](followup/README.md) could be checked only through its abstract and references. [Fifteen searchable citing articles](forward/README.md) did not clearly repeat the 46.1% figure. Eleven more article bodies were unavailable and one index entry remained unresolved. There is no basis for saying that all three discrepancies have spread widely.

## Findings across the five investigations

### 1. Treatment response

[The historical synthesis](../../manuscripts/endpoint/response-endpoint-indolent-tumours.md) needs a scope correction. Its 6/47 and 42/47 arithmetic is reproducible for the selected denominators. The response categories cover 46 entries. Six partial responses plus 36 stable cases explain the 42. A best scan showing stable disease says nothing by itself about the duration, symptoms or what would have happened without treatment. Retire the wording that the 47 represent everyone ever evaluated in a prospective trial. [Counts, sensitivity tests and limitations](treatment/README.md).

The [cabozantinib trial](screen/README.md) provides a direct link to the lung project. Three people with EMC enrolled. One had lung nodules observed for two years before treatment, a confirmed partial response after ten cycles and ongoing study participation after 99 cycles. This is a valuable case to retain. The study cannot give a reliable chance of benefit, prove a lung-specific effect or identify who would respond. The [figure checks](figures/README.md) and [R1507 registry reconciliation](r1507/README.md) recover important less favorable observations as well.

### 2. Surgery for lung metastases

[The 13-patient comparison](lung/README.md) leaves room for either direction of association under a conventional survival test. The groups may overlap. The much larger apparent benefit in a mixed sarcoma study involves only three EMC cases with no separate outcomes. People chosen for surgery often have fewer nodules and less disease elsewhere. Stop short of an effect estimate. A credible comparison would need to start when lung relapse is detected and track who was eligible for surgery, the dates of operations and other treatments.

### 3. Citation accuracy

[The citation checks](citations/README.md) cover 22 selected claim groups, including seven matches and three discrepancies. Two of the three concern the same margin table. Six need qualifications and six remain unresolved. Several claims come from the same papers or authors. There is no interpretable error percentage for the literature as a whole.

[Drilon’s graph](drilon/README.md) supports its published landmarks. The cited 25% refers to eight of 32 treatment courses with at least six months of stable disease. The paper separately estimates that 40% remained alive without progression at six months. A later trial protocol uses the former figure as a progression-free rate. The numbers address different questions. The trial’s 50% design threshold remains a [separate issue](../2026-12-13-emc-response/endpoint/README.md).

### 4. Repeated patients

[Four Japanese reports](overlap/README.md) trace back to the same two people with EMC on trabectedin. A frequently quoted 12.5 months without progression came from five people, three with another diagnosis. No EMC participant was in that comparison’s control arm. In two European series, six treatment entries could represent three to six distinct people. Publication count is a poor proxy for patient count.

### 5. Prognosis

[Size, grade and fusion partner](prognosis/README.md) answer different questions. Larger tumors were associated with later spread in several cohorts. In the Japanese registry the adjusted grade association was strongest for distant spread, with weaker evidence for local return or death from EMC. Its key model results survive the checks despite the survival wording problem. No comparison here demonstrates that fusion partner adds reliable individual predictions beyond tumor size and spread at diagnosis.

## Research decision

Build the next paper around **how much usable treatment evidence for EMC is recoverable only by examining mixed trials, figures and registry results**. The seven groups establish feasibility. The current searches differed in design, so their yields do not measure the advantage of any one search method. Several sources were already in the repository, including the [September census](../../literature/emc-census-2026-09-12/REPORT.md). The added value lies in connecting outcomes to their eligible groups and identifying what can be used.

1. Freeze eligibility, search terms and a closing date before expanding. Start with the same underlying set of prospective sarcoma trials. Have one pass use title and abstract only, a second inspect full texts, then add figures, supplements and registry postings. Include negative results and unresolved trials.
2. Use one row per trial cohort and link every related publication. Record entry, assessability, response rule, timing, prior progression, disease sites and the exact location of each number. Keep “no reported outcome” separate from “no response.” Verify all proposed additions against the primary source. Keep competing interpretations and request an independent reading before publication.
3. Make the primary result the number of additional distinct trial groups with at least one assignable EMC response category. Report weaker constraints separately, such as partial response **or** stable disease. Never add a person twice for appearing in a figure, registry and article. Report unresolved cross-trial reuse. Give examples where the extra evidence changes the interpretation, without ranking drugs.
4. Continue individual clarification work only for consequential discrepancies. A response from an author could resolve the three questions above. The evidence recovery project can proceed independently.

## Scope and reproducibility

This was a targeted, exploratory audit on 13 December 2026. The starting material was the repository at revision `2f63fffdde69d3e0fed466cb2067ebf01dcb3427`, including the [earlier response work](../2026-12-13-emc-response/README.md). The survival follow-up, second-line reconciliation, forward searches and extra figure checks followed leads found during review. There was no external registration. Automated literature retrieval, AI-assisted extraction and separate computational checks helped identify candidate discrepancies. These checks do not constitute independent human adjudication, peer review or clinical advice.

With Python 3.11 or newer, run `python replay.py` in this directory. It checks the frozen inputs and calculations without network access. Each section lists original URLs, retrieval details and the extra steps for verifying source files or pixels. [Identifier checks](identifiers.json) supplement the individual source logs. A historical supplement was read locally after a fresh download failed. The text of its associated correction remains unverified. The searches can miss older terms, paywalled results, extra trial cohorts and newly indexed records. No new individual patient data were collected. No author or editor was contacted for this audit.
