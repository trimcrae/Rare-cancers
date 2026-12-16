---
id: DOC-EMC-GEIS32-SFT-CHECK-20261216
title: Can reports from the other cancer groups explain what clinical benefit meant?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Look for corroboration of symptom assessment in linked trial reports.
scope: GEIS-32 study abstracts and publicly accessible solitary fibrous tumour analyses.
audience: [external reviewers, maintainers]
---

# Did the other groups clarify symptom assessment?

**No symptom results for EMC were recovered from these reports.** The [registry](https://clinicaltrials.gov/study/NCT02066285) includes improvement of symptoms in the definition of clinical benefit. The [2017 EMC abstract](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) prints a scan-based shorthand and gives 65%. Shorthand could omit a criterion that investigators still applied. A genuinely different endpoint would also explain the language.

If 65% is a simple proportion of the 20 assessable participants, 13 qualified. One partial response plus 12 stable cases would fit. So would 13 stable cases without the partial response if it needed to last six months and did not. These are examples, without evidence of that response's actual duration. Among denominators up to 24, 11/17 and 15/23 also round to 65%, but the abstract does not support either as the intended calculation. None of this arithmetic establishes individual symptom changes.

## Check the shared trial identifier

- The [malignant and dedifferentiated](https://pubmed.ncbi.nlm.nih.gov/30578023/) and [typical](https://pubmed.ncbi.nlm.nih.gov/32066540/) solitary fibrous tumour reports share the trial registration. Their abstracts require at least a month of treatment and a radiological assessment for the primary response analysis using Choi criteria. The [EMC report](https://pubmed.ncbi.nlm.nih.gov/31331701/) uses RECIST. Do not import the other groups' inclusion rules into the EMC calculation.
- The [2017](https://doi.org/10.1200/jco.2017.35.15_suppl.11003) and [2019](https://doi.org/10.1200/jco.2019.37.15_suppl.11038) conference abstracts for those groups do not describe symptom improvement. Three later full articles about [p53](https://pmc.ncbi.nlm.nih.gov/articles/PMC9364178/), [inflammatory measures](https://pmc.ncbi.nlm.nih.gov/articles/PMC9454647/) and [ISG15](https://pmc.ncbi.nlm.nih.gov/articles/PMC9304060/) reuse solitary fibrous tumour data. The searchable article bodies did not supply the missing endpoint. Neither did the [SIGNIOS abstract](https://pubmed.ncbi.nlm.nih.gov/41537707/), which names the solitary fibrous tumour group. None contributes new EMC patients.

## Coverage and limits

[Plan](plan.txt) · [Searches and hashes](sources.json). A PubMed search for GEIS-32 or NCT02066285 yielded eight records. Searches by title and author in PubMed, OpenAlex and Crossref supplemented the identifier search. Six Crossref abstracts in the latter search named this trial. These sets overlap. The [repository record](https://hdl.handle.net/20.500.12466/4705) labelled the typical tumour PDF restricted despite an open-access catalogue flag. The two journal reports' full texts and original supplements remain unverified. A DataCite search for the registration found no entries. No conclusion about unpublished measurements follows.

Run `python -B check.py` for arithmetic or add the directory of snapshots named by successful source keys to check the hashes, trial links and text search. Searches included clinical benefit, CBR, symptoms, quality of life and patient-reported terminology. A negative keyword check cannot exclude other wording. AI checks await human review. The decisive evidence would be the original EMC benefit calculation showing how many were evaluated for symptoms and how many improved.
