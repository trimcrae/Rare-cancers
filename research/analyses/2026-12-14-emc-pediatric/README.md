---
id: DOC-EMC-PEDIATRIC-LUNG
title: What surgery and missing measurements mean for two pediatric EMC lung reports
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Determine what can be assigned to lung spread, chemotherapy and surgery from primary accounts and related cohorts.
scope: Two children with reported pulmonary involvement, pediatric trial assignments and a separate adult trial overlap check.
audience: [external reviewers, maintainers]
---

# Two lung metastases, no measurement of drug response

**Two reports support lung spread in children diagnosed with extraskeletal myxoid chondrosarcoma (EMC). Both children had lung surgery. Neither history tells us whether chemotherapy shrank the lung tumor.** The reports describe different children. Neither provides a patient-specific NR4A3 result. The distinction matters when comparing these diagnoses with modern molecularly confirmed series.

## What the original reports add

| Primary account | What the authors report | What to record |
|---|---|---|
| [Ibrahim et al., 2014, pp. 424–425](https://web.archive.org/web/20170810035222id_/http://www.josonline.org/pdf/v22i3p423.pdf) | A right lung mass appeared on imaging five months after amputation. One course of chemotherapy preceded lung surgery. The excised tissue was consistent with metastasis. Eight more courses followed, with radiological remission at two-year follow-up. | Lung involvement supported by pathology. No size before or after the first course, no reliable time origin for the two years. Both the effect of the drugs alone and the rate of change before treatment remain unknown. |
| [Andrade Rojas et al., 2025, Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12285907/) | Microscopy confirmed metastasis. The reported 9 mm refers to the excised nodule. The report describes surgery before discussing chemotherapy and radiation. A later recurrence was local. | Never use the specimen size as the starting value of a scan series. The exact dates of surgery and treatment are incomplete. No linked lung response or duration of lung control. |

The [previous handoff](../2026-12-14-emc-japan/README.md) identified the first report from an abstract. A copy of the journal PDF preserved in 2017 answers the pathology question. On **the same page**, the table names chemotherapy and remission but omits lung surgery. The prose includes the operation. The abstract also includes it. [A later citation](https://pmc.ncbi.nlm.nih.gov/articles/PMC6485760/) mentions the lung spread without the operation or subsequent remission. A reader could overstate the drug benefit from one source or miss a favorable outcome from another. The documents differ in detail. We cannot infer why the authors chose those details.

For the retrieval paper, use this as a worked example of comparing abstract, table, narrative and later citation. Preserve the chronology, the site of each measurement and any intervening surgery. **Do not count an unmeasured response as treatment failure.** The sources support neither a response rate nor a pediatric prognosis.

- [Full primary report check](report/README.md) covers every row of the 12-entry table, including a refusal of chemotherapy and a remission at a different site. [Local publication search](ibra/README.md) found no additional account that resolves the operation or number of nodules.
- [Citation tracing](late/README.md) checks nine citing candidates and a misleading bibliographic number. [Diagnostic review](child/README.md) checks the second case, possible mimics and a sex mismatch between the 2014 table and the cited Boyd case. Several historical primary reports remain unavailable.

## What changes in the trial evidence

| Evidence | Supported finding | Why it matters |
|---|---|---|
| [Three historical pediatric trials](pog/README.md) | One EMC in a pooled pathology study. The reported localized and metastatic groups together give 130 patients, consistent with two other tables. The printed overall grade counts sum to 132. | Every feasible reconstruction using the subgroup margins still allows either stage for the person with EMC. Treatment cannot be assigned. |
| [Children's Oncology Group ARST0332](cog/README.md) | A trial footnote uses “chordoid type,” explicitly associated with EMC in the registry. If all labels in the footnote were represented, one or two people had that label. At most one could be in the chemotherapy arm of this subgroup. | A record of actual participants is stronger evidence than eligibility. Neither exact treatment nor a response is recoverable for EMC. The five EMC cases in a pooled regional lymph node study may overlap. Regional node findings do not establish lung spread. |
| [Historical terminology tested in 944 archived reports](aliases/README.md) | Of 28 matches, only two were outside the initial flags. Both had already been investigated using alternative spellings. The trial footnote and the pooled study are external controls. | No change to the [five groups with assignable best overall response in 659 papers](../2026-12-13-emc-validation/README.md). No post hoc expansion of that comparison. |

## A separate adult trial check

The new [paired expression lead](../../EMC_EVIDENCE_INDEX.md) prompted an [overlap and figure analysis](immune/README.md) of IMMUNOSARC. Of four adults with EMC, three contributed tumor profiles before and during treatment, and three contributed plasma profiles at both times. **At least two had both**, assuming the same four people. Earlier and later analyses cover overlapping participants. No public linkage identifies the person with a partial response, the biopsy site or change in a lung lesion.

The [2024 repository manuscript, Figure 4C](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf#page=42) compares 23 people with **several sarcoma types**. Its P value of 0.0014 agrees with a reconstruction from the plotted events and with the Results after rounding. The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/39283727/) says 0.014. Both fall below 0.05. The more important limitation is that the score thresholds were chosen using outcomes in this cohort. The comparison using baseline samples includes at least 15 of the same 23 people under a common cohort of 65. It cannot show that the score will predict treatment benefit for a new person with EMC. Check the final typeset figure and possible adjustment for threshold selection before proposing any correction.

## Decision and next step

Keep the case histories and the trial footnote for the evidence-retrieval paper after human review. The mixed-trial statistical issue is a separate verification candidate. No standalone chemotherapy efficacy paper or clinical recommendation follows. These targeted leads cannot establish the frequency of errors in the literature.

The next public-data question is whether [Shao et al., 40 cases](https://pubmed.ncbi.nlm.nih.gov/27402218/) supply a diagnosis, site and follow-up for their single adolescent, and whether that person could overlap an earlier case. Seek an individual table, supplement or companion report. Do not combine the mentions of an adolescent and a sacrococcygeal tumor in the abstract into one patient. If unavailable, check the source methods for the [117-case survival summary](report/README.md) before reusing any estimate for metastatic disease. Reopen the Ibrahim measurement question only for new clinical text or scans.

## Reproduce and review

Run `python -B replay.py` with Python 3.12 from this directory in the repository. The eight sections include a comparison with the earlier [frame](../2026-12-13-emc-trials/survey/frame.csv). Each section explains its additional checks on source files. [PubMed receipts](pubmed.json) identify the linked records. External full texts and the local search cache are not redistributed. The publicly archived article can be checked separately with `python -B report/check.py --pdf FILE` and PyMuPDF.

The [initial question](plan.txt) was recorded on 14 December 2026 at about 13:59 UTC on b9c10b19cc. One coordinator and six concurrent workers filled seven available slots. Work covered the journal archive, Malaysian sources, later citations, diagnosis, the two pediatric trial groups and the adult trial subset. A separate AI reading of Figure 4C with SciPy reproduced the calculation. Source checks and integration took about 14 minutes. Model and effort settings were inherited and usage was unavailable. The work is exploratory and AI-assisted. No independent human verification has occurred. Restricted source pages, possible cohort overlaps and pending primary records are listed in each section.
