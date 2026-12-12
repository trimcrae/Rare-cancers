---
id: DOC-EMC-LUNG-OSTEO-DESIGN
title: Independent osteosarcoma analysis design
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Record sample selection, contrasts and the timing of decisions.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Independent challenge, 12 December 2026

Local decision record written before opening the expression matrix. This is an exploratory holdout analysis after seeing the EMC pilot. It has no external preregistration.

**Question.** In a separate human sarcoma, does sampling a lung metastasis align with the published EMC RNA directions when the comparison is restricted to patients whose primary disease also led to lung metastasis? Does a similar difference already exist in primaries with versus without reported lung spread? A comparable shift without the organ change would weaken the case for sampling location. Neither comparison can isolate organ from tumor evolution or treatment.

**Source and stopping rule.** Freeze GEO GSE220538 based on the study description of 10 lung metastases, 14 primaries associated with lung metastasis, 14 other primaries and 4 matched pairs, one public RNA abundance matrix, single human diagnosis. Include all eligible specimens. Authenticate groups from primary metadata and report any mismatch. Use within-patient contrasts only if pairing can be verified. Stop after this study regardless of direction. A reverse or null main contrast or only surfactant signal argues against generalizing the broader finding. The study does not test treatment response or EMC. It does not close the parent review of public EMC evidence.

**Analysis.** Rank each gene over all 38 samples with average tie ranks divided by 38, then subtract the negative mean from the positive mean within a panel. Use exact unique gene symbols or matching Ensembl IDs and all feasible mappings, no ad hoc synonyms. Primary contrast is lung against primaries associated with lung spread, using all pairwise superiority fractions with half credit for ties, plus matched checks. Also compare primary groups and lung versus all primaries. Report the broad list, broad without four surfactant genes, four surfactants alone, vascular and response-versus-progression lists. No fitting, gene selection, or formal significance testing.

## Dated addition before inspecting panel values, 12 December 2026

At the lead's request add all ten Figure 2C genes as a positive-only panel. Use the parent analysis's precomputed Ensembl mappings, plus its lung-peak exclusion as a separate secondary analysis. The original study's methods and matrix clarify that the 28 nonlung specimens include local recurrences, so label these local tumors. Aggregate per person by the median of same-group scores as a sensitivity to repeated samples, compare the four verified within-person matches, repeat the analysis excluding the person with a site-annotation conflict, and check local tumors excluding those marked as recurrences. Keep every specimen in the primary analysis.

## Post-result challenge, 12 December 2026

After observing complete separation on the broad panel, check whether arbitrary panels also appear site-associated in this dataset. Use 1,000 random panels preserving the number of genes and signs in each of 5 by 4 bins of pooled mean log1p(TPM) and detection rate. Exclude all trial genes from the background. Separately shuffle the fold signs among the same genes in signed panels, preserving the sign counts and gene correlations. Report the fraction matching or exceeding the observed lung versus local M specimen result, ties included. These are descriptive stress tests. They do not represent randomization of disease, account for the initial trial selection or yield confirmatory p-values.
