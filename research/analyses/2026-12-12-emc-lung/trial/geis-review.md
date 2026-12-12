---
id: DOC-EMC-LUNG-TRIAL
title: GEIS-32 tissue and outcome evidence
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Assess the original trial, prior work and alternative evidence.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Can biopsy location explain an EMC drug study’s RNA findings?

**12 December 2026 · Evidence check for GEIS-32 · Unresolved**

The study reports an association worth checking. We could verify which tumors shrank and which fusion partners they carried in the RNA comparison. We could not verify where those ten specimens came from. The original protocol makes a simple lung-biopsy explanation less certain. Lung involvement in an individual does not tell us which tissue was sequenced.

## The contrary evidence comes first

The [Spanish](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/ES), [Italian](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/IT) and [French](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/FR) protocols, section E.2.2, specify **primary tumors** for the EMC angiogenic protein assays. These are records of one trial. They do not say which samples ultimately supplied RNA. The [supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf), printed page 1, calls for pretreatment tissue and, where feasible, post-treatment tissue. If all sequenced samples came from nonlung primary tumors, an imbalance between lung and nonlung biopsies cannot explain the group difference.

A separate [pleural EMC report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9527174/) found VEGF protein staining in tumor cells and surrounding tissue. It remains plausible that some blood-vessel-related differences reflect genuine tumor or local biology. Neither expression nor staining establishes whether a person benefits from treatment.

## What the 2019 report actually supports

