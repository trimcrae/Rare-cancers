---
id: DOC-EMC-SYSTEMATIC-DOWNSTREAM
title: Where the Italian chemotherapy estimates and patient counts went
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Trace the use of one survival result and check other clinical statements found along the way.
scope: Issue-driven forward tracing of the 2013 anthracycline series through 15 December 2026.
audience: [maintainers, external reviewers]
---

# What readers can use from the Italian series

**Shelve the standalone paper on citation spread. Keep these checks for the wider review.** One already known article repeats the six-month percentage. The new checks uncovered more useful distinctions about **which diagnosis, molecular test and patient group a result describes**. Follow-up observations are exploratory. This is an AI extraction awaiting independent human review.

## A table that changes the meaning of the tests

[Balanzá et al., 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5011171/#tbl0020) combine their own lung case with a review. In Table 4 the caption says ETV6-NTK3, while the column header and accompanying discussion specify EWSR1-NR4A3. Both the archived typeset PDF and XML show this conflict. The caption applies to the whole table. Only the row tied to the Italian report was re-extracted here.

The Stacchiotti row puts **11 of 11** under the two-gene heading. [The original report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/), Methods and Results under Pathology and molecular analysis, describes separate tests. All 11 had evidence that the NR4A3 gene was rearranged. Nine had evidence that EWS was rearranged. The first test does not identify the partner. A loose column label could explain the entry. **Keep both original test counts and leave the specific fusion count unconfirmed.** The second test count alone cannot prove nine fusions. The source points to Table 3, but its columns show staining results. A partner-specific assay or linked molecular results could settle the question.

Table 1 points to reference 5 for both Xiu-feng and Ogura. Use reference 4 for Ogura, as Tables 2, 3 and 5 do.

A check against wholesale row displacement is reassuring. Counting all 11 source Table 3 rows yields exactly the four positive staining counts copied into the review, including weak and focal positives. Table 3 in the *review* instead concerns follow-up, where 30 months is placed under mean although the original reports a median. Those statistics can coincide. No mean is established by this citation. The case narrative also extends observation to six months after surgery, beyond the three reported in Table 6. Separate cutoffs are plausible. In that table the publication years for [Zhou](https://doi.org/10.1186/1746-1596-7-112) and [Ichimura](https://pubmed.ncbi.nlm.nih.gov/15782574/) differ from the references and publication records. Use 2012 and 2005 for the respective journal issues. The latter source calls the tumor myxoid chondrosarcoma, leaving EMC eligibility open.

Two additional cautions matter for treatment summaries.

- [A 2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) describes four responses among ten as first-line. Of 11 treated, ten received first-line treatment and ten were evaluable. Whether these are the same ten is unclear. Use four partial responses among ten evaluable until line is linked to response.
- [A Spanish-language case report, p. 184, reference 9](https://www.redalyc.org/pdf/1491/149143142009.pdf) cites the Italian study for possible anthracycline benefit in a discussion of **mesenchymal** chondrosarcoma and acknowledges uncertainty. This is extrapolation across diagnoses. Do not add the penile case to an EMC cohort.

## What reached other treatment reports

[Wąż et al., Introduction, ref 11](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/108816/86091) repeat median progression-free survival of eight months (range 2–10) and 50% progression-free at six months. They introduce the result as an example after discussing first-line therapy. The source includes one of 11 in a later line and gives no separate first-line curve. Their sentence does not address censoring at surgery or identify the analysis denominator. It faithfully repeats the published statement. This supplies no independent verification and is linked to the same root question. See the [source reconstruction](../surgery/README.md).

[Chiusole, Table 3 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) compare the median. Their 50% concerns their own first-line disease control. [Another team](https://pmc.ncbi.nlm.nih.gov/articles/PMC4727951/) explicitly drew on the older series in selecting a regimen. Their cited 70% combines four partial responses and three stable cases among ten, with no six-month condition. [A further case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/) distinguishes 11 treated and ten assessable and repeats the median. No reused cohort contributes additional patients to the source estimate.

The [2019 pazopanib trial](https://doi.org/10.1016/S1470-2045(19)30319-5) cites the series in deposited reference 15. The [registered EMC design](https://clinicaltrials.gov/study/NCT02066285) uses objective scan responses, with 5% versus 25% hypotheses and stage rules. [EudraCT E.5.1](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/IT) also specifies response. The [appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) includes survival curves. None demonstrates use of 50% six-month survival for this decision. The original protocol history, full discussion and [correction content](https://pubmed.ncbi.nlm.nih.gov/31579002/) remain unresolved. The metadata establish a correction exists. See the [previous trial design analysis](../../2026-12-13-emc-pazopanib-stability/protocol/README.md).

## Coverage and replay

On 16 December, refreshed the [December 13 queries](../../2026-12-13-emc-response/citations/citation-review.md) for this DOI, PMID 24345066 and W2171810786. [Roster](roster.csv) includes all returns from OpenAlex (A, 41), Semantic Scholar (S, 44), Europe PMC (E, 29), PubMed (P, 19) and OpenCitations (O, 38). Joined on normalized DOI and PMID, preserving two CorpusId-only records. The 46 records give 45 provisional families after linking Qeios versions by DOI stem and OpenAlex locations. The journal-title-only record might duplicate the 2022 WJCC paper. Keep it pending. This discovery inventory retains out-of-scope and incompletely dated records. It is separate from denominator-based screening.

- 24 article texts checked for the specific citation question, including two versions. Traced the source by DOI, title, author and reference number. Examined surrounding text, tables, six-month, half, median, response and treatment context. The other 22 remain incomplete. Five have informative indexed excerpts only, 13 reference evidence and four index evidence only. No negative inference for missing text. The breast-case median in a snippet particularly needs authentication.
- [Routes and hashes](sources.json) cover additional Semantic Scholar contexts, Crossref deposits, public copies, institutional and registry routes. Request failures include blocked or limited endpoints. A 200 can be a landing page or partial transfer. PMC version listing for Balanzá showed version 1, Europe PMC indicated no supplement, PubMed XML showed no attached correction, and Crossref update queries for Balanzá and the seed returned zero. This is a focused check, not correction clearance for the full roster. The 2016 review’s sunitinib citation context also deserves a separate check of refs 14–16 and their targets.
- [Checks](checks.csv) include direct conflicts, conditional interpretations and controls. Only an explicit six-month claim counts as direct reuse here. Other possible errors, overlapping cohorts, inaccessible reports, other rows in the synthesis and all untested endpoints remain open in the wider review. Next retrieve the breast case (CorpusId 53056364, ref 32) and the trial discussion with its correction. Reopen the standalone question if a decision threshold or a changed inference can be demonstrated.
- Run `python -B check.py` in this folder for ledger checks and add `../raw` in the original scratch layout for hash, union and XML/registry tests. Raw files named by route key are cache-only. To reconstruct, save response bytes from the listed URLs. Live metadata, failed responses and dynamic pages can differ. Inspect PDFs using `pdftotext -layout` and compare to XML. Checks cannot establish intent or verify every reading automatically.
