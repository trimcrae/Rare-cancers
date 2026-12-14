---
id: DOC-EMC-POG-GRADE-MARGINS
title: What three pediatric trials can tell us about one EMC case
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether grade counts or overlapping publications identify spread or response for an individual case.
scope: POG 8653, 8654, 9553 and selected reanalyses of their participants.
audience: [external reviewers, maintainers]
---

# Can tumor grade establish whether the EMC had spread?

**No individual stage follows from the grades.** [Khoury et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2987713/) include one extraskeletal myxoid chondrosarcoma (EMC) in a pooled review of three Pediatric Oncology Group (POG) trials. Tables 1 and 5 place it in a group scored grade 3 by POG and grade 2 by the French system (FNCLCC). The group contained both localized and metastatic tumors under every allocation compatible with the subgroup counts used below. Lung spread, chemotherapy receipt and response remain unknown for the EMC case.

## An arithmetic explanation for the conflicting denominators

[Table 4a](https://pmc.ncbi.nlm.nih.gov/articles/PMC2987713/#T4) adds to 132 in both systems, despite 130 patients in the abstract. Reconstructing it from two other places in the report gives a testable alternative. Each triple lists grades 1, 2 and 3 in order.

| Source | POG | FNCLCC | Total |
|---|---:|---:|---:|
| Localized, Table 4b | 3, 34, 65 | 9, 58, 35 | 102 |
| Metastatic, Results paragraph discussing Table 4 | 1, 4, 23 | 3, 16, 9 | 28 |
| Sum of these two strata | 4, 38, 88 | 12, 74, 44 | 130 |
| All patients, Table 4a | 4, 38, 90 | 12, 75, 45 | 132 |

The authors state that every FNCLCC grade 3 tumor was POG grade 3. With that assumption, subtracting the two grade 3 columns gives 30 localized and 14 metastatic tumors graded high only by POG. The sum, 44, matches [Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2987713/#T5). The overall reconstruction also gives 42 below grade 3 under both systems and 44 grade 3 under both, agreeing with [Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2987713/#T6) and the [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/20166208/). The Results also repeat the conflicting counts of 90 and 45. This is an internally consistent alternative, without verification of the underlying records, an explanation for the difference or any recalculated survival estimate.

Of the 44 discordant tumors, three were FNCLCC grade 1 and 41 were grade 2. The [code](check.py) enumerates nonnegative integer grade tables for both stages satisfying the subgroup margins, the nesting assumption and Table 5. All four possible splits of the 41 grade 2 cases are feasible.

| Localized | 27 | 28 | 29 | 30 |
|---|---:|---:|---:|---:|
| Metastatic | 14 | 13 | 12 | 11 |

Either assignment of the lone EMC fits every column. These are bounds on counts, with no assumption that different diagnoses are interchangeable or equally likely to metastasize. The article provides no person-level linkage.

**Separate grading question.** [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2987713/#T2) places “Myxoid chondrosarcoma” and myxoid liposarcoma in grade 1. Table 5 includes both an explicitly extraskeletal myxoid chondrosarcoma and a myxoid liposarcoma at POG grade 3. Histologic labels and actual grading rules need checking. At exactly five mitoses per ten high-power fields the Methods allow grade 2 when other criteria permit, while Table 2 states at least five for grade 3 in applicable tumors. The [1995 grading abstract](https://pubmed.ncbi.nlm.nih.gov/8539226/) uses more than four. No individual mitotic count was verified for EMC. Do not regrade it.

## Trial evidence and overlap

- [Trial 9553](https://clinicaltrials.gov/study/NCT00002804) records 43 actual enrollees and no posted results. Its planned pulmonary interventions included surgery or radiation. [Pappo et al.](https://pubmed.ncbi.nlm.nih.gov/15767644/) report 39 eligible and a 41% overall response rate across histologies. These counts fit Khoury's account. Eligibility and planned interventions cannot identify who had lung disease. Targeted registry searches for 8653 and 8654 returned no matching records.
- [Ferrari et al., Tables 1–2 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3539303/) include 20 from 8654 and 21 from 9553 among 304 patients with initially unresected disease **without distant metastases**. Responses were assessed after two cycles in 9553. The histology rows sum to 304, including 61 spindle cell tumors without further specification. No chondrosarcoma label appears. The pooled study did no new central review. Its 41 POG participants and the 41 grade-discordant FNCLCC grade 2 cases above are defined differently. Do not equate them, assume complete overlap, or add them as independent observations.
- [Dillon et al.](https://pubmed.ncbi.nlm.nih.gov/1314309/) report 75 cases in a multicenter POG study begun in 1986. Potential overlap is unresolved. The abstract mentions pulmonary spread but gives no EMC assignment. The [earlier evaluation](../../2026-12-14-emc-japan/back/README.md) of [8653](https://pubmed.ncbi.nlm.nih.gov/10561182/) and [8654](https://pubmed.ncbi.nlm.nih.gov/9473754/) stands. Observation was possible after resection. The original trial full texts remain pending.

## Coverage and verification

The [receipts](sources.json) record searches on 14 December 2026. Europe PMC returned 76, 68 and 77 citing records for 8653, 8654 and 9553, respectively. We screened 144 distinct PubMed titles and 136 available abstracts for trial codes, POG, pooling, chondrosarcoma or NR4A3. Seven matched, including the source reports, Khoury, Ferrari, a separate trial and two reviews. Of 48 records with a PMC identifier, 40 yielded version 1 XML from the public archive, including Khoury and Ferrari. Eight archive prefixes returned no files. We screened nonbibliographic text including tables for numeric trial codes and disease terms. Of 15 matching texts, the other code mentions concern a [treatment scheme for synovial sarcoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC10512667/), [radiation guidelines](https://pmc.ncbi.nlm.nih.gov/articles/PMC3316976/) and a [later low-grade cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC11534274/). None resolved the POG case.

Separate leads outside these three cohorts include the later study's “extra-skeletal chondrosarcoma ‘chordoid type’” footnotes, [six extraskeletal chondrosarcomas with subtype unclear](https://pmc.ncbi.nlm.nih.gov/articles/PMC11555289/) and [a combined EMC and liposarcoma group on R1507](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009782/). See the [ARST0332 and Egyptian reports](../cog/README.md) for the first two labels. Reuse the [R1507 registry and trial analysis](../../2026-12-13-emc-audit/r1507/README.md) for that distinct cohort. The other disease matches in this screen were background mentions, different subtypes or reports without a link to the three POG cohorts. The citation screen cannot exclude evidence in unindexed texts, other disease labels, images, supplements or unavailable reports. Some broader Europe PMC queries timed out. PubMed warned that the three quoted POG codes were absent in its targeted query. The full-text comparison is exploratory.

Run `python -B check.py` for the reconstruction or add a directory of downloaded files keyed by receipt name to check original hashes, inputs and searches. Search results may change. Checks used archived author text. The Wiley HTML and PDF returned 403 and the public archive list lacked a PDF. Verify the typeset Tables 2, 4 and 5 and seek a trial-by-diagnosis table before pursuing a correction. AI-assisted review awaits independent human verification.
