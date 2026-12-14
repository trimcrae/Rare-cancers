---
id: DOC-EMC-TRIAL-SEARCH
title: What a fixed search of 659 sarcoma reports added
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Quantify the effect of reading deeper and the separate effect of searching more papers.
scope: PubMed reports with a PMC link and supplementary disease-specific PMC searches.
audience: [external reviewers, maintainers]
---

# Reading deeper recovered more than adding sarcoma papers

**Correction, 14 December 2026.** Khoury et al. (PMC2987713) explicitly list one EMC participant in Tables 1 and 5. The original supplementary ledger incorrectly says “without explicit EMC.” [The additional table search](../../2026-12-14-emc-japan/back/README.md) explains why the record was missed. The report gives no assignable treatment response and falls outside the main 659 reports. The original ledger is preserved.

**Historical extraction.** This section and its replay retain the original six before adjudication. Use [the corrected five-group result](../../2026-12-13-emc-validation/README.md) for best overall response. The original count includes a target-lesion label. A [separate figure finding](../../2026-12-13-emc-validation/adjudication/README.md) is conditional.

**One trial group yielded a specific EMC response category from its indexed title and abstract. Six did after targeted reading of the reports and figures. All six were among the papers already retrieved in the original screen.** The 629 papers outside that screen yielded no further *clear* category under the chosen rules. The point of the comparison is retrieval. The numbers do not describe how often a treatment works.

## Two different comparisons

| Step in the fixed PubMed search | Papers or trial groups |
| --- | ---: |
| PubMed IDs with a PMC link | 659 papers |
| From the earlier 59-paper screen | 30 papers |
| Outside that earlier screen | 629 papers |
| Term hit in the PubMed title or abstract | 3 papers |
| Any term hit after article search | 44 papers |
| Directly assignable category from title or abstract | 1 trial group |
| Directly assignable after further reading | 6 trial groups |
| Only partial information for assessed cases | 5 other trial groups |
| Reported stable disease with a disputed denominator | 1 further trial group |

A group qualified when at least one person with explicit EMC could be linked to a specific best response. A description of activity alone failed that test. Among the three title or abstract hits, one was a review, one described activity without naming the category, and one allowed a deduction from counts. All 44 flagged papers were triaged. The [decisions](decisions.csv) give a reason for each. E means a specific category, C a constraint, Q a reported category with a disputed denominator, and a dash means no additional qualifying category or constraint was credited. Some trial groups have several reports. No group contributes two successes. For RO4929097 only the phase Ib observation contributes to the specific count. We did not count the phase II arms separately as constrained because their figure labels conflict.

| Trial group | Information unlocked | Basis |
| --- | --- | --- |
| Japanese trabectedin subset | Both stable | Inferable in the abstract, confirmed in the patient table |
| Cabozantinib | One partial response | Results name the subtype and category |
| IMMUNOSARC I phase II | One partial response | Central assessment in Results |
| Sorafenib | One stable case at six months or longer | Selected appendix table |
| First-line anlotinib | One stable case | Two linked chart panels |
| RO4929097 combination, phase Ib | One stable case | Figure 5A, separate from randomized phase II |

[Previously recognized trials](../matched/README.md) · [Figure readings and conflicts](../unclear/README.md) · [Other study groups](../extension/README.md) · [Diagnosis exclusions](../diagnosis/README.md) · [Japanese reuse](../../2026-12-13-emc-audit/overlap/README.md)

**What if the rule changes?** Crediting the cabozantinib abstract's nonspecific activity changes the opening count from one to two, but it still takes the full paper to learn which response occurred. Counting R1507’s problematic statement that some cases were stable raises six to seven. The earlier 59 were known, and screening was unblinded. These are descriptive comparisons within the same retrieval. They do not establish reproducibility by a second human reader.

## Search and reproducibility

[Plan recorded before retrieval](plan.md) · [Queries, translated terms, hashes and dates](queries.json) · [Article-level frame](frame.csv)

The initial invalid filter `pmc[sb]` returned an error for that term and was discarded. The corrected `pubmed pmc[filter]` implements the intended requirement. PubMed returned 659 IDs. All received machine-readable article text using public PMC XML, Europe PMC XML, PMC HTML or transcribed scans. Some old texts contain OCR errors. Two records initially exposed only PDF links and were recovered through another full-text service. Files were matched to PubMed records by their PMC accession. PubMed title and abstract were scored separately from the article. A paper without an abstract contributes only its title to the first pass.

The final text search checks the disease name and variants, NR4A3 and abbreviations with and without spaces between text nodes. Including floating tables and alternate spacing helped catch occurrences hidden by markup. The inclusive text flag can also catch a reference, a URL or another meaning of EMC. Manual review excludes these. The initial screen was followed by targeted retrieval of figures, supplements and registrations. An exploratory OCR pass on some charts was incomplete because many downloads failed. No result rests on OCR alone. The unflagged papers were not individually read or exhaustively searched in every image. Absence of a text hit cannot prove absence of a treated case.

