---
id: DOC-EMC-TREATMENT-NOTICE-20261217
title: Which part of the NETSARC surgery paper was corrected?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Establish the public correction and trace the passage in an EMC series.
scope: Mixed sarcoma registry, corrected figure and subsequent use in Chiusole.
audience: [external reviewers, maintainers]
---

# A real correction to a source cited in an EMC report

The [public corrigendum](https://doi.org/10.1093/annonc/mdz170) says that the original overall survival graph in Figure 1F duplicated the local relapse-free survival graph in Figure 1D. The current [Blay et al. paper](https://doi.org/10.1093/annonc/mdz124) shows distinct curves. The notice gives no revised estimate. The [EMC study that cited this paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) discussed surgical margins in the relevant passage. It did not repeat the duplicated graph or apply a numerical center effect to EMC there.

**Exclude both the registry article and its notice from the eligible EMC series.** Preserve their relationship and the downstream comparison. The article reports mixed data for sarcomas and intermediate tumors. Neither the full report nor the supplement identifies an EMC subgroup, sample or substantive EMC statement under either 16 December scope amendment. The study could include EMC patients. Table 1 gives a broad chondrosarcoma row and pools 144 other histotypes. Reopen if a patient or histotype mapping tied to this version, a separate analysis or another correction identifies EMC. This is an AI assessment of eligibility and selected contextual claims. Human review remains pending.

## What the public notice establishes

The [notice, p 1407](https://pmc.ncbi.nlm.nih.gov/articles/PMC6683855/), published online on 5 June 2019, identifies [the parent](https://pmc.ncbi.nlm.nih.gov/articles/PMC6637376/) by DOI. The two records share a title. [PubMed](https://pubmed.ncbi.nlm.nih.gov/31168580/) and [the parent record](https://pubmed.ncbi.nlm.nih.gov/31081028/) link in both directions. Both Crossref updates queries in the receipts returned zero. This is a positive control for keeping multiple notice searches.

In the [current PDF, p 1148](https://pmc-oa-opendata.s3.amazonaws.com/PMC6637376.1/PMC6637376.1.pdf#page=6) and [deposited figure](https://pmc-oa-opendata.s3.amazonaws.com/PMC6637376.1/mdz124f1.jpg), D and F have distinct labels and curves. A simple image check confirms the vertical gaps between the two lines differ at four columns within the plotting area. This check detects different drawings. It cannot reconstruct the original panel, verify the underlying survival data or measure an effect on the hazard ratio. The original duplication is established by the published statement. The earlier image was unavailable.

| In Figure 1 | Comparison | Outcome measured from diagnosis |
|---|---|---|
| A, B, C | Final resection status including unknown margins | Local relapse-free, event-free and overall survival, respectively |
| D, E, F | Surgery outside versus within a reference center | Same three outcomes in the same order |

On p 5 of [Chiusole et al.](https://doi.org/10.3389/fonc.2020.00828), the discussion pairs references 16 and 17 for recurrence and metastasis after incomplete or marginal surgery in soft tissue sarcoma. Reference 16 is the parent research article. Figure 1A supports a local recurrence comparison. Panel B combines local relapse, metastasis progression and death. The parent alone does not isolate a metastasis rate for this comparison. The adjacent figures for 117 EMC cases carry reference 18. Neither the correction nor the reference alone invalidates those claims. This passage check does not adjudicate reference 17.

## Additional contextual checks

The [supporting document](https://pmc-oa-opendata.s3.amazonaws.com/PMC6637376.1/mdz124_supplementary_data.docx) lists 26 center counts that sum to 35,784. Removing 6,287 previously diagnosed cases leaves 29,497 incident cases. The paper also prints 29,467 once. Results describe 25,851 operated cases. The Figure 1 caption names the larger population and no numbers at risk are shown. The exact risk sets remain uncertain.

The [comparison table](checks.csv) preserves recoverable totals and conflicts, including baseline metastases, margin counts and adjusted estimates. The abstract and Table 5 agree on the overall survival hazard ratio of 0.681 with a 95% interval of 0.618–0.749. The other two surgical setting estimates in the prose differ from ordinary rounding of the table values. These are observational results in a mixed population. The public correction addresses the duplicated graph alone. Do not count these observations as errors in eligible EMC papers.

## Reproduction and follow-up

See the [coverage log](coverage.csv), [passages](passages.csv) and [source receipts](sources.json). The forward check searched titles and available abstracts of 151 PubMed links to the parent and 19 to the notice for myxoid chondrosarcoma, reverse word order, EMC or NR4A3. Only the already registered Chiusole paper matched. OpenAlex returned 354 and 55 citing records respectively. These searches overlap and could miss unidentified mixed studies. They were used to locate a direct EMC bridge. They do not constitute a full audit of every paper citing this general registry. Three PubMed comments were linked separately. Their passages remain unresolved after publisher and repository access failures. The two PMC HTML responses were challenge pages. Source readings use the PMC XML, PDF and deposited assets.

Run `python -B check.py` here to check transcriptions. Supply the receipt directory as the argument to verify hashes and re-extract counts, links, the supplement and curve differences with Pillow. Layout and interpretation need visual review. Next compare the other co-cited paper, reference 17, against the isolated metastasis claim. Revisit the comments if public text becomes available. Keep any new EMC mapping separate from this mixed-population correction.
