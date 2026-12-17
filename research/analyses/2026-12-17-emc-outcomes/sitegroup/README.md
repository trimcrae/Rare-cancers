---
id: DOC-EMC-OUTCOMES-SITEGROUP-20261217
title: Three surgical outcomes in a vulvar EMC table came from a different diagnosis
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Compare primary vulvar presentations, diagnoses and treatments with later patient tables.
scope: Four full reports, one partial molecular study and their linked evidence.
audience: [external reviewers, maintainers]
---

# Which outcomes belong in a vulvar myxoid series?

[O’Neill et al., Table I, p. 484](https://doi.org/10.3892/mco.2019.1822) show nine prior patients and their own case. The three rows from [Jeh et al., title, Cases 1–3 and Fig 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3784128/) faithfully carry over ages, sides, surgery, margins and follow-up. The diagnosis changes. The original authors use EMC for extraskeletal **mesenchymal** chondrosarcoma. The later table places all three under extraskeletal **myxoid** chondrosarcoma even though reference 8 on p. 486 preserves the source title.

| Question about the printed table | Supported reading | Remaining uncertainty |
|---|---|---|
| How many earlier patients are left after separating the three? | Six in five reports. Two of these six are [Dotlic cases](https://pubmed.ncbi.nlm.nih.gov/24185117/) with compatible appearances but no detected EWSR1 or NR4A3 rearrangement. | The other four have historical myxoid labels. Neither histology alone nor a negative test settles all six diagnoses. |
| Who had surgery, no adjuvant treatment recorded as given, and no recurrence at a listed 24 months or longer? | Four prior rows have Nil or Refused, no recurrence and sufficient recorded time. Removing Jeh’s 30, 24 and 24 months leaves only [Sawada](https://pubmed.ncbi.nlm.nih.gov/21651669/), recorded as 24 and described as approximately two years after wide excision. | Sawada describes enucleation followed by vulvectomy with reconstruction. Beyond 24 months strictly, zero such earlier rows remain after separation. |
| Does this show an advantage for radiation? | No. The current case had a close deep margin and radiation. The prior rows are selected reports with different operations and follow-up. | Missing follow-up, diagnosis uncertainty and treatment selection preclude a causal comparison. No pooled rate. |

The same abbreviation appears in the opposite direction. Jeh’s Introduction and Discussion use [Santacruz](https://pubmed.ncbi.nlm.nih.gov/15992919/) and Sawada as two predecessors. Both are myxoid reports. Jeh also discusses prognosis with myxoid references 11 and 13. Keep Jeh as a secondary source in this review. Its three original patients should stay outside the myxoid outcome set unless a subsequent diagnostic reassessment supports inclusion. As a negative control, the [107-patient mesenchymal review, Table 1 item 3.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4388572/) explicitly *excluded* Jeh because of the site. This is a classification of the evidence as printed, without a new pathology diagnosis.

## A treatment changed in the retelling

[Villert et al., Discussion first paragraph, ref 38](https://pmc.ncbi.nlm.nih.gov/articles/PMC4579798/) describe an earlier patient doing well a year after excision **and adjuvant radiation**. [Khan et al., abstract, case and last discussion paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC3420494/) repeatedly report refusal. The age, 20 years since menopause, tumor dimensions and follow-up all match. Retain excision alone and one year free of disease and symptoms. O’Neill’s table correctly preserves refusal. This is evidence against continued transmission of the treatment discrepancy.

Villert’s four historical cases also include [Lin, ref 39](https://pubmed.ncbi.nlm.nih.gov/8774664/), explicitly mesenchymal. Three cited myxoid reports remain in that list. Lin’s patient is distinct from Jeh’s three by age and clinical description. A [2012 discussion, refs 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3506900/) had already used Lin to illustrate a myxoid site. Group both uses of Lin together. The case lists differ, so subtracting four from later global counts would be unjustified. [Passages](passages.csv) trace the unitemized counts through [Liou](https://pmc.ncbi.nlm.nih.gov/articles/PMC8387072/), [Omote](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/) and [a later discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC10828804/). Their precise patient composition remains uncertain.

## Molecular evidence and overlap

[Noguchi’s abstract](https://pubmed.ncbi.nlm.nih.gov/19775727/) gives positive results for EWSR1 in 13, NR4A3 in 11 and either in 15 of 18. With the same 18 tested, 13 + 11 − 15 = 9 positive for both markers. This leaves four positive for EWSR1 only, two for NR4A3 only, and three for neither. Even if two were vulvar tumors, any number from zero through two could be NR4A3 positive. The numerical coincidence of two is insufficient. Break-apart signals also cannot by themselves assign a fusion partner.

The earlier Flucke comparison stands separately. The CiNii title search returned eight records with three matches to the Noguchi title. Detail endpoints returned empty responses. Other results include the 2005 Japanese report already registered under the corresponding CiNii identifier via NDL. Sapporo Medical University repository searches by marker, author and Japanese tumor name returned zero hits. Publisher routes did not recover the complete study. Those access results cannot exclude data in the full report. Without site-level records, overlap with [Sawada](https://pubmed.ncbi.nlm.nih.gov/21651669/) or other reports remains unassessed. Do not add the 18 to any vulvar denominator.

## Evidence and replay

- [Coverage](coverage.csv) includes all four case articles and a partial abstract review of Noguchi. [Checks](checks.csv) group repeated issues by root. [Table](table.csv) follows O’Neill’s row order. [References](references.csv) maps all 75 numbered references to the depth assessed. Limited abstract comparisons cannot resolve every treatment or timing detail. Figures were visually checked for correspondence, without reinterpretation of clinical images.
- [Discovery](discovery.csv) preserves PubMed, OpenCitations and Semantic Scholar link observations separately, a 49-result site search and selected newly registered backward leads. The malformed extra Semantic Scholar title shares its citation passage and substantive title with the existing molecular review and remains visible as a probable alternate. Nonmedical links are screening candidates. A database link alone says nothing about endorsement. Crossref updates searches returned zero for the eight queried DOIs. No linked PubMed comments or corrections appeared in the five focal records. This limited check cannot establish absence of published corrections.
- [Receipts](sources.json) contain URLs, timestamps and hashes, including unsuccessful routes. Run `python -B check.py` locally for arithmetic and consistency or append the raw cache directory for SHA-256 and content checks. These are AI assessments, with independent human review pending. No correction or error prevalence is inferred.

Next obtain the Noguchi table matching site to both assays and the original Dotlic clinical histories, then compare reported provenance and event dates with later descriptions before assigning unique cases. Verify the Jeh and Khan source-to-table comparisons independently first.
