---
id: DOC-EMC-PARSAI-FOLLOWUP
title: A gene symbol discrepancy in UK guidance and limits of the Cleveland follow-up
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check for follow-up after sunitinib and verify the gene symbol used beside it in UK guidance.
scope: Targeted citation, author, registry, guideline and gene record checks.
audience: [external reviewers, maintainers]
---

# A one-character error beside two EMC treatments

A search for follow-up of a lung progression found a separate issue in a citing guideline. [Hayes et al., British Journal of Cancer, Table 2](https://www.nature.com/articles/s41416-024-02674-y/tables/5) prints **EWSR1-NR3A3** beside pazopanib and sunitinib. The [journal PDF, printed page 20](https://www.nature.com/articles/s41416-024-02674-y.pdf#page=10) and [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724041/) agree. The publisher numbers this table 5 in the URL. The caption cites [Rothermundt et al., reference 220, Table 2, printed page 171](https://scholarlypublications.universiteitleiden.nl/download/1887/3714734/1?col=81522199720002711#page=15). That row gives **EWSR1-NR4A3** and lists pazopanib alone.

* [HGNC](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:7982) approves NR4A3. Its aliases include CHN and NOR1. [Searching HGNC for NR3A3](https://rest.genenames.org/search/NR3A3) returned zero records.
* The guideline's [pazopanib trial, reference 221](https://pubmed.ncbi.nlm.nih.gov/31331701/) describes NR4A3-translocated disease. The [review, reference 222](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) and the [original sunitinib series](https://pubmed.ncbi.nlm.nih.gov/24703573/) use EWSR1-NR4A3.
* EWSR1 is only one possible partner. Recounting [Agaram et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/) across 26 tumors with NR4A3 rearrangement gives 16 with EWSR1, seven with TAF15, one with TCF12 and two without an identified partner on that panel.

**Proposed correction for human review.** In Table 2, EMC row, change “EWSR1-NR3A3” to “EWSR1-NR4A3”. This could help readers match a pathology report or retrieve evidence. These checks establish neither a rule for selecting treatment by fusion nor a change in either drug's benefit. No linked correction surfaced in Crossref updates, PubMed links and title search or Europe PMC title search on December 15. Indexes can lag.

A targeted PMC query for the variant spelling returned two records. [Jain et al., 2010, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2872748/#tbl1) already had EWSR1-NR4A3 and NR3A3-EWS in different cells of the same row. We cannot infer copying. Keep this as a separate observation. The guideline finding arose during follow-up and belongs outside any previously fixed manuscript sample.

## What happened after sunitinib started?

[Parsai et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7718495/) lists one EMC and no other chondrosarcoma. [Supplement, metastatic case 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7718495.1/mmc1.docx) uses the shorter diagnosis myxoid chondrosarcoma. The link is by elimination. Molecular confirmation is unavailable there. Lung disease was present at diagnosis and progressed eight months after local treatment of the primary tumor. Sunitinib then started. The journal describes surveillance every 3–6 months including chest CT. The [preprint](https://www.medrxiv.org/content/10.1101/2020.03.20.20038885v1.full.pdf) says 3–4 months and its abstract counts five metastatic patients despite four in its table. Use the final report. A general schedule cannot supply this patient's scan dates, growth rate or response.

| Candidate follow-up | What can be carried forward |
| --- | --- |
| [Mayo et al.](https://pubmed.ncbi.nlm.nih.gov/36481382/) | All 22 received 30 Gy. Median follow-up was 24.5 months. The abstract restricts two-year survival estimates to localized disease. [Mattmann, Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11417144/) dates accrual to 2016–2020 and labels the study prospective. [Salerno et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13426042/) label it retrospective. |
| [Fan et al.](https://pubmed.ncbi.nlm.nih.gov/40103221/) | The 37 receiving at least 30 Gy in five fractions had median follow-up of 21 months. The comparison of distant metastases gives no case trajectory. The abstract says 2016–2023. [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4795337) says 2006–2023. Count these versions once. |

Only 14 of the original 16 received 30 Gy and 15 received at least 30 Gy. The supplement omits the case dose. Even under identical dose reporting these are ceilings on overlap, with no confirmed reuse of this case. Neither follow-up abstract identifies EMC or sunitinib. Recover any public histology and treatment appendices for Mayo or Fan before reassessing. Require explicit linkage and an on-treatment assessment to count a response.

## Coverage and verification

The plan precedes the searches. The symbol search was added after seeing the guideline. This is AI screening without independent human review. In sources.json, ep contains 42 citations to Parsai. Semantic Scholar returned 45, 28 and zero entries for Parsai, Mayo and Fan respectively, including possible duplicates. screen.csv counts literal strings in all 34 distinct linked PMC bodies from those three lists. [Moffitt](https://pmc.ncbi.nlm.nih.gov/articles/PMC10943519/) had one EMC in a postoperative radiation cohort. Its supplement models distant control across patients. [Spałek](https://pmc.ncbi.nlm.nih.gov/articles/PMC7292147/) tabulates sunitinib with 28 radiation fractions. Neither identifies this case.

PubMed and Europe PMC searches covered authors, institutions and disease terms. Crossref yielded [2019](https://doi.org/10.1016/j.ijrobp.2019.06.2520), [2023](https://doi.org/10.1016/j.ijrobp.2023.06.2383) and [2024](https://doi.org/10.1016/j.ijrobp.2024.07.983) meeting records. Meeting PDFs, the [Mayo correspondence](https://pubmed.ncbi.nlm.nih.gov/36963441/) beyond metadata, both follow-up full reports and their supplements remain unverified. SSRN delivery returned HTML. Targeted ClinicalTrials.gov searches ch2 and ct3–5 supplied no patient linkage. Search misses, missing identifiers, restricted files and unindexed material remain possible.

Run `python -B check.py` for offline consistency. Run `python -B check.py ../raw` with receipt-keyed source files, lxml and pdftotext to verify hashes and replay the screen, passages and table counts. Raw reports are excluded.
