---
id: DOC-EMC-CRITERIA-20261215
title: Metastatic disease, previous treatment and scan response in two EMC cohorts
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Separate the evidence for metastatic disease, tumor shrinkage, stability and earlier therapy.
scope: Two recruitment periods for sunitinib plus nivolumab and selected reports relevant to scan interpretation.
audience: [external reviewers, maintainers]
---

# What do the two studies tell us about metastatic EMC?

**At least three of the four people with extraskeletal myxoid chondrosarcoma (EMC) in the initial trial appear to have had metastatic disease when treatment began. All four were followed for over 11 months without an earlier recorded progression.** In the separate EMC cohort, at least ten of the 16 people reported free of progression at six months had stable disease as their best result. Neither study identifies which lung tumors responded or how quickly they had grown before treatment.

## Two findings that can be checked without identifying individuals

| Sunitinib plus nivolumab study | What the published numbers establish | What remains open |
|---|---|---|
| [Initial mixed sarcoma study, Tables 1 and 3 and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) | Among 52 phase II participants, at most four had locally advanced disease without distant spread at entry. Their subgroup's six-month progression-free estimate was 25%. At most one could still be followed without progression at six months. The chart places all four EMC cases beyond 11 months, so at least three had distant spread at entry. Three bars extend beyond 15 months, so at least two of those also had distant spread. [Assumptions and tests](esmo/README.md) | Requires a common central analysis and standard survival calculation. The one person with a partial response could be in either baseline group. Three others had no progression at last central review. Their eventual progression dates are unknown. |
| [Later EMC study, ASCO 2025 abstract 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) | Of 24 entrants, 18 had stable disease as their best scan result and 22 had metastases. Only six entrants fall outside the reported stable group. Of 16 described as progression-free at six months, at least ten therefore had stable disease as their best response. At most two lacked metastases, so at least eight had both features. [All overlap bounds](expansion/README.md) | The abstract separately reports 77% and 16/23. These bounds use the count alone. They require the three groups to come from the 24 entrants. The actual overlap, two entrants without a reported response category and the reason for the different six-month summaries remain unclear. |

The later trial was prompted by the initial signal. [Keep the cohorts separate](../2026-12-14-emc-lung-growth/membership/README.md). The reported prior progression requirements help describe eligibility. Neither a requirement nor time on treatment supplies a pretreatment growth rate. With no comparison group, these observations cannot establish how much the combination slowed disease.

## A clue about earlier treatment

The initial trial reports a **15.5-month median** time without progression in people previously treated with drugs targeting the tumor's blood supply. A standard Kaplan–Meier median must occur at a recorded event in this example. Only the ninth bar in the [journal figure](https://jitc.bmj.com/content/jitc/8/2/e001561/F3.large.jpg) fits. It is the sole EMC partial responder. This suggests previous exposure if Table 3 and the chart use the same participants, event dates and time origin. [Three renderings of the figure and alternate median rules](median/README.md) support that conditional inference. No direct patient-level statement establishes the link.

This matters because the later abstract suggests that earlier use may work better. Its comparison splits people by prior antiangiogenic drugs. At least four of 17 without that exposure had received other treatment. The comparison cannot establish a first-line advantage. We cannot name any prior drug for the initial responder or say that one treatment overcame resistance to another.

## What counts as response?

- [Scan rules](registry/README.md) allow a Choi partial response based on tumor density even without substantial shrinkage. In the first study, 25 had a partial response by Choi and six responded by RECIST across all phase II diagnoses. Even allowing for different denominators, [at least 16 of the 25](comparison/README.md) must have been stable or progressing by RECIST if both assessed groups came from the 49 shown in the flowchart. The minimum is 13 if both came from all 52. These are mixed-study bounds.
- The meeting coverage, [citation search](followon/README.md) and [earlier trial reports](../2026-12-15-emc-linkage/interim/README.md) did not independently verify the review's two Choi responses in EMC. They may include the person with a RECIST partial response. We could not recover the original oral presentation. A [published case and its timing](case/README.md) cannot identify the responder or even assign the case to a recruitment period with confidence.
- [Axi-STS, Figure 2](https://www.nature.com/articles/s41416-023-02416-6/figures/2) reverses the labels for partial response and progression. Compare the [PDF caption on p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/PMC10628187.1.pdf#page=6) with the [protocol on p. 43](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/41416_2023_2416_MOESM1_ESM.pdf#page=43). A participant reclassified as EMC appears to have started axitinib and then been excluded from the analysis. [The records](paired/README.md) support a separate caption check. There is no evidence here of incorrect clinical assessments.

## Decision and next evidence

**Keep the six-month letter unchanged.** The [24-week scan schedule](registry/README.md) does not explain how the later trial handled the six-month endpoint. Keep the [five known positive trial groups](../2026-12-13-emc-validation/README.md) in the retrieval study. Record exposure, measurement, individual response and conditional inferences separately. No additional trial here supplies an assignable EMC best response. Independent human testing on fresh records remains necessary. The earlier [78% discrepancy](../2026-12-15-emc-linkage/companion/README.md) and the Axi-STS caption both need independent human verification before any correction inquiry. These exploratory checks do not support an efficacy or sequencing paper.

**Next step.** Look for an independent public breakdown of prior antiangiogenic therapy by histology and RECIST response in the initial cohort. The most useful confirmation would be a count for the sole EMC responder with the analysis date. A different table population, a revised event time or a direct treatment history could overturn the inference. For the expansion, seek the 2025 poster or results table separating treatment-naïve participants from previously treated participants without antiangiogenic exposure. Revisit the original slides only with a new source.

## Reproduction and coverage

Run `python -B replay.py` in this directory to check the stored extracts and calculations. With a cache containing one `<section>/raw` directory per analysis, supply its root as an argument to check source hashes and selected extractions. Source links, query receipts, estimates, unavailable documents and limits appear in the eight sections. Source documents are excluded. Checks used Python 3.12, lxml, PyMuPDF, NumPy, Pillow and pdftotext. Some earlier verified snapshots were reused.

The [original plan](plan.txt) followed the [last handoff](../2026-12-15-emc-linkage/README.md) from aff8f6a3d7 at 23:01 UTC on 15 December. Seven slots covered coordination and scan comparison, conference evidence, trial protocols, the expansion, the individual case, other drugs and a citation challenge. Two AI readers independently noticed the bound on metastatic disease. The prior exposure inference was exploratory. Two further AI checks challenged its assumptions using shared context. No independent human review. Inherited model and effort, usage unavailable. About 14 minutes before repository checks. This is a targeted review with incomplete source coverage.
