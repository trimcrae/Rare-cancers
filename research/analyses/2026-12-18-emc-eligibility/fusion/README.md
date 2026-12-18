---
id: DOC-EMC-FUSION27-20261218
title: Which fusion calls in these diagnostic series belong to EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Distinguish the diagnostic fusion from additional calls, linked patients and unlabelled molecular candidates.
scope: Two mixed diagnostic series following packet 26.
audience: [maintainers, external reviewers]
---

# Which fusion calls in these diagnostic series belong to EMC?

[Haglund et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13809833/) show **one extraskeletal myxoid chondrosarcoma (EMC) with TFG::NR4A3** in their analysis of a prospective Swedish cohort. Figure 2a and [Supplementary Tables 1, 2, 4 and 5a](https://pmc-oa-opendata.s3.amazonaws.com/PMC13809833.1/GCC-65-e70200-s001.xlsx) connect case 44, the abbreviated diagnosis EMCS, the RNA call from three algorithms and the confirming DNA breakpoint. Of four additional database-listed calls in that tumor, two lacked genome support and two went unchecked. None establishes a second driver.

Treat case 44 as likely the same observation in [the earlier molecular series](https://doi.org/10.1158/1078-0432.26037472.v1) and [the related screening series](https://pmc.ncbi.nlm.nih.gov/articles/PMC11592761/). The latter spells the subtype “myxiod” for cases 44 and 107. Do not transfer findings between cases or infer a failed assay from an absent identifier.

**The multiple-fusion comparison changes populations.** Haglund cites [MacKeracher](https://pmc.ncbi.nlm.nih.gov/articles/PMC10800079/) for a canonical-driver subgroup. The pediatric count is 24/78 patient tissue samples with multiple calls. Including controls gives 30/85. Neither isolates the stated subgroup. This is the same use tracked in pediatric26-14. The separate classification citation agrees.

Matching Haglund's diagnostic pair names across sheets reproduces 28 cases and 350 additional calls, with caveats about the pair list in [checks 11–13](checks.csv). Four had direct confirmation, 14 complex events, 170 no support and **162 no genome review**. The paper's mixed-cohort normal-tissue figure also matches the false-positive flag count instead of the normal annotation. Neither issue overturns the EMC fusion.

[Siddaway et al.](https://www.nature.com/articles/s41591-025-03848-8#MOESM2) list EWSR1::NR4A3 in sample 2186, age 64. The subtype is blank. A separate myxoid chondrosarcoma entry has an IDH1 variant and no listed fusion. Keep both unresolved. The publisher returned subscription previews for both article and PDF, leaving the body, figures and citation context open. No EMC treatment effect follows from either series.

Under [amendment 3](../../2026-12-16-emc-systematic/protocol.md), recommend Tier 1 full AI review credit for the public EMC evidence in Haglund (online 25 November 2026) and provisional Tier 1 partial review for Siddaway (17 July 2025). Human adjudication pending. Reopen on a subtype key, accessible text, clarified case roster, correction or new linkage.

See [coverage](coverage.csv) and [source receipts](sources.json). Run `python check.py` offline or add the raw directory argument with openpyxl installed to verify hashes and replay workbook checks. File keys identify raw responses including the HTML returned for spdf. Reused packet 26 receipts record local checks.