The [published abstract](https://europepmc.org/article/MED/31331701) reports 26 treated, 23 eligible for the modified analysis, 22 evaluable and four objective responses. [Supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) Figure 1 on printed page 5 groups 12 with shrinkage and 10 without. That count comes from the survival plot, without an exact assessment window. Any decrease in size and a formal partial response are different endpoints. The [2017 interim abstract](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) reports an earlier one response in 20 evaluable participants from this same trial. Do not add the interim and mature counts.

Figure 2C on printed page 6 is an image. Its ten columns link the following features directly. Supplementary Table 3's shrinkage labels on page 23 agree.

| RNA subset | Partial response | Stable | Progression | EWSR1 partner | TAF15 partner |
|---|---:|---:|---:|---:|---:|
| Some shrinkage | 4 | 1 | 0 | 5 | 0 |
| No shrinkage | 0 | 3 | 2 | 3 | 2 |

These ten tumors represent a subset of the trial. The sampling mechanism is unresolved. Both TAF15 tumors in this subset were in the no-shrinkage group. A published [study of fusion biology](https://doi.org/10.1002/path.5284) describes partner-associated RNA differences. Sample overlap with that study is unresolved.

- **Lung-associated genes.** The first five rows of Table 2-1, printed page 8, are SFTPA2, SFTPA1, SFTPC, SFTPB and SLC34A2. [SFTPC is strongly lung enriched](https://www.proteinatlas.org/ENSG00000168484-SFTPC/tissue). Table 2-7, pages 18–22, compares the four partial responses with the two progressing tumors, a subset of the same ten. SFTPA2, SFTPA1, SFTPB and SLC34A2 have positive reported fold changes and adjusted P values below 0.05 there. SFTPC has the same sign but adjusted P = 0.519. These four related surfactant genes cannot be counted as four independent replications.
- **A real alternative explanation.** Figure 2C shows ten selected rows covering FLT1, KDR, FLT4, VEGFA, VEGFC, NOTCH1, NOTCH3, NOTCH4, DLL1 and DLL4. Comparing each row’s smallest displayed value among the five with shrinkage against the largest among the other five, only FLT1 and FLT4 separate completely. The same two separate when restricted to the five versus three EWSR1 tumors. This post hoc order check uses rounded values from a selected panel. It cannot establish prediction or isolate any effect of biopsy site. Table 2-6 includes SFTPB and SFTPC among many contributors to an inferred VEGFA regulatory signal. Direct VEGFA expression and an inferred regulator score are distinct.
- **Critical missing link.** The figure supplies no site, sample timing, tumor fraction or individual surfactant measurements. A group fold change cannot be joined to an individual tumor. Neither an association adjusted for biopsy site nor a clinical prediction rule is supported. Even perfect site data in this single-arm trial would leave treatment-specific benefit unresolved.

## Other evidence and limits

- [2020 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) and [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) summarize VEGF/Notch findings without a response-by-biopsy-site table. The [2025 GEIS signature abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11540) and [2026 SIGNIOS report](https://doi.org/10.1158/1078-0432.CCR-25-2580) use GEIS-32 solitary fibrous tumor samples, a different disease.
- [Davis et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/) profiled six EMC cases. The lung biopsy associated with two months of pazopanib exposure has no formal response in Table 1 and no matching donor in the [Xena expression manifest](https://ucscpublic.xenahubs.net/download/MET500/geneExpression/M.meta.plus.txt). [Chaiboonchoe et al.](https://doi.org/10.7717/peerj.21497) obtained six-case data by request and explicitly flagged biopsy-site heterogeneity. Do not count these as new independent patients or claim novelty for that general concern.
- [Japanese genomic profiling](https://pmc.ncbi.nlm.nih.gov/articles/PMC12320126/) reports one partial response and two stable cases in three pazopanib-treated EMC patients. [Another series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) reports one stable case. [A lung-biopsy case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9263521/) describes stable lung findings and a different metabolic response elsewhere. [Another case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/) reports differing lung and pelvic courses. These reports lack the linked RNA panel. Sites of disease, sites of response and tissue origins are separate fields. No pooling or assumptions about patient independence.
- [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02066285) and [EudraCT](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/results) supplied no posted response-by-specimen results. The supplement's page 24 proposal-based data-sharing window ended five years after 2019 publication. Current availability is unknown. [Bologna](https://cris.unibo.it/handle/11585/779084), [CSIC](https://digital.csic.es/handle/10261/214284) and [Sant Pau](https://iibsantpau.fundanetsuite.com/Publicaciones/ProdCientif/PublicacionFrw.aspx?id=16990) records did not resolve full-text access. The main article's methods and discussion remain unverified. No novelty claim is justified.

## Search and decision

[Retrieval log](geis-search.json) records public requests, limitations and source hashes. The target was any original GEIS-32 EMC site information, prior discussion of the specific concern, or an EMC dataset linking actual tissue site, RNA and measured pazopanib outcome. Searches included Europe PMC, citation searches, OpenAlex, Crossref, trial records, data repositories and targeted full-text screening. Search hits are overlapping records. The broad Crossref search was ranked and capped, and indexing, access failures and unnamed histologies limit sensitivity. Code search in the repository was inconclusive. The contemporaneous [evidence index](https://github.com/trimcrae/Rare-cancers/blob/014ae10c1dbde0263be83bea0ac44b532b6f48e3/research/EMC_EVIDENCE_INDEX.md) already addresses outcome definitions and specimen identity.

All 57 returned GEO records for pazopanib plus sarcoma were screened in metadata, covering six series. [GSE156344](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156344) contains response metadata but no sample labeled EMC. GSE282752 and GSE298261 have model experiments. GSE350838, GSE267805 and GSE150787 concern other histologies. The 43 records from the SRA EMC/trial search did not identify linked treatment labels. EGA and some full texts remained inaccessible or uninterpretable. Absence of labels does not exclude unreported cases. Search coverage remains incomplete.

**Keep this as an exploratory check.** First verify the main article and obtain an aggregate breakdown of the ten specimens by source, timing, tumor content and shrinkage group if available. If both groups include comparable sites, a descriptive within-site recheck may be informative. If site and response coincide, their effects cannot be separated here. If there are no lung specimens, close the lung-imbalance hypothesis. Do not promote a standalone biomarker paper or change care on this evidence.
