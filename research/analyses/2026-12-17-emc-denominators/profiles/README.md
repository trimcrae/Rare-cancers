---
id: DOC-EMC-DENOMINATORS-PROFILES-20261217
title: Which molecular results belong to EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate tested tumors, candidate findings and clinical outcomes in molecular profiling reports and cited reviews.
scope: Twelve published reports and selected public comparison sources. Human review pending.
audience: [external reviewers, maintainers]
---

# Which molecular results belong to EMC?

**A positive result required for inclusion cannot establish test sensitivity.** In [Rottmann et al., Myxoid tumors, Figure 4 and references 98–101](https://pubmed.ncbi.nlm.nih.gov/35808975/), the stated range for NR4A3 detection in extraskeletal myxoid chondrosarcoma (EMC) is 61% to 100%. [Noguchi](https://pubmed.ncbi.nlm.nih.gov/19775727/) reports 11/18 for NR4A3, 13/18 for EWSR1 and 15/18 for either. These counts imply nine overlapping positives. [Paioli](https://pubmed.ncbi.nlm.nih.gov/32572850/) required NR4A3 rearrangement. Its four named partner counts total 62 among 67 selected patients. Neither the unlisted five nor the inclusion rule tells us how many otherwise eligible tumors tested negative. The upper endpoint lacks an independent denominator here. Reference 98 reports EWSR1 results. Figure 4 illustrates two different tests.

## How samples became counts

| Source and location | Reading |
|---|---|
| [Racanelli](https://pubmed.ncbi.nlm.nih.gov/32351889/), Tables 1–2 and Supplemental Tables 1–3 | The anchored assay identified two of two comparison samples and eleven of twelve further EMC samples. The remaining NR4A3 rearrangement lacks an established partner. Additional software identified paired genes in capture data after negative primary calls. Those reanalyses add no samples. The [corrigendum](https://pubmed.ncbi.nlm.nih.gov/32656080/) concerns ethics attribution. |
| [Song](https://pubmed.ncbi.nlm.nih.gov/31965673/), Tables 1–2, Figures 1–2 and Supplemental Table 1 | Three of five EMC samples were positive. Two positives were already known. One of two previously untested tumors was positive. The pooled 4/6 requires another 1/1 from [Chang, Table 2](https://pubmed.ncbi.nlm.nih.gov/29104083/). Publisher access failed and the abstract lacks that row. Keep the combined estimate open. |
| [Løvf](https://pubmed.ncbi.nlm.nih.gov/23967081/), Table 1, Figure 1A and Table S1 | One EMC in [GSE43632](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE43632) matches the first-ranked EWSR1-NR4A3 example. The supplementary list separately assigns EWSR1-TEC a [chromosome 4 kinase identifier](https://rest.ensembl.org/lookup/id/ENSG00000135605?content-type=application/json). Historical TEC in [the fusion literature](https://pubmed.ncbi.nlm.nih.gov/15188455/) refers to the [chromosome 9 receptor](https://rest.ensembl.org/lookup/id/ENSG00000119508?content-type=application/json). Whether the extra entry affected any ranking remains unknown. |
| [Teramura](https://pubmed.ncbi.nlm.nih.gov/32825119/), sections 2.1–2.2, Figure 1 and Tables S1–S2 | Building on [the original label audit](../../2026-12-16-emc-systematic/additional/README.md), two of three original EMC labels contributed validated findings. Only one was the known EMC fusion. The other belongs to a revised round cell diagnosis. Across 55 patients, Table S1 gives median age 49 versus 48 in section 2.1. The positive subgroup median of 51 agrees. |

## Treatment and selection

[Lopes-Brás, sections 2.1–2.2.5, Figures 1–3 and Tables 1–6](https://pubmed.ncbi.nlm.nih.gov/36430703/) describes **one soft tissue EMC** with an EWSR1-NR4A3 fusion and PTEN and BCOR losses. The trial entries for the fusion and PTEN loss could overlap. Pazopanib was standard care regardless of profiling. Four lines end in progression. Overall survival of 18 months starts at targeted therapy. The partial responses in the text belong to other diagnoses.

Three mixed-cohort qualifications matter. Four bone cases leave 26 soft tissue cases among 30, consistent with 86.7% but the prose gives 27. The primary specimen treatment columns disagree with the narrative. Counting five paired CDKN2A/B losses separately could move 108 alterations to 113 and reproduce both 5/113 at 4.4% and 36/113 at 31.9%. The authors describe counting the pair together. The alternate count is a possible explanation only.

[Jacobs, section 3](https://pubmed.ncbi.nlm.nih.gov/33799327/) summarizes six partial responses in ten sunitinib cases and four in 22 evaluable pazopanib cases. The latter trial enrolled 26. The [cited review](https://pubmed.ncbi.nlm.nih.gov/32967265/) describes no responses in three TAF15 tumors on pazopanib. Zero among three remains possible even with appreciable activity. At a hypothetical independent 25% response probability the chance of zero is about 42%. Partner-specific progression medians require further verification. A prognostic difference could also contribute.

[Zheng, section 8 and Table 1](https://pubmed.ncbi.nlm.nih.gov/40563544/) discusses [pazopanib](https://clinicaltrials.gov/api/v2/studies/NCT02066285) and a hypothesis about [seclidemstat](https://clinicaltrials.gov/api/v2/studies/NCT03600649). The latter registry lists EMC and currently gives unknown status with active without recruitment as the last known status. Eligibility cannot establish enrollment or benefit.

## Reading the historical comparisons

* [Cerrone, EMC subsection, Figure 1 and references 167–169](https://pubmed.ncbi.nlm.nih.gov/24714847/) attributes variant translocations to interphase tests. [Sjögren, Table 3 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/) separates chromosome gains measured in tissue from the karyotypes reporting the translocations. The abstract and table give q32 for chromosome 7 where Results gives q23. Leave the band open. The [pulmonary comparison](https://pubmed.ncbi.nlm.nih.gov/23252871/) found EWSR1-CREB1 and explicitly reported negative tests for the named NR4A3 pairs.
* [Nishio, section 5, Table 1 and Figure 3](https://pubmed.ncbi.nlm.nih.gov/22567356/) correctly rounds 40/83 local recurrences and 35/76 metastases. The ten-year overall survival range is reproducible. Its disease-free range combines [14% event-free](https://pubmed.ncbi.nlm.nih.gov/11153986/) with [36% disease-free](https://pubmed.ncbi.nlm.nih.gov/12599237/). Check event definitions first. Tumor expression evidence leaves serum monitoring and clinical benefit unproven.
* [Flucke, sections 5.2 and 8, Tables 5, 6 and 9, Figure 13](https://pubmed.ncbi.nlm.nih.gov/34203801/) describes overlapping morphology. In the [cellular differential series](https://pubmed.ncbi.nlm.nih.gov/22569967/), four of five cellular EMC and three of nine myoepithelial carcinomas had EWSR1 rearrangements. All four evaluable cellular EMC had NR4A3 rearrangements. Keep those denominators separate.
* [Bridge, Table 3](https://pubmed.ncbi.nlm.nih.gov/18528664/) lists four partner chromosomes. RBP56 and TAF2N represent the same partner. Read alongside [the earlier alias check](../../2026-12-16-emc-tables/genes/README.md). Historical cytogenetic bands and modern gene locations need separate labels.

## Scope and replay

The [ledger](checks.csv) and [coverage record](coverage.csv) address attributable EMC findings and selected mixed comparisons. The [receipts](sources.json) identify the PMC XML versions, images, supplements, cited abstracts, other public comparisons and access failures. PubMed and Crossref links identified the ethics correction. The [Europe PMC searches](citations.csv) include self-links. The [selected citing passages](passages.csv) trace examples among tracked records with accessible text. A later [Discussion, reference 12](https://pubmed.ncbi.nlm.nih.gov/36338518/) gives roughly 10% missed in the mixed validation series. Ten of 81 is 12.35%. The original indicators do not establish ten expressed transcripts.

AI audit only. Human review Pending. The comparisons do not reanalyze sequence reads, establish new diagnoses from images, exhaust downstream citations or validate every assertion in the underlying references. No pooled patient count follows from overlapping series. The immediate priorities are Chang's full EMC row, an independently ascertained sensitivity denominator and the source for chromosome 7 band assignment.

Run `python -B check.py` for ledger and arithmetic checks or `python -B check.py ../raw` with the receipt files in that directory for source hashes, identifiers, citation links, tables and workbook counts. Image interpretation remains a separate visual check.
