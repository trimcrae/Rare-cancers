---
id: DOC-EMC-SYSTEMATIC-MULTILINGUAL-TITLES-20261216
title: Which EMC reports can broader title searches recover?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Expand screening beyond exact English disease names and test retrieval.
scope: Supplemental OpenAlex and Crossref title searches through 15 December 2026.
audience: [external reviewers, maintainers]
---

# Which EMC reports can broader title searches recover?

OpenAlex returned **452 records** for the English disease query. The wider search retained **275 more OpenAlex records** for screening. Some concern older disease labels, translated titles or competing diagnoses. One example is a [Japanese report](https://doi.org/10.5035/nishiseisai.69.26). A [neck case correction](https://doi.org/10.1259/dmfr.20139005) surfaced outside the PubMed correction links. The [notice review](../notices/README.md) checks the changes.

|Source|Rows fetched across queries|Rows passing title check, with repeats|Distinct source records|Outside that source's first query|
|---|---:|---:|---:|---:|
|OpenAlex|2,295|2,173|727|275|
|Crossref|3,403|1,010|574|62|

**These are candidates.** The lists share 527 DOIs. Another 92 OpenAlex records have no DOI, PMID or PMCID. Some short case titles repeat. Retain the OpenAlex identifier pending source comparison. No number here measures eligible reports, independent patients or errors.

## Search and coverage

On 16 December 2026 we ran 14 OpenAlex title queries and 18 Crossref queries from inception through 15 December 2026. Resolve first publication and any conflicting index dates in screening. No study design, language, result or error filter applied. The [plan](plan.txt), [query strings, URLs, dates, counts and hashes](sources.json), [retrieval code](fetch.py) and [candidate list](candidates.csv) preserve the search. A Crossref pilot rejected a language field and an OpenAlex request was rate limited. Both routes succeeded after removing that field or retrying.

- OpenAlex used `filter=title.search:TERMS,to_publication_date:2026-12-15` in 200-record pages through the reported totals. Variants include myxoid chondrosarcoma, chordoid sarcoma, NR4A3 and sarcoma, extraosseous labels, Romance, German, Turkish, Russian, Chinese, Japanese and Korean terms. Search engines can normalize and translate matches.
- Crossref used `query.title=TERMS&filter=until-pub-date:2026-12-15`. Its search admits unrelated one-word hits. We took the first 1,000 ranked results for the English disease query and up to 200 per additional query. **Eleven queries exceeded those limits.** This supplementary route remains incomplete. Ranking may miss relevant reports.
- Keep every OpenAlex hit except in the broad extraskeletal chondrosarcoma query, where we applied the same disease check as for Crossref. The [rule](check.py) retains combinations of myxoid and cartilage or compatible soft-tissue terms, chordoid sarcoma, selected NR4A3 contexts, translated disease labels and nonspecific extraosseous or extraskeletal chondrosarcoma. A mesenchymal label alone cannot qualify through that last route. NR4A3 alone returned many unrelated conditions. Some retained records concern skeletal disease or animals.
- Group within each source by OpenAlex ID or lowercased Crossref DOI. Locations give filename stem and one-based position. Preserve separate records across sources for merging. A blank PubMed identifier in Crossref reflects selected fields. Both sources returned the five planned controls spanning 1972–2025. These English titles cannot establish sensitivity for other languages, generic correction titles or mixed studies.

## Verification and next step

Run `python -B check.py` here for offline checks of identifiers, controls, counts, query URLs and candidate hash. With the original metadata cache run `python -B check.py ../raw` to verify response hashes and regenerate all rows in memory. To refresh, copy the scripts to a new location, run `python -B fetch.py CACHE` then `python -B check.py CACHE --build` there and compare. Raw metadata remain outside the repository.

The automated title check covers downloaded rows. Clinical eligibility and review of individual results remain pending. Reconcile unmatched translated and historical records, check truncated Crossref routes with more specific searches and seek studies naming EMC only in the body, supplement or registry. Human verification and coverage of remaining sources are required before counting errors.
