---
id: DOC-EMC-RECURRENCE-SCREEN-20261216
title: Which clinical leads would a title and abstract screen miss?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Preserve separate title and table readings, reconcile initial disagreements and identify remaining access gaps.
scope: 150 reports with an explicit disease term in a table and elsewhere, plus a separate access check on 358 records.
audience: [maintainers, external reviewers]
---

# Which clinical leads would a title and abstract screen miss?

**Keep the proposed exclusions open.** For 117 reports newly screened in pairs at the title and abstract stage, the later table review sent 35 for clinical checks. In three of these, both readers had initially proposed a laboratory or nonclinical classification. The tables give different reasons to investigate.

| Rank in this set | What to verify |
|---|---|
| [99](https://pmc.ncbi.nlm.nih.gov/articles/PMC7153829/), Table 1 | Six extraskeletal myxoid chondrosarcoma (EMC) tissue cases, four patients with clinical data. Separate these counts before interpreting the pooled survival analysis. |
| [114](https://pmc.ncbi.nlm.nih.gov/articles/PMC7821273/), Table 2 | One EMC lesion in a diagnostic study with follow-up. A lesion count alone does not establish an individual clinical course. |
| [129](https://pmc.ncbi.nlm.nih.gov/articles/PMC8317253/), Tables 1 and 2 | Table 1 says extraskeletal myxoid. Table 2 and the fusion discussion say extraskeletal mesenchymal for an EWSR1–NR4A3 case. Check case linkage and the pathology record before assigning the diagnosis. |

The other 32 clinical referrals had two uncertain votes in 31 instances and one uncertain vote paired with a laboratory vote in one. All 35 lacked the earlier title or abstract search signal. This is a selected set of reports with known table mentions. These counts cannot estimate sensitivity, error prevalence or clinical benefit.

## Which reports and locations were checked

The [earlier index](../../2026-12-16-emc-systematic/bodies/README.md) found the explicit disease term in the table zone of 309 of 1,625 accessible article bodies. The [first table reading](../../2026-12-16-emc-tables/screen/README.md) covered 159 where that zone alone contained it. This extension covers all 150 with T **and any other zone**. The other occurrence may be in a title, abstract, figure, citation or other text. Case abbreviations, historic names and gene pairs have separate flags. Neither screen covers all such variants, image-only tables or external supplements.

The [roster](../rows/roster.csv) follows the earlier index order. Ranks restart at one. Link on the stable record and PMC identifiers. [Receipts](../rows/sources.csv) preserve the original URLs, dates and file hashes, without implying a new version check. The [location file](../rows/locations.csv) identifies **219 matches in 194 tables**. There are 145 data-cell matches, one header-cell match, 50 in table notes and 23 in captions. XML table, row and cell indices start at one and include headers. Occurrences count within the element. The same report can contain several matches. Follow an abbreviation from the footnote to the appropriate row before interpreting it.

## Two separate screens

The [crosswalk](crosswalk.csv) preserves earlier assignments and archive versions. Of 150 reports, 33 already had earlier classifications. The 117 tagged by a nonempty `linked_signal` came from [1,850 linked PubMed requests](../../2026-12-16-emc-systematic/metadata/README.md), 1,849 of which returned records. The [missing PubMed return](../alias/README.md), PMID 34700853, was recovered separately from Europe PMC. It lies outside the 117 and awaits paired reading. One of the 117 had the previous `read` signal and 116 had `check_body`. The signals guide retrieval only.

Six AI readers worked in pairs. Ultrasound and diffusion covered ranks 1–50, reconstruction and margins 51–100, exposure and brachy 101–150. Each first rated the eligible subset of titles and available abstracts before opening that batch of article XML for this task. Each then reviewed tables and relevant article context for all 50 assigned reports. The instructions withheld the paired votes and earlier classifications. Shared model behavior and prior experience with some reports limit independence. There has been no human verification.

**Title stage.** [Original votes](../abstracts/votes.csv) cover 115 records with abstracts and two with titles alone (ranks 3 and 140). The [initial clinical codes](../../2026-12-16-emc-systematic/screening/README.md) are P primary, S secondary, H hybrid, L laboratory or other nonclinical, D other disease or incidental, U uncertain, C notice. Among 115 matching pairs, 62 were U, 30 L, 15 D and eight S. Preserve all 45 paired proposals for exclusion (L or D). The two differing pairs were L/U for [rank 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC10486520/), a review of organoid models, and U/L for [rank 144](https://pmc.ncbi.nlm.nih.gov/articles/PMC9693140/). In the latter, compare patient 29 across Tables 2, 5 and 6. The treatment history records progression after seven cycles of pazopanib. A listing for sunitinib does not establish exposure.

**Article stage.** [All 300 readings](votes.csv) retain individual locators and rationales. The readers agreed on the route for 139 reports and on route, count and unit for 134. The lead AI [rechecked 16 differences](resolution.csv), comprising 11 route differences and five count or unit differences. Before that review, 81 reports had paired P or paired M assignments. The [provisional decisions](decisions.csv) prioritize a report's own clinical observations, preserving secondary and research issues for separate checks.

| Article code | Reason to review | Reports | Numeric count recorded |
|---|---|---:|---:|
| P | Clinical material including cases in mixed cohorts | 59 | 53 |
| M | Primary research, diagnostic material or data analysis without linked clinical course | 27 | 23 |
| S | Secondary claims, including cited comparisons | 49 | — |
| D | Definition, eligibility or differential alone | 9 | — |
| Z | Explicit exclusion or zero in the report | 3 | — |
| U | Uncertain role or diagnosis | 3 | — |

Keep suspected and confirmed disease separate, especially at ranks 42, 90 and 147. Even matching votes can miss a wrong label. A blank count is unresolved or inapplicable. Counts refer to the stated unit, which can be a specimen, lesion or assay finding. A case in a mixed cohort may lack an individual outcome. Do not sum across overlapping treatments, tests or reports. No final inclusion or exclusion follows.

## What the access check added

The [separate access ledger](../rescue/coverage.csv) covers all 358 earlier PMC records without usable XML bodies. Twelve NCBI EFetch batches (11 of 30 and one of 28) returned metadata for all 358, including 318 abstracts, **zero bodies and zero table wrappers**. The earlier EFetch requests included `rettype=full`. This check omitted it. For 341 previously unavailable records the service again stated a restriction on full-text XML. The other 17 previously incomplete records were outside those earlier requests and returned no body or such restriction notice. Metadata tagged two [previously reviewed corrections](../../2026-12-16-emc-systematic/notices/README.md), PMC3578238 and PMC8451045. Count neither as a new notice here.

A separate four-record pilot returned bodies for PMC7489365 and PMC10797984. It returned metadata alone for [Ahn et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10646632/) and [PMC10064283](https://pmc.ncbi.nlm.nih.gov/articles/PMC10064283/). The former also appears among the 358. Both were accessible by PMC HTML in separate checks ([Ahn](../ultrasound/README.md), [second receipt](../links/sources.json)). The XML gap concerns access by that route. **Next**, prioritize alternate HTML, PDF and supplement retrieval for unresolved clinical records and human review of proposed exclusions and conflicting diagnoses. Retain the original access ledger for comparison.

## Reproduce the checks

Run `python -B check.py` inside each of `rows`, `screen`, `abstracts` and `rescue`. The repository also checks membership against the earlier indexes when present. In a standalone copy keep these four folders together. Supply an external directory as the single argument for archive replay in each of the three source folders. The screen check uses the stored votes and rechecks.

- `rows` verifies source hashes and rebuilds all table locations from the XML. Name files by the receipt key.
- `abstracts` verifies the [19 archived PubMed batches](../abstracts/sources.json), request IDs, returned IDs and abstract availability. Files use the listed XML names.
- `rescue` checks [12 PMC batches plus the pilot](../rescue/sources.json) using their item keys as filenames. It checks receipt hashes and matches responses by PMCID because the server may reorder articles.

Archive bytes are external. Fresh responses may differ. Reading judgments cannot be regenerated from keywords. Recheck versions and public notices when extracting each result.
