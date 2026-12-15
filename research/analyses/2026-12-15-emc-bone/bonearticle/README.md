---
id: DOC-EMC-TOKAI-BONE-ABSTRACT
title: Can we compare treatment of a single bone metastasis in the Tokai study?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Determine which cases and comparisons the public abstract can support.
scope: International retrieval of the 59-patient study, selected references and an illustrative survival calculation.
audience: [external reviewers, maintainers]
---

# Can we compare treatment of a single bone metastasis?

**The public abstract compares nine people treated for a solitary bone metastasis with a group of 50, of whom 38 had multiple bone metastases.** It cannot tell us which treatment group had better five-year survival among people with just one bone metastasis. It also does not establish that any participants had extraskeletal myxoid chondrosarcoma (EMC).

[Hagi et al., 2025, abstract](https://pubmed.ncbi.nlm.nih.gov/40698671/) and [publisher metadata](https://api.crossref.org/works/10.1093/jjco/hyaf121) agree. The reported counts reconcile. Among 21 solitary bone cases there were two in an extremity, 11 in the vertebral body and eight in the trunk. The multiple group includes 18 with and 20 without extremity involvement. Solitary describes **bone disease only**. It need not mean that the rest of the body was clear.

## What can we recover about lung spread?

The 20–30% lung figure is background on soft tissue sarcoma, outside the results for these 59 people. The abstract reports 14 with distant extrapulmonary spread alongside bone disease and seven with bone as the only distant site, also described as the first site. It does not give an explicit pulmonary count or state whether lung and other distant sites overlap.

As a sensitivity check, suppose all sites were assessed together, seven had bone alone and the 14 counted everyone with any additional non-lung site. Then 38 others must have lung spread, with anywhere from zero to all 14 also having lung spread. That gives 38–52 **only under these assumptions**. If first site and ever affected are different reporting windows, or the 14 describe a narrower complication, the calculation fails. Retain the lung count as unknown. The paper's abstract gives no individual drug sequence, paired lung measurements or pretreatment growth rate.

## A test using invented event times

The abstract reports 45.1% disease-specific survival five years after primary treatment. The phrase “median 5-year DSS after bone metastasis” is followed by 28.1 months. That is a duration. Check the analysis window and definition in the full report before using it. The radical local treatment comparison gives 55.6% versus 14.7% with a significant association. No integer number out of 50 gives 14.7% by simple division and nearest-tenth rounding. Censoring can explain this.

For illustration, assume Kaplan–Meier survival, the two treatment rates measured from bone metastasis, 28.1 months as the pooled median from that point and all nine radical treatments in solitary cases. Of the remaining 50 people, 12 would have solitary disease. We can match the published summaries while changing which group has better observed survival in that subset.

| Invented five-year outcomes after bone disease | Example A | Example B |
|---|---:|---:|
| Radical local treatment, all solitary | 5/9 (55.6%) | 5/9 (55.6%) |
| No radical local treatment, solitary | 3/12 (25.0%) | 7/12 (58.3%) |
| No radical local treatment, multiple | 11.1% | 0% |
| No radical local treatment, all 50 | 14.7% | 14.7% |

Only the assignment of solitary versus multiple changes. In both examples, survival is higher with solitary disease than with multiple disease within the non-radical group. The overall comparison still gives an illustrative two-sided log-rank P of 0.0122 from bone diagnosis. **This P and the individual outcomes are invented.** The calculation establishes a limitation of inference from summaries. It does not refute an analysis in the unavailable full paper.

- In both examples 29 of 50 die from sarcoma before one person is censored. Thirteen of the remaining 20 die before five years. The product (21/50) × (7/20) gives 14.7%. In the radical group there are four deaths and no early censoring. The 30th death overall occurs at 28.1 months.
- The [script](check.py) supplies explicit synthetic times in tenths of months with no tied events. Adding delays of three, 22 or 36 months from primary treatment to bone disease gives 15 deaths, one censoring and 17 more deaths by five years from primary treatment. The product (44/59) × (26/43) rounds to 45.1%. This separate clock does not change the assignment argument.
- Even a comparison of the nine with the other 12 would require clinical context, including extraosseous disease, why treatment was selected, when treatment began, competing deaths and follow-up. The abstract alone cannot establish a causal benefit or guide an EMC treatment choice.

## Source coverage and limits

The [question](plan.txt) was set before the search. The survival illustration followed inspection of the abstract. [Receipts](sources.json) include the reused PubMed fetch on 14 December and the 15 December 2026 international checks.

- **Unavailable evidence.** The [article](https://academic.oup.com/jjco/article/55/11/1253/8210836), [PDF](https://academic.oup.com/jjco/article-pdf/55/11/1253/63829044/hyaf121.pdf) and journal issue gave HTTP 403. OpenAlex marked the work closed. Europe PMC listed subscription access with no indexed data or supplement. Semantic Scholar and OpenAIRE added no accessible report. A title search in Europe PMC found only the index record. Of 40 ranked Crossref and 66 Semantic Scholar titles, the only matching bone title with Tokai was this report. No works appeared on the first author's public ORCID works endpoint.
- **Discovery limits.** ClinicalTrials.gov returned zero records in three targeted searches. DataCite, Figshare and Zenodo queries did not identify a deposit. Crossref, OpenAlex, Europe PMC, OpenCitations and Semantic Scholar indicated no citing works. Crossref had no update, and Crossmark was unavailable. Two other OpenAlex searches were throttled, an OpenAIRE request failed and a Europe PMC link request timed out. These checks cannot rule out unindexed reports, other languages or data held outside the linked records.
- **Targeted citation screen.** The [26 references](references.csv) were checked by title. Fourteen matched PubMed metadata in a targeted DOI query. Seven accessible article bodies were screened for EMC, NR4A3, chondrosarcoma and myxoid sarcoma. No explicit match was detected there. This can miss figures, alternative labels and supplements. The EORTC and Italian bone series were assigned separately. No series can be added to this one by shared clinical features alone.
- **Unsuitable for EMC.** The last cited study, [Tsuchie et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7439854/), included only eight histologies with at least five patients each. [Table I](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/084f/7439854/94f273d41225/in_vivo-34-1976-i0001.jpg) sums to 105 across those groups and 84 with lung metastases. None of the eight groups is EMC. The Results report 19 with bone metastases. Those totals alone permit zero to 19 with both. Histologies for the other 13 of 118 screened patients cannot be assigned from these counts.

Run `python -B check.py` for the calculations. Supply a directory of responses matching receipt keys to check hashes, extracted margins and text flags with lxml. The table image was read visually by AI. Independent human verification remains pending.

**Next step.** Seek the histology, concurrent disease and treatment tables in a lawful full copy or author-deposited supplement. Verify time origins and whether outcomes among the 21 solitary patients are separately shown. Do not enter any EMC response, pulmonary count or correction for this abstract alone.
