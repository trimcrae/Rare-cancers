---
id: DOC-EMC-LINKAGE-20261213
title: Outcome linkage in DFSP and tissue source in GEIS-32
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Determine whether published records resolve two missing data links.
scope: Secondary analysis of the DFSP pazopanib trial and public GEIS-32 records.
audience: [external reviewers, collaborators]
---

# Neither missing link was verified

**DFSP.** The [2018 ASCO abstract](https://doi.org/10.1200/JCO.2018.36.15_suppl.11557) identifies NCT01059656 and gives 5/23 responses on the primary endpoint and 7/23 as best response. The [later paper](https://pubmed.ncbi.nlm.nih.gov/32956651/) reports the same trial. The abstract also describes serial sampling and a soluble VEGFR2 association in plasma. Neither supplies the missing link from [GSE150787](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE150787) baseline codes to outcomes in the abstracts reviewed. The plasma measurement cannot stand in for tumor RNA.

If all 20 GEO baseline participants belong to these 23, at most three responders are outside the deposit. This permits **2–5 primary responses or 4–7 best responses** among the 20. All baseline scores are distinct. At each possible count, the highest or lowest scores could belong to responders. The fraction of responder versus nonresponder pairs with the responder scoring higher can therefore reach either 0 or 1. These are logical limits. No response labels were inferred. Run `python bounds.py ../../2026-12-12-emc-lung/dfsp/baseline.csv` to check the calculation.

[ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01059656) and [the French protocol](https://www.clinicaltrialsregister.eu/ctr-search/trial/2009-014096-46/FR) share sponsor code P090402. Neither registry gave individual results. BioProject, DataCite, BioStudies and French publication searches supplied no key. The [Saint-Louis series](https://pmc.ncbi.nlm.nih.gov/articles/PMC8124845/) includes four people who received pazopanib but supplies no verified GEO links. Shared institutions or dates cannot establish overlap. The [French abstract](https://doi.org/10.1016/j.annder.2018.09.148) was accessible only as metadata. Full text of the primary paper remains pending. The journal and [HAL](https://amu.hal.science/hal-03623658v1) returned access errors. [OpenAlex](https://openalex.org/W3087190874) lists a copy requiring an API key.

**EMC.** [ISTEX](https://api.istex.fr/document/DAA2FE9025AA5E1AA19C9CC8DC2466C7FE4C64A6) indexes the original GEIS-32 report as closed access. Additional Spanish, Italian and French searches did not verify a specimen roster. The [Italian trial record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/IT) specifies primary tumor for EMC protein assays. It does not identify the sequenced RNA specimens or when they were obtained. A check of the actual specimens remains necessary.

[Selected retrieval records](sources.json) include exact URLs, response hashes and access limits. Coverage is incomplete. These gaps provide no evidence for or against a treatment effect.
