---
id: DOC-EMC-ERIBULIN-FOOT-20261217
title: Does the report of three lung nodules belong in the EMC review?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check a new candidate, a derived number and downstream use.
scope: The diagnosis is unresolved. Includes the separate Korean retrieval lead.
audience: [external reviewers, maintainers]
---

# Does the report of three lung nodules belong in the EMC review?

**Keep this patient out of confirmed EMC outcomes.** The [lung report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7709054/) calls the shoulder primary “extraskeletal mucinous chondrosarcoma”. [Reference 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC5288621/) describes a separate mesenchymal case. The reference cannot establish the current patient's subtype. Neither spelling similarity nor an acronym can settle this. Seven lung nodules were removed in an earlier episode. The three subsequent lung nodules were treated together. Four years of narrative follow-up and an episode of grade two pneumonitis are described. A measured response for each nodule remains unknown.

**The planning arithmetic can be checked even while the diagnosis remains open.** Page 2 of the [public PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7709054.1/PMC7709054.1.pdf) defines homogeneity as the dose range divided by the mean. This gives (57.5 − 47.3) / 54.0 = 0.189 and (87.2 − 52.3) / 65.6 = 0.532. The two published values are 1.21 and 1.66. Dividing maximum by minimum instead gives approximately 1.216 and 1.667. Truncating those ratios reproduces both printed values. Unprinted fractions of a centigray could also yield both with rounding. If all underlying doses had to be whole centigrays and rounding were half-up, 87.15 / 52.34 still exceeds the upper cutoff of 1.665. The graph axis does not establish precision. A separate AI calculation confirmed these alternatives. Both formulas preserve the ordering. Neither identifies the calculation used by the investigators. Only one plan was used. [Reference 9](https://pubmed.ncbi.nlm.nih.gov/9112473/) concerns a separate measure of conformity.

**A later [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10416357/) repeats the label and follow-up in Table 2.** Its local control field is NS. The [lung case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9839273/) reference 16 mentions the single center of radiation delivery and the [prostate study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8222240/) uses a grouped citation in the introduction. No repeat of the planning figures identified in those passages. The other two citing leads in [the receipts](sources.json) require passage checks. No update was returned by the specific Crossref queries for the lung case, the bone review and the Korean report.

**Separate retrieval issue.** The [2007 Korean abstract](https://synapse.koreamed.org/articles/1004423) explicitly names EMC. The Synapse PDF links returned 403 and the journal routes returned 503. KoreaScience and KCI query pages supplied no usable replacement. The sole overlapping citation identified in OpenCitations, OpenAlex and Semantic Scholar is a [foot MRI review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6546775/). Its reference 33 appears under another disease. Seek an open journal issue scan for volume 56, page 585 and verify the nonspecific differential at references 13 and 15.

[Checks](checks.csv) · [Partial coverage](coverage.csv). Run `python -B check.py` with an optional external source directory. Seek a public pathology description, the underlying plan calculations and both remaining citing passages. Keep all potential errors in this lung report outside confirmed EMC counts.
