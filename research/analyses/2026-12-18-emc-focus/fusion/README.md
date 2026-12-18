---
id: DOC-EMC-FUS31-20261218
title: How much follow-up supports a fusion-specific prognosis?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check a paired pathology observation and later prognostic use of fusion reports.
scope: One complete Japanese abstract and two partial AI reviews. Human adjudication pending.
audience: [external reviewers, maintainers]
---

# How much follow-up supports a fusion-specific prognosis?

[Hisaoka, Okamoto and Hashimoto, item 11, p. 136 right](https://doi.org/10.7888/juoeh.26.123) report a right thigh metastasis in the **fifth year after resection** of a right upper arm tumor. Both lesions yielded TAF2N-NOR1 by RT-PCR. [The same group](https://pubmed.ncbi.nlm.nih.gov/15262426/) identifies this as TAF15-NR4A3. The conventional primary and epithelioid metastasis differ in adhesion and staining. This is one patient. The report gives no survival time or drug outcome.

The [OpenAlex item](https://openalex.org/W429145496) matches title, authors, volume and page. The DOI identifies the proceedings. The complete item contains no citations or displays. J-STAGE lists no supplement. Check possible shared specimens with the [18-case series](https://pubmed.ncbi.nlm.nih.gov/11679947/) and [25 tumors](https://pubmed.ncbi.nlm.nih.gov/12748252/) against ages, sites and blocks before pooling. The former includes three TAF2N-CHN cases. None of these abstracts links a specific row to the man aged 74.

## Survival and response are separate questions

The [later intracranial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/) discusses relative pazopanib resistance and significantly lower five-year survival with TAF15 around references 36–37. Reference 36 accompanies the drug statement. Reference 37 accompanies a diagnostic sentence before the survival statement. The [CHRNA6 abstract](https://pubmed.ncbi.nlm.nih.gov/38447752/) and [LSM14A abstract](https://pubmed.ncbi.nlm.nih.gov/35932215/) cannot establish those comparative outcomes. The latter patient developed metastatic disease three years from diagnosis.

The LSM14A bibliography includes [Agaram, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/). If durations share an origin and deaths occurred at the listed months, the following are logical bounds on five-year vital status. They allow every patient last seen alive before month 60 to die before the landmark or survive past it. They are neither confidence intervals nor adjusted estimates.

| Group | Known alive at five years | Died earlier | Unknown | Possible survivors |
| --- | ---: | ---: | ---: | ---: |
| EWSR1 | 5 | 1 | 10 | 5–15 of 16 |
| TAF15 | 1 | 2 | 4 | 1–5 of 7 |

The death at 99 months contributes a five-year survivor. The bounds allow either ordering. Seek a specified survival analysis with a documented origin and censoring assumptions before repeating the significance claim. The [adult trial](https://pubmed.ncbi.nlm.nih.gov/31331701/) and [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) support investigation of a possible response difference. Three tumors without objective response cannot establish resistance in an individual patient.

Crossref update queries returned zero for all three DOIs. OpenAlex lists no retraction for the meeting item or LSM14A case. Wiley and HAL returned barriers. Reuse the access assessment in the precision assays review for CHRNA6. Obtain both full articles, appendices and in-text citations before settling source attribution. The gene spelling and later treatment discussion extend existing issues genes-16 and cranialaudit-28. No new confirmed reporting conflict follows.

Run `python check.py` with an optional raw directory to verify [receipts](sources.json) and rebuild the Table 1 comparison.
