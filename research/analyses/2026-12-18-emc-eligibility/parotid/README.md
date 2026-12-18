---
id: DOC-EMC-PAROTID27-20261218
title: How well can the parotid review identify EMC cases?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Audit patient attribution, clinical outcomes and evidence reuse.
scope: Two mixed reports under amendment 3. AI review only.
audience: [external reviewers, maintainers]
---

# Parotid sarcoma and possible source cases

18 December 2026 UTC. AI audit under amendment 3, evidence through 15 December 2026. Human review pending.

[Colizza et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9563272/) list **two EMC entries among 88**. This is a review, despite the inventory label Original. Their negative baseline nodal and metastatic lists and nonsurgical breakdown suggest both entries were coded N0 M0 and resected if the categories are exhaustive and mutually exclusive. They provide no EMC-specific stage T, outcome or comparative evidence for the extent of surgery. Require the case registry and pathology before linking reports or adding patients.

[The earlier case](https://pmc.ncbi.nlm.nih.gov/articles/PMC6933961/) has an explicit EMC diagnosis, partial surgery and no recurrence reported at 12 months. It cannot be securely matched. [Pradhan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7001708/) report no recurrence at 18 months after extensive surgery for low-grade myxoid chondrosarcoma. This separate full reading leaves eligibility unclear. Focal myxoid change in cartilage and site alone cannot establish EMC. Seek diagnostic revision or specific molecular evidence. The indexed abstract omits the number of months.

## Challenges and limits

- The pooled survival plot supports approximate landmark values. In Figure 3, reading the 60-month vertical against the 0.2 grid gives roughly .83, .67, .49 and .31. Allow about one percentage point for visual reading. No exact substitution is justified. Both textual series disagree for T3 by more than this tolerance. Plus marks may overlap. No censor or event histories were reconstructed.
- The surgical p value belongs to tumor-free survival in the detailed model description. No separate adjusted OS result is shown. Neither the pooled models nor two unnamed cases establish an EMC treatment rule.
- These checks extend stainsD-24–33 and 36 in the earlier denominators audit. Match by issue before synthesis. Rows 01–05 revisit 24–25 and 30, 06–07 revisit 26–28, 09 revisits 29, 12–15 revisit 31–33, and 20 revisits 36. Do not count these repetitions as independent discoveries. Rows 22–25 assess the uncertain case separately.
- Direct leads [11244372](https://pubmed.ncbi.nlm.nih.gov/11244372/) and [7802557](https://pubmed.ncbi.nlm.nih.gov/7802557/) are generic in available abstracts. [10862026](https://pubmed.ncbi.nlm.nih.gov/10862026/) includes myxoid histology with no separable EMC result in its abstract. Keep subtype and site open. The English-language restriction belongs to Colizza. [26552248](https://pubmed.ncbi.nlm.nih.gov/26552248/) and [37295983](https://pubmed.ncbi.nlm.nih.gov/37295983/) still need separate source review. No primary case link or historical pooled denominator was recovered from those leads.

Run `python check.py` or pass a directory of raw receipts named by manifest key. The manifest reuses matching public receipts from the stains audit and includes new original-source checks. The vor response was an HTML page. Images and full texts remain outside this packet.
