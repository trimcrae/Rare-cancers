---
id: DOC-EMC-LUNG-CULTURES
title: Lung and vascular genes in two EMC cultures
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Check which parts of the signatures appear in cultured EMC material.
scope: Two public culture records with distinct fusion partners and different measurement methods.
audience: [external reviewers, maintainers]
---

# Which parts of the lung signal are visible in EMC cultures?

Exploratory archive analysis, 12 December 2026. Two cultures with different gene fusions give a check on whether a signal can appear outside a lung biopsy. Neither culture comes with a linked pazopanib outcome here.

**The four surfactant genes do not form a convincing group in either culture.** In Zurich, SFTPA2 had one assigned count. SFTPA1, SFTPB and SFTPC had zero. In Mayo, SFTPA1, SFTPA2 and SFTPC were each detectable in only one technical run, with at most four estimated fragments per gene. The exception was **SFTPB**. Both Mayo runs showed low signal (0.91 and 1.13 estimated counts per million). A second analysis of the same reads found some coverage in both runs in 8 of 13 nonoverlapping exonic regions. That makes a single misplaced alignment a less compelling explanation. Mapping ambiguity, carryover, contamination and RNA from other cells remain possible. AGER, another lung-associated gene, cleared 1 count per million in both cultures.

**Part of the vascular pattern is compatible with expression in culture.** Of the 52 genes in [trial supplement table 2-4](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf), 24 met a descriptive threshold of 1 count per million in both sources, requiring both Mayo runs separately. All 24 also had positive Mayo recount3 coverage in both runs. The number depends on the cutoff.

| Minimum within each source | 0.1 | 1 | 5 | 10 |
|---|---:|---:|---:|---:|
| Genes out of 52 passing in both cultures | 35 | 24 | 15 | 11 |

VEGFA, VEGFC and a gene from table 2-7, NOTCH3, all cleared 5. Among additional receptors, PDGFRA, PDGFRB and FGFR1 cleared 10, while KDR stayed below 0.1 in both sources. RNA alone cannot establish the presence or activity of a protein, dependence on it or treatment sensitivity. These observations argue for separating the vascular genes from the surfactants when asking what biopsy location might explain. They cannot identify the cell producing RNA in a patient or show that the original response comparison was confounded.

## Evidence and gaps

- **Mayo V1-34** is a [cultured specimen](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2113301) with [EWSR1::NR4A3 calls](https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2113nnn/GSM2113301/suppl/GSM2113301_V1-34.In-Frame_Fusions.txt.gz). [SRR3380704 and SRR3380705](https://trace.ncbi.nlm.nih.gov/Traces/sra-db-be/runinfo?acc=SRX1703825) are two runs of one sample. [refine.bio](https://api.refine.bio/v1/computed_files/2790460/) provides estimated fragment counts. [recount3](https://duffel.rail.bio/recount3/human/data_sources/sra/gene_sums/67/SRP073267/sra.gene_sums.SRP073267.G026.gz) provides summed base coverage on the same reads. The two methods share the specimen and are only a technical check. Prior care and culture purity are unknown.
- **Zurich USZ22-EMC2** has TAF15::NR4A3 evidence in the [model paper, Figure 4D](https://pmc.ncbi.nlm.nih.gov/articles/PMC9813045/#Fig4). [GSM6883080](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6883080) records an untreated culture with a unique USZ-22_EMC2 label in the [GSE221532 matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE221nnn/GSE221532/suppl/GSE221532_201222_raw_counts.tsv.gz). The [crosswalk](https://github.com/trimcrae/Rare-cancers/blob/4171289930d4a13335bed6a0edf9d8b71260ac73/research/autonomy/fresh-discovery-2026-10-05-round9/rna_processing/gse221532_control_identity_bridge/ALL10-CONDITION-CROSSWALK.json) agrees. Other columns include a duplicate label. The fusion was not called anew in these reads. The low NR4A3 count (33) cannot verify sample identity.
- A GEO and SRA search for the disease and Zurich and NCC model names yielded no additional verified culture profile here. [USZ-23_EMC3](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9037837) remains outside this analysis pending [independent fusion authentication](https://github.com/trimcrae/Rare-cancers/commit/26d7d78deb0ded2914fee029fe6b64c200960455). I could not establish eligible public RNA for USZ20-EMC1 or NCC-EMC1-C1. We excluded [SAMD00005690](https://www.ebi.ac.uk/biosamples/samples/SAMD00005690) because its identity is disputed. No measurements from it enter any result. We also excluded engineered models, whole tumors and DNA sequencing from the culture analysis. Poorly indexed or author-held profiles could be missing.
- The two sources use different preparation and quantification methods. Culture can change gene expression or select a subpopulation. Neither is a purified single-cell measurement. No between-model fold changes, clinical comparisons, significance tests or inference about fusion subgroups are justified. A zero may reflect insufficient sensitivity.

## Reproduce

Run `python cultures.py` with Python 3.12, `rdata==1.1.0` and its dependencies, with the pilot's `inputs/` folder beside `models/`. An optional path argument caches public downloads outside the output folder. Source URLs and checksums are in the script. The tool verifies accession labels, sample relationships and static file digests. No source matrix is redistributed.

- `cultures.csv` shows per-gene values for the union of all three published lists from the pilot, with additional context genes. Group labels indicate membership only. Directions of the trial contrasts are unused. GENCODE 26 exact unique gene names on primary chromosomes link Mayo to version-stripped Ensembl IDs for refine.bio. Zurich uses exact source symbols. Blank cells indicate missing or ambiguous matches. Counts per million divide each gene's assigned count by the sum of all assigned counts for its own sample or run, then multiply by one million. The pooled Mayo column sums both numerators and both denominators first.
- `summary.csv` counts genes reaching each illustrative threshold separately within each source, using unrounded values and requiring **each** Mayo run to pass. No cutoff was prespecified or validated. Trace values are fragile.
- `sftpb_regions.csv` is a follow-up prompted by SFTPB. It combines overlapping annotated exons of the same gene before counting regions with any coverage per run. This check does not identify a complete transcript, splice event or protein.
