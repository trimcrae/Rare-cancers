---
id: DOC-EMC-COMBINATION-ADDITIONS-20261216
title: Which candidates entered the queue?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Preserve linked reports and versions without converting search hits into eligibility.
scope: Citation and context lookups for this packet through the original cutoff.
audience: [external reviewers, maintainers]
---

# Which candidates entered the queue?

[Discovery returns](discovery.csv) contain 157 lookups for 156 distinct keys. Reconciliation against 3,036 previous keys adds [78 candidates](records.csv). These include contextual controls and non-EMC literature cited by the target reports. No initial inclusion follows. The dated cutoff remains 15 December 2026. None of the added records had a known release after that cutoff. Check publication dates and eligibility at full reading.

The PubMed files pm, pm2 and pm3 cover named comparisons, related surgical cohorts and additional reference and forward links. The external archive also uses courses/meta0 for [the Drilon links](../courses/passages.csv), doublet/pm for [the combination trial and citing records](../doublet/passages.csv), and masslung/lip3 for the [Nayel report](https://www.semanticscholar.org/paper/a1a1e8c54f8622b7c6eacb5b7c78c39997bc1efa). The mx files resolve [reconstruction or hip report references](../maxgraft/passages.csv). Other files trace [the pulmonary case](../masslung/passages.csv). Retain [F1000 version 1](https://doi.org/10.12688/f1000research.24808.1) as a version linked to [version 2](https://pubmed.ncbi.nlm.nih.gov/33796273/). Do not pool the two. Likewise, link the [IMMUNOSARC abstract](https://doi.org/10.1200/JCO.2018.36.15_suppl.11515) to the later phase Ib report. Do not count it again. The basket trial in [the regression dossier](../regress/README.md) remains a possible context only.

See [receipts](sources.json) and each section's source log. Run `python -B check.py` or `python -B check.py DIRECTORY` using the section raw directory with sibling archives. Next pair all new candidates, including those already checked for a selected claim. Resolve publication and study overlap independently of identifier matching.
