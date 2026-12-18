---
id: DOC-EMC-TRIALDATA-HISTOLOGY-20261218
title: What can the archived EMC tumor records verify?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check sample attribution, fusion labels and the limits of diagnostic evidence.
scope: Four partial Tier 2 AI reviews. No human adjudication.
audience: [external reviewers, maintainers]
---

# What can the archived EMC tumor records verify?

**Keep the chromosome issue in the archive ledger.** The [1999 paper](https://pubmed.ncbi.nlm.nih.gov/10537274/) reports two EMC tumors. [AJ245932.1](https://www.ncbi.nlm.nih.gov/nuccore/AJ245932.1) identifies one. Its segment chromosome labels appear reversed relative to [TAF15](https://www.ncbi.nlm.nih.gov/gene/8148) and [NR4A3](https://www.ncbi.nlm.nih.gov/gene/8013). Both entire segments match the reported partner order, even allowing ambiguous placement of four shared bases. This supports the paper's local fusion identity. Exclude hist33-10 from counts of paper errors. The repository's [prior mapping](../../../modalities/nr4a3-deposited-junctions.json) survives.

**NOR1 has multiple meanings.** In the [2004 abstract](https://pubmed.ncbi.nlm.nih.gov/15188455/) CHN indicates NR4A3. The PubMed substance list includes [OSCP1](https://www.ncbi.nlm.nih.gov/gene/127700), which shares the alias. The same authors' [AY532911.1](https://www.ncbi.nlm.nih.gov/nuccore/AY532911.1) supports TFG and NR4A3. Its linkage is provisional and historical exon numbering may omit a noncoding exon. Neither index labels nor deposit notes establish an article error. Both original papers qualify for research review on explicit human observations. Obtain the articles, confirm accession and case links, and check all clinical and functional claims before closure.

**Separate the controls and mimics.** [Wang](https://pmc.ncbi.nlm.nih.gov/articles/PMC3235801/) includes two controls. Its negative validation group and mesenchymal extension supply no EMC performance estimate. The [archived index](https://web.archive.org/web/20221125222619/http://cbio.mskcc.org/public/sarcoma_array_data/) separates two projects. The child page and workbooks remain missing. [Case 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5006943/) was reclassified. [Kohashi](https://pubmed.ncbi.nlm.nih.gov/18580682/) does not list target names in the abstract. [TAF1](https://www.ncbi.nlm.nih.gov/gene/6872) and TAF15 have distinct legacy names. Recover the probe inventory and Kohashi full text before extending conclusions. Preserve the prior [case and citation checks](../../2026-12-18-emc-eligibility/mimics/checks.csv) and [label issue](../../2026-12-18-emc-antigens/lineages/checks.csv) once. No treatment or prognostic conclusion follows.

No correction relation found in the four PubMed XML records checked on 18 December. Publisher coverage remains incomplete. Receipt pmid denotes the question being tested, including external comparators and failed requests. Status zero indicates retrieval failure. Run `python check.py` for internal checks or pass the raw directory for source replay. No broad discovery or clinical promotion.
