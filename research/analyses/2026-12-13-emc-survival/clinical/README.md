---
id: DOC-EMC-REGISTRY-DSS-CHECK
title: Checking survival medians across Japanese chondrosarcoma reports
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Identify which published survival statements warrant clarification.
scope: Selected Japanese registry reports and an EMC comparator search.
audience: [external reviewers, maintainers]
---

# Checking survival medians across Japanese chondrosarcoma reports

**Four statements across two SICOT-J articles warrant a single short clinical letter.** The same problem appears twice in a separate EMC paper. The middle length of time for which people were observed can be much shorter than the time by which half are estimated to have died of their cancer. A patient could interpret a reported survival median as the latter.

For the same population, starting date, endpoint and analysis, Kaplan–Meier disease-specific survival (DSS) can only stay level or fall. If it is above 50% at a later time, it cannot already have reached 50% by the reported median. This check compares point estimates within each article. Confidence intervals concern uncertainty in the underlying population and do not change this arithmetic. No curves, patient records or assumptions about censoring patterns are required.

## Direct comparisons from the Results sections

All three full papers describe Kaplan–Meier analysis and define DSS from diagnosis to death from that disease or final follow-up. Localized and metastatic refer to absence and presence of distant metastases at diagnosis. The diagnoses differ and only the last paper concerns extraskeletal myxoid chondrosarcoma (EMC). Groups within each paper overlap the overall cohort.

| Paper and group | People | Printed median DSS in months (IQR) | Later DSS | Interpretation |
|---|---:|---|---|---|
| [Mesenchymal, 2024](https://doi.org/10.1051/sicotj/2024043) overall | 80 | 31.5 (14–63.8) | 62.7% at 60 months | Conflict |
| Localized | 57 | 33 (16–74) | 79.8% at 60 months | Conflict |
| Metastatic | 23 | 18 (10–34) | 53.0% at 24 months | Conflict |
| [Dedifferentiated, 2025](https://doi.org/10.1051/sicotj/2025011) overall | 132 | 11 (3.3–33.5) | 56.1% at 12 months | Conflict |
| Localized | 98 | 14.5 (5.8–36.8) | 37.1% at 60 months | Landmark inconclusive |
| Metastatic | 34 | 5 (1–12) | 23.4% at 12 months | Landmark inconclusive |
| [EMC, 2025](https://doi.org/10.1186/s13018-025-06245-6) overall | 171 | 38 (23–71) | 88.6% at 60 months | Conflict |
| Localized | 142 | No separate median DSS found | 91.3% at 60 months | Follow-up only |
| Metastatic | 29 | 41 (14.5–79) | 75.8% at 60 months | Conflict |

- [Mesenchymal full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11545360/), 2006–2022. The opening Results and the metastatic subsection both say “Median disease-specific survival was” before the respective values. The localized subsection says “survival and follow-up periods were both 33 months” and separately reports 39 months among deaths. The comparison immediately before Figure 1 gives the localized 79.8%. Metastatic survival falls to 19.9% at five years, so the two-year point matters. Tables 1–3 report regression results. No separate overall or metastatic follow-up median was located.
- [Dedifferentiated full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11905765/), 2006–2022. Opening Results say “median DSS was 11 months” alongside 56.1% at one year and 44.8% at two. The localized subsection says “median DSS and follow-up period were both 14.5 months” and Table 1 labels 14.5 (5.8–36.8) as follow-up in the localized group. The 11 (4–34.6) in an adjacent treatment column has a different denominator and IQR. Figure 1 visually suggests localized survival remains above half at 14.5 months. This is excluded from the numerical flags. No confirmation of the metastatic median is implied.
- [EMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/), 2002–2022. Opening Results say “survival and follow-up periods were 38 months” and the metastatic subsection says “survival and follow-up periods were both 41 months”. Table 1 lists these as follow-up alongside localized follow-up of 38 months (25.8–71). See the [previous figure audit](../../2026-12-13-emc-trials/japan/README.md). Both metastatic treatment subgroups also exceed 50% at five years.

The two SICOT-J papers share all ten authors. All three share the first two authors and Japanese registry. A summary of raw time under observation including people still alive could explain the repeated values. The exact calculation remains unknown. Ask for definitions and aggregate Kaplan–Meier medians with uncertainty, or an indication when the median was unreached. Avoid inferring revised survival, treatment effects or invalidity of other analyses.

## Selection and checks

This targeted, retrospective search started with the EMC finding. After wider registry and author searches, PubMed `Masunaga[au] AND Tsukamoto[au] AND chondrosarcoma*[ti]` returned six records. The three above had public original full text. The other three were retained as checks.

- [Mixed metastatic cohort](https://pubmed.ncbi.nlm.nih.gov/40613902/) includes mesenchymal and dedifferentiated cases and may overlap. The abstract reports 12 months median DSS after primary resection versus 51.0% at two years (31 people). Verify identical time origins and matching populations before using this as evidence. The other arm reports two months and 19.3% at two years, which is inconclusive. No paired overall landmark was established for the six-month overall median.
- [Periosteal cohort](https://pubmed.ncbi.nlm.nih.gov/39570338/) lacks an assessable pair in its abstract. Both this and the mixed cohort lacked verified open full text. [Systematic review](https://pubmed.ncbi.nlm.nih.gov/38275833/) is secondary. These selections cannot estimate a prevalence of discrepancies.
- PubMed records for the four primary signals had no linked comments or corrections. A four-DOI search returned those same records and Crossref updates queries returned zero for each. This does not exclude a silent update, unindexed notice or direct author explanation. Recheck journal pages before sending.
- [Receipts](sources.json) include query URLs, returned IDs, timestamps and hashes. Run `python3 check.py` for arithmetic or `python3 check.py --source` for additional wording and percentage checks against open XML. Source checks verify presence within Results or the abstract. Population matching is manual.

## Clinical priorities

The additional EMC guideline and historical-control search yielded 18 article records and two childhood sarcoma PDQ book records. It did not establish downstream use of the disputed 2013 estimate in a recommendation or trial design. This was a title and abstract screen with selected public article text, without a comprehensive guideline or book search. [GEIS-52](../../2026-12-13-emc-response/endpoint/README.md) cites the 2008 series for the historical figure. [Citation review](../../2026-12-13-emc-response/citations/citation-review.md) documents repetition of the 2013 estimate. Numerical resemblance alone cannot establish trial dependence.

Prioritize a concise clarification addressing both SICOT-J papers and keep the separate EMC clarification. The 2013 issue remains a correspondence question. Neither a clinical impact claim nor a freestanding survey follows from this selected series.
