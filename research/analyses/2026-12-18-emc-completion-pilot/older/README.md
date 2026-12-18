---
id: DOC-EMC-CLAVICLE-20261218
title: What did the clavicle report establish?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the diagnostic evidence, surgical outcome and source attributions.
scope: Partial AI review of one case and its secondary statements, plus three access gaps.
audience: [external reviewers, maintainers]
---

# What did the clavicle report establish?

[Nakazora et al., Oncology Reports 16, 115–118 (2006)](https://www.spandidos-publications.com/10.3892/or.16.1.115/download) report a positive EWS-CHN/TEC transcript in a mass attached to the right clavicle of a 48-year-old man. Thirty-six months after wide resection, he had full painless shoulder movement, mild cosmetic concerns and no clinical local recurrence. Distant disease status at this visit was unspecified. The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/16786132/) agrees on the patient, imaging and diagnostic difficulty.

**Two discrepancies in the case description** warrant preserving the underlying uncertainty.

- Page 116 reports vimentin and S-100 positivity. Page 117 says only S-100 was positive. The authors may have discounted a nonspecific stain. They give no explicit restriction or evidence of different samples. Retain S-100 positivity, flag vimentin and request the stain record before coding it definitively. The molecular evidence remains unchanged.
- Page 115 ends with “peritoneum” where the abstract and conclusion point to periosteum. The reported adherence and lack of marrow disease support a surface location but cannot settle the tissue of origin. Describe a suspected periosteal primary. Figure 4C also leaves the postcontrast sequence open to two readings.

**Two bibliography corrections** assist retrieval. Ref 2 should point to [Tsuneyoshi et al., 439–447, fourth author Shinohara](https://doi.org/10.1111/j.1440-1827.1981.tb01387.x). Its [14 of 603](https://pubmed.ncbi.nlm.nih.gov/7270148/) refers to soft tissue sarcomas. Ref 11 lists Hermann where [the indexed byline](https://pubmed.ncbi.nlm.nih.gov/10537274/) gives Aman (Åman). Neither changes the molecular diagnosis.

## Scope and reopening

The [checks](checks.csv) trace all 12 references. The [Oliveira original](https://www.nature.com/articles/3880161.pdf) distinguishes mediastinal metastasis from a knee primary and provides staining denominators. Its ref 46a independently confirms the Chhieng 1998 citation, without supplying the original abstract. Indexed abstracts support the relevant comparisons for refs 2–4, 6–7 and 10–12. Ref 1 has bibliographic support only. Recover full historical texts, the [fourth edition chapter](https://books.google.com/books?vid=ISBN0323012000&pg=PA1368) and [Dei Tos et al.](https://doi.org/10.1097/00022744-199706000-00001) before closing secondary claims. The book page yielded catalogue material and the journal request returned 402.

[Later response data](https://pubmed.ncbi.nlm.nih.gov/24345066/) and [radiotherapy findings](https://pubmed.ncbi.nlm.nih.gov/33308312/) limit the historical treatment generalization. The prior reader check or31-28 traced [a subsequent surgical discussion](https://doi.org/10.5035/nishiseisai.57.611) to this report. No attribution of the disputed stains follows from that use. An author search returned one indexed case. Related clavicular titles in the citation list require passage and identity checks before linkage. Crossref returned zero linked updates and the publisher page indicated no correction. Other notices could be missing. No standalone practice change or correction paper warranted. Human adjudication pending.

The publisher PDF requests for the [RBP56](https://doi.org/10.1038/sj.onc.1203155), [hTAFII68](https://doi.org/10.1038/sj.onc.1203156) and [maxillary sinus](https://doi.org/10.1017/s0022215100117001) papers returned HTML only. No repository copy was identified by OpenAlex. Retrieve the complete reports and figures before assessing findings or overlap.

[Receipts](sources.json) identify original pages and indexed comparators. Run `python check.py` offline, optionally with the raw directory and PyMuPDF.