The parallel **supplementary search** of PMC used disease names with trial-related terms (317 results) and, separately, response or figure language in sarcoma reports (110). The search engine translated the clinical trial label to all fields. The resulting 325 unique accessions included 39 from the fixed frame. Of the other 286, 285 had searchable article text. The [one metadata-only record](https://pmc.ncbi.nlm.nih.gov/articles/PMC3563805/) concerns local surgery with photodynamic therapy. The inclusion columns in frame.csv are `core`, `clinical` and `words`. The two supplementary queries were for discovery, not an independent replication. The most relevant additional reports are in [mixed cancers](../mixed/README.md) and [two further trials](../baskets/README.md). Unexamined supplements and the remaining unavailable records preclude a claim of exhaustive coverage.

Run `python check.py` offline for counts and classifications. With lxml and the original files, `python check.py --cache PATH` verifies the query and article digests, joins records, and repeats the matched text search. Use the file column of frame.csv and the keys in queries.json as local names. Search engines can change records, even for an identical query. The original 59-paper file is cross-checked when present. Full articles and licensed figures are not redistributed.

## What the additional 286 records contributed

[One screening decision per record](extra.csv) · [Follow-up searches and registry versions](followup.json)

Six parallel AI-assisted passes used disjoint sets of titles and selected term contexts, with full articles checked for candidates. This is a single screening pass per record, without independent human adjudication. There were 269 exclusions from the prospective screen, 16 records for closer inspection including overlaps, and one surgical paper without accessible body text. Two excluded retrospective reports are examined separately. The results below are outside the fixed comparison.

### A second long observation in a trial across cancers

[Idasanutlin phase I, Clinical activity](https://pmc.ncbi.nlm.nih.gov/articles/PMC8541972/) reports **696 days of stable disease** in one person with EMC. The abstract says only that two patients with sarcoma were stable for more than 600 days. The other case, 620 days, involved leiomyosarcoma. The study reported no objective responses among 85 assessed participants across cancers. The number with EMC is unclear. There was no requirement for documented growth within a fixed recent period. In a cancer that sometimes grows slowly without treatment this matters.

The [first supplement, Fig. S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8541972.1/10637_2021_1141_MOESM1_ESM.docx) shows the longest exposure in a sarcoma case with matching schedule and TP53 classification. Its horizontal axis measures time to last dose. It cannot replace or independently confirm the interval of stable disease. The [registry](https://clinicaltrials.gov/study/NCT01462175) had no posted results. The schedule-specific stability fractions sum to 23/72 versus 26/85 overall. Additional study cohorts could account for that difference, so no error is inferred. A separate search for the drug or its aliases plus the disease or gene returned ten PMC records. It did not establish a second independent EMC outcome on idasanutlin. The repository's October functional metadata already listed the publication.

### A correction to the first screen

[INBRX-109, Table 1 and Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10425732/) mentions a laboratory model **and** a participant categorized as extraskeletal myxoid. The [first screen](../../2026-12-13-emc-audit/screen/README.md) missed the latter. Footnote d qualifies the diagnosis, based on investigator assessment. The efficacy set includes all five nonconventional participants if the published groups map as indicated. Four had disease control. Both partial responses occurred in the conventional group. This rules out an objective response for the EMC-labeled case under that mapping. The graph does not distinguish which nonconventional case progressed. No molecular confirmation is inferred. This changes neither the 659-paper comparison nor the number of strictly assigned categories.

### Accounting for the remaining 14 review flags

- Two trial reports contain the [15-month observation and the selumetinib constraint](../mixed/README.md). Two more concern [trastuzumab deruxtecan and KW-2450](../baskets/README.md).
- The [trabectedin pathology paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC4828789/) uses the same two Japanese participants. [Spartalizumab](../matched/README.md) is also a previously recognized group. [Ascorbate and radiation](../mixed/README.md) contributes a surgical measurement.
- Two trial-linked case reports provide a safety or clinical course observation. [Cemiplimab](https://pmc.ncbi.nlm.nih.gov/articles/PMC5759826/) showed 18% shrinkage at eight weeks, classified as stable. Encephalitis and death followed. Attribution is uncertain. This case is in the [September census](../../../literature/emc-census-2026-09-12/REPORT.md). [Atezolizumab](https://pmc.ncbi.nlm.nih.gov/articles/PMC12660641/) was followed by further local progression at three months, with no formal best response given. Later regression followed other interventions. Neither case estimates the outcome frequency of a trial cohort.
- [GEIS](https://pmc.ncbi.nlm.nih.gov/articles/PMC2361345/) excluded the EMC enrollee from all analyses. [Serum study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3342254/) lists three EMC cases at baseline in two trials without assigning outcomes. [AMXT 1501 and tazemetostat](../unclear/README.md) lack an assessment link or definite enrollment.
- One pembrolizumab combination uses [a nonspecific diagnosis](../diagnosis/README.md). Similarly, a [review table](https://pmc.ncbi.nlm.nih.gov/articles/PMC9853527/) suggests looking at a [second pembrolizumab study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5833654/). That primary report describes two extraskeletal chondrosarcomas without the myxoid qualifier. We cannot verify EMC from that alone.

The supporting search establishes leads only. It cannot tell us how many qualifying studies in other cancers were missed. No supplementation changes the original comparison.
