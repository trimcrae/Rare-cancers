---
id: DOC-EMC-LOCAL-ADDITIONS-20261217
title: Which candidates entered the review?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Account for all discoveries, existing links and version groups.
scope: Incremental clinical, pathology and citation searches. The original date limit is unchanged.
audience: [external reviewers, maintainers]
---

# Which candidates entered the review?

The [198 routes](discovery.csv) link to 75 previously registered or repeated identifiers and add [123 records](records.csv). These came from the diagnostic comparisons (75), the Drilon chain (27), the coordinator's searches (14), Bishop (3), the mixed radiation comparisons (2), Fice (1) and the Italian series (1). Discovery order determines which route receives credit. Check all sections' passage files for links to existing reports. Search chains are incremental. The complete multilingual refresh remains due at synthesis.

The lookup key before the slash in the discovery file names the evidence folder and the next part is the response key in that folder's sources.json. [Coordinator receipts](../record/sources.json) cover PubMed and Crossref searches for Gusho, the collaborative series, citing records and Xia and Omote references. Full searches and partial citation screens are distinct. Historical or incidental matches remain in the queue. [Identifiers](sources.json) link to public records.

**Versions stay linked.** Keep the three numbered eLife records and response 98072.2.sa0 with [the eventual article](https://doi.org/10.7554/eLife.98072). Do not transfer the article PMID to the response on the strength of one bundled index result. See [diagnostic links](../lenz/passages.csv). Keep the oral pathology [preprint](https://doi.org/10.21203/rs.3.rs-2982955/v1) with [the journal report](https://pubmed.ncbi.nlm.nih.gov/38314343/). Keep both response versions in ranks 118–119 with [their underlying report](https://pubmed.ncbi.nlm.nih.gov/37143346/). The repeated title of an annual update can denote different years. Ranks 46, 88, 93, 98 and 104 concern one version family. These links carry no assumption of independent evidence.

**Dates.** Preserve the 15 December 2026 cutoff. Nine new PubMed records with 2026 issue years have earlier online dates. Six further 2026 DOI records have OpenAlex dates up to August. The [Bishop file](../bishop/passages.csv) flags differing years on another record, both before cutoff. The two title-only Semantic Scholar identifiers remain undated and outside any dated synthesis. One appears to contain publisher boilerplate. No new report is positively identified here as first available after cutoff. Recheck dates from versions of record before synthesis.

**Context notice.** Rank 123 is a reference-level placeholder based on the [PubMed ErratumIn link](https://pubmed.ncbi.nlm.nih.gov/19367689/) to volume 108 issue 2 page 176, without a separate PMID there. The Crossref update query returned zero, and a journal month check, title search and PubMed page search did not recover the exact notice. This concerns carcinoma staging. No EMC correction is inferred. Keep it linked and check an issue copy.

Run `python -B check.py` with the optional archived additions/raw path to verify the response links. Next check the ambiguous chapter and Semantic Scholar titles, the imaging review and comparator cohorts in all relevant languages.
