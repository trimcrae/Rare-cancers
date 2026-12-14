---
id: DOC-EMC-SALEH-FOLLOWUP
title: What can 70 months and 14 years tell us about the same ten patients?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate follow-up since diagnosis from survival after metastases and test the effect of missing person-level links.
scope: Saleh 1992, its archived abstract and two clinical accounts that cite it.
audience: [external reviewers, maintainers]
---

# What can 70 months and 14 years tell us about the same ten patients?

**The reports can agree even if the time when half the patients have died differs by years.** In this series of ten people with extraskeletal myxoid chondrosarcoma (EMC), the observed follow-up times alone cannot tell us how long patients lived after lung metastases were detected.

## What can be linked

The [November 2022 journal capture](https://web.archive.org/web/20221112140510id_/https://acsjournals.onlinelibrary.wiley.com/doi/10.1002/1097-0142%2819921215%2970%3A12%3C2827%3A%3AAID-CNCR2820701217%3E3.0.CO%3B2-V) and [PubMed](https://pubmed.ncbi.nlm.nih.gov/1451062/) agree on all ten outcomes. Both give the abstract. Saleh et al. report typical histology, without patient-specific molecular confirmation in the abstract. Nine developed lung metastases. Three had spread outside the chest. One had no known metastases. Four people with spread and the person without known spread had local recurrence.

- Seven died of tumor at 4, 5, 8, 10, 15, 16 and 17 years. Three were alive with metastases at 13, 14 and 16 years. Assuming the same people and cutoff throughout, the only person without known spread had to be among the deaths. **Six of the nine with pulmonary involvement had died by last contact.** Timing differs across people. This fraction does not give the risk of dying by a specified time after spread. The stated minimum ten years of follow-up cannot mean ten observed years for every patient given the earlier deaths.
- [McGrory et al., 2001, Discussion, reference 6](https://web.archive.org/web/20231205072048/https://journals.lww.com/clinorthop/fulltext/2001/01000/extraskeletal_myxoid_chondrosarcoma.25.aspx) report nine initially localized cases. Eight later developed metastases, of whom six died and two were alive with disease. Under the same assumptions the remaining person outside the initially localized nine was alive with metastases at last contact. Neither where disease was first detected nor which living follow-up time belongs to that person can be established by subtraction.
- McGrory describes a **mean of approximately 70 months** after metastasis in Saleh. The method and inclusion of people still alive are unclear. [Mitchell et al., 2011, Discussion, reference 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC3177793/) describe survival **up to 14 years after lung spread**. The 14-year survivor listed in the abstract cannot safely be equated with this observation. Someone followed longer from diagnosis could have had 14 years since lung spread. No measured lung response, treatment sequence or growth rate can be assigned from these times.

## A test of what the numbers leave open

Suppose the printed times are exact, the clock starts at diagnosis, all first metastases include lung, and the nonlocalized patient has metastases at diagnosis. Further require exactly 70 months on average for both the six deaths with metastases and the nine observed intervals including three unfinished ones. Fix the longest observed interval after lung spread at exactly 14 years. These are deliberately strong assumptions. They test compatibility and cannot establish the method behind the published numbers.

In [three invented examples](check.py) the four-year death is the one without spread. The other nine histories fit all those conditions. The estimated Kaplan–Meier medians from spread are **48, 78 and 54 months** respectively. In the first two examples the longest follow-up after spread belongs to a person still alive. In the third it belongs to a person who died. These examples give neither bounds nor corrected estimates. An arithmetic mean that includes follow-up cut short while people are alive does not estimate average lifetime without additional assumptions.

## Coverage and next step

[Search record](sources.json) · [Starting question](plan.txt). The journal archive matches the Internet Archive digest. The [digitized issue](https://archive.org/details/sim_cancer_1992-12-15_70_12/page/2827/mode/1up) restricts article pages and full text. Wiley access failed. Crossref, Europe PMC, Semantic Scholar, OpenAlex, OpenAIRE, Figshare and DataCite checks did not reveal an accessible complete copy or linked patient data. Institutional and CORE access failed. Crossmark status was unavailable. The original patient table and methods remain unverified. Seek pp. 2827–2830 for first metastasis dates, first lung dates, other sites, censoring and treatment before assigning either duration. No comparison group or pooled prognosis is justified.

Run `python -B check.py` offline. Add a directory of cached responses under their receipt keys for hash, archive and source checks with lxml. The journal capture was saved as returned, including gzip compression. Earlier cached full texts were rechecked. The analysis is AI-assisted and awaits independent human verification.
