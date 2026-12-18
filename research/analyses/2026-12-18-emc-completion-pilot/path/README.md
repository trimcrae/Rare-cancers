---
id: DOC-EMC-BAYLOR-20261218
title: What supported the diagnosis after MRI suggested myxoma?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate the evidence supporting one EMC diagnosis from the power of individual negative tests.
scope: Baylor trainee symposium abstract 13 and seven retrieval gaps. AI review only.
audience: [external reviewers, maintainers]
---

# What supported the diagnosis after MRI suggested myxoma?

[El Zein and Dinarvand, 17 April 2025](https://cdn.bcm.edu/sites/default/files/training-symposium-2025-program-and-abstracts-final.pdf#page=30) report one woman whose MRI suggested intramuscular myxoma. The biopsy pattern and NR4A3 region rearrangement support EMC. The abstract supplies no fusion partner, treatment or follow-up. The six months refer to symptoms. The [twelfth poster listing](https://cdn.bcm.edu/sites/default/files/training-symposium-2025-program-and-abstracts-final.pdf#page=3) explicitly points to ID 13 on page 30.

The authors describe immunostains as effectively ruling out alternatives. This may describe their integrated assessment. The paper supplies no validation of that panel as an independent exclusion test. Some [metastatic melanomas](https://pubmed.ncbi.nlm.nih.gov/26448190/) lose both S100 and HMB45. [Skeletal myxoid tumors](https://pubmed.ncbi.nlm.nih.gov/9781944/) can resemble EMC microscopically. [Cryptic myxoid liposarcomas](https://pubmed.ncbi.nlm.nih.gov/42103615/) can show limited or absent S100. A [sequenced example](https://pmc.ncbi.nlm.nih.gov/articles/PMC10100227/) had negative DDIT3 FISH. None reproduces the entire Baylor workup with positive NR4A3 evidence. Keep the reported diagnosis and avoid generalizing the negative tests. No direct reporting conflict or standalone correction established.

The meeting abstract has no cited sources. [Checks](checks.csv) use independent comparisons at the level of the named results, primarily indexed abstracts. [Meis-Kindblom](https://pubmed.ncbi.nlm.nih.gov/10366145/) documents recurrence and metastasis with different denominators. The [imaging cohort](https://pubmed.ncbi.nlm.nih.gov/39256245/) supports lower limb predominance only here. The separate invasion discrepancy already has a prior audit (out32-03). A [thigh case](https://pubmed.ncbi.nlm.nih.gov/27832806/) also reported Ki-67 of 10% but concerned a man with a right-sided tumor. No patient linkage established. Author searches in Europe PMC and OpenAlex returned no matching update or accompanying report (notice and bcmnotice). Unindexed notices remain possible. Reopen with original slides, probe scoring, an expanded report or a notice. Human review pending.

## Access gaps

The [source receipts](sources.json) group five inaccessible journal items by suffix. Journal HTML and PDF routes returned 403. ScienceDirect and Elsevier API requests yielded no response. OpenAlex supplied no abstract or repository full text. Bronze labels for the first two do not establish retrieval.

- 0, [Suemitsu 88](https://doi.org/10.1016/j.labinv.2024.102311). All five listed names appear in the [journal article](https://pubmed.ncbi.nlm.nih.gov/40828003/). Compare patients and survival definitions before linking.
- 1, [Mikula 66](https://doi.org/10.1016/j.labinv.2024.102289). Retrieve scoring and controls.
- 2, [Pelkey 66](https://doi.org/10.1016/j.labinv.2025.104344). Distinct byline from 88. Check cohort overlap before combining.
- 3, [Salim S106](https://doi.org/10.1016/s0031-3025%2816%2932898-7) and 4, [Intarawichian S56–57](https://doi.org/10.1097/01.pat.0000454293.69040.ce). Obtain the Pathology supplement pages to verify diagnoses and outcomes.

The 1998 Nice IAP presentation remains a [Wang reference 11](https://doi.org/10.1186/s13000-022-01222-7) lead. The Chhieng citation requires Modern Pathology 11, p 8A. Targeted Europe PMC and OpenAlex searches failed to identify either original. Do not substitute related series. No eligibility decision or clinical test for these seven records.

Run `python check.py` offline or supply the raw directory for hash and PDF verification with PyMuPDF.
