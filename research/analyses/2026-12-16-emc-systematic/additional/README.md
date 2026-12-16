---
id: DOC-EMC-SYSTEMATIC-ADDITIONAL-20261216
title: A radiotherapy comparison changes direction in a later paper
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test the treatment claim and verify possible EMC observations from the linked records.
scope: Twenty-four linked records, a missing PubMed record and focused full-report checks.
audience: [external reviewers, maintainers]
---

# A radiotherapy comparison changes direction in a later paper

[Gao et al., Discussion p. 8964](https://pmc-oa-opendata.s3.amazonaws.com/PMC6894367.1/PMC6894367.1.pdf) say Drilon and colleagues observed a lower incidence of distant metastasis among people receiving adjuvant radiotherapy. The sentence appears in a discussion supporting radiation after surgery. Reference 20 identifies [Drilon et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/). **The source's only reported comparison goes the other way.**

|Drilon Table 2, distant recurrence|Patients|Distant recurrences|Observed proportion|
|---|---:|---:|---:|
|Surgery alone|51|10|19.6%|
|Surgery with radiation|22|9|40.9%|
|Total|73|19|26.0%|

**Suggested correction.** Drilon et al. observed distant recurrence in 9 of 22 patients who had surgery with radiation and 10 of 51 who had surgery alone. Patients with more aggressive tumors may have been selected for radiation. The comparison cannot establish whether radiation helps or harms patients.

- The raw number of recurrences is lower in the smaller group. The proportion is higher. The treatment groups sum to the 73 treated with curative intent among 76 initially localized cases. The source describes higher observed risk in its Results, “Treatment Outcomes for Localized Disease.” Its Fisher exact P of 0.08 agrees with a two-sided calculation of 0.08123 using the four counts 9, 13, 10 and 41. Sum fixed-margin table probabilities at most as large as that of the observed table. This tests event counts without adjustment for time or treatment selection.
- A postoperative subgroup could differ. The source groups radiation before, during and after surgery. It gives no separate distant recurrence counts for adjuvant radiation alone. Reference 20 matches by author, title, PMID and sample size. Adjacent citations address different populations or endpoints. The discrepancy concerns the description of the source. It cannot resolve Gao's own survival analysis.
- [Gao's Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6894367/) include both EMC and skull-base tumors under myxoid chondrosarcoma, code 9231. Their Table 1 has 87 myxoid cases. No EMC-specific count follows from that label. Keep the secondary claim in scope independently.

## Two more ways to miscount patients

**An abstract missing from PubMed.** [Europe PMC](https://europepmc.org/article/MED/34700853) still serves the abstract for the [2021 report](https://doi.org/10.1016/j.ijrobp.2021.07.671) through its API. Searches by DOI and identifier returned matching text. PubMed returned an empty article set, a failed summary and no title or DOI search result. Crossref confirms the DOI and e179. No cause for the missing record or formal replacement was established.

The abstract reports 65 patients with pediatric skull-base chondrosarcoma. The four listed groups comprise 42 mixed hyaline and myxoid, 10 myxoid, four hyaline and four mesenchymal cases. These counts sum to 60. No group expressly identifies EMC. Results label both seven gross total resections and seven biopsies as 6% each. Each is 10.8% of 65. The publisher text was inaccessible, so retain the discrepancies at the indexed abstract level outside the EMC count.

A [later Massachusetts General Hospital report](https://pubmed.ncbi.nlm.nih.gov/39303998/) has overlapping authors, setting, ages and treatment periods. Its abstract describes 79 conventional and five mesenchymal tumors among all 84 patients. Overlap is plausible. Neither a patient match nor an EMC diagnosis follows. A separate [spine cohort](https://pubmed.ncbi.nlm.nih.gov/40204245/) also accounts for its nine chondrosarcomas as five conventional and four mesenchymal. Keep the original report pending histology and version checks.

**A human cohort behind a mouse-model title.** In [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7565474/), three human tumors originally carried the EMC label. The abbreviation eMCs in the abstract refers to mouse embryonic mesenchymal cells. [Supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7565474.1/cancers-12-02345-s001.zip), columns E, G and J, changes the interpretation. Case 6 has a final diagnosis of round cell sarcoma, unspecified. Case 23 has no listed fusion or final diagnosis. Case 53 retains the EMC label with EWS–NR4A3. Preserve all three original diagnoses with their subsequent status. A blank field cannot establish or overturn the diagnosis.

## Search and verification

The [screen](triage.csv) covers all 24 records marked read in the [metadata file](../metadata/linked.csv). We read titles and all 22 available abstracts. D means a different diagnosis appears likely and U means uncertain. The follow-up field records later findings. No exclusion is final. For example, the [stromal tumor mimic](https://pmc.ncbi.nlm.nih.gov/articles/PMC2395626/) had an initial myxoid chondrosarcoma label. Full evaluation of the remaining bodies is pending.

The [plan](plan.txt) records the extension after discovery. On 16 December 2026 the checks used public PubMed, Europe PMC, Crossref, OpenAlex and journal records. We checked the registry PDF and XML against Drilon's PMC manuscript XML. The publisher version of Drilon was inaccessible. PubMed and Crossref showed no linked correction in the fields checked for Gao, Drilon, the mixed cohort or the later skull-base article. Recheck versions, obtain the original meeting abstract and resolve subgroup labels before synthesis. No independent human review has occurred.

Run `python -B check.py` here to verify the [five checks](checks.csv), arithmetic and screen hashes. With the sibling metadata/raw and additional/raw caches, run `python -B check.py ../raw` to replay source checks. [Sources](sources.json) records URLs, search parameters, dates, input hashes and unsuccessful routes.
