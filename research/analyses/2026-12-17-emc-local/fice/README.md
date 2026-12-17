---
id: DOC-EMC-LOCAL-FICE-20261217
title: Who received radiation in the 15-person series?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconstruct treatment, recurrence and survival using all available fields and check the review claims.
scope: The 2022 Fice report on extraskeletal myxoid chondrosarcoma, its 20 references and a forward citation search.
audience: [external reviewers, maintainers]
---

# Who received radiation in the 15-person series?

**The paper supports the published overall and disease-specific survival estimates. Its treatment table cannot reproduce the claim that eight of nine people receiving radiation with wide excision remained disease free.** That matters because a reader might interpret 88.9% as the chance of staying free of recurrence after that combination. The actual treatment groups remain uncertain.

[Fice and colleagues](https://doi.org/10.1177/20363613221079754) studied 15 patients with extraskeletal myxoid chondrosarcoma at Rush. The biopsy screen spanned 1992–2019. Thirty-two were initially identified and the reasons for 17 exclusions lack separate counts. The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/) includes different presentations and some people who did not have surgery. The comparisons below are AI checks of public material. Independent human review remains pending. None constitutes an official correction.

## Reconstruct the groups before interpreting the outcomes

Compare [Table 1 and Results on p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC8891938.1/PMC8891938.1.pdf#page=4), [Table 2 including the three footnotes on p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC8891938.1/PMC8891938.1.pdf#page=5) and the [Discussion on p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC8891938.1/PMC8891938.1.pdf#page=7). Row numbers refer to the printed table.

| What is being counted? | People | Alive without disease at last contact |
|---|---:|---:|
| Any radiation flag | 10 | 8 |
| Surgery and any radiation flag | 9 | 7 |
| Surgery and radiation after setting aside both radiation flags explicitly for metastatic disease | 7 | 7 |

Six flags before surgery and five after overlap in row 9, where surgery is marked no. Two of the five after are for metastases. Even assuming the 12 reported wide excisions are a subset of the 13 surgery flags, **none of the 13 possible selections yields eight disease-free survivors among nine irradiated people**. Dropping one death from all ten irradiated people can recover 8/9 only by retaining a person with surgery marked no. Treatment fields, timing and intent need confirmation. The seven in the last line do not establish seven primary-site courses or an efficacy rate.

Row 10 is the only explicit local recurrence and metastasis after presentation. Both radiation flags are negative. Row 7 presented with recurrence. Row 11 has a blank local recurrence cell in both the PDF and XML. A lower crude fraction in the radiation group is still possible, even if the blank were positive. Only row 10 had observation reaching the reported 11 years to first recurrence. The authors describe four recurrences, lung surgery and four recent years free of disease. These can all occur in one person. Last status and freedom from recurrence are different endpoints.

The separate statement that all three tumors larger than 10 cm were resected and disease free after at least five years also needs qualification. All three were recorded disease free at last contact. The follow-up times were **117, 58 and 40 months**. The 58-month row has surgery marked no.

## Test the survival results independently

Both people with lung metastases at presentation reportedly died within 17 months. Yet rows 5 and 8 show **26 and 10.5 months**. The last step in [both curves on p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC8891938.1/PMC8891938.1.pdf#page=6) falls just past two years. From Table 2, treating both deaths with disease as deaths from concurrent malignancy and censoring them at months 5 and 7 for the disease-specific calculation gives the following results.

| Estimated survival | 1 year | 5 years | 10 years |
|---|---:|---:|---:|
| Overall | 80.0% | 72.0% | 72.0% |
| Disease specific | 92.3% | 83.1% | 83.1% |
| Under observation at that landmark | 12 | 5 | 1 |

The Kaplan–Meier products and all reported confidence limits reproduce using normal intervals with Greenwood standard errors clipped to 0–100%. This matches one plausible method. The article leaves the precise choice unspecified. Moving only the 26-month death to month 17 would raise the five-year estimates to 73.3% and 84.6% because two fewer people would already have left follow-up before the event. A distinction between diagnosis and first institutional presentation could matter. The table and plot cannot establish the underlying dates. One observation at ten years limits how confidently the flat tail can be interpreted.

## What else needs correction?

- Table 1 lists nine NR4A3 positives and four EWSR1 positives. The Discussion gives four specific to NR4A3. Table 2 combines both loci. Keep **nine of 13 with an abnormality in either or both** until assay-specific numbers are clear. [Reference 19](https://pubmed.ncbi.nlm.nih.gov/15262426/) reports protein coexpression as a possible mechanism. It does not establish another rearrangement. [HGNC](https://rest.genenames.org/fetch/symbol/NR4A3) lists NOR1 as an NR4A3 alias.
- In a general sarcoma comparison, the Discussion moves a mortality estimate of about 3.5 to tumors **above** 15 cm. [Reference 20](https://pmc.ncbi.nlm.nih.gov/articles/PMC5791230/) says **up to** 15 cm. The underlying [Grimer Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC1963770/) places 3.516 in the soft tissue group up to 15 cm relative to up to 5 cm, excluding metastases at diagnosis. Each larger category has a different estimate. No single estimate for all tumors above 15 cm follows. This comparison covers different sarcomas.
- In Discussion paragraph 6, the quoted Paioli local and distant relapse medians of 66 and 20 months need source denominators. [Paioli Figure 2C–D](https://link.springer.com/article/10.1245/s10434-020-08737-7/figures/2) gives local recurrence-free survival of 71% at 120 months and distant metastasis-free survival of 64% at 60 months. Neither quoted median describes those whole-cohort curves. Even among events alone, the fifth of nine local events falls by month 60. The 13th and 14th of 26 distant events fall between the month 20 and 40 counts. Check rounding and whether the cut points include events at the boundary. The five simultaneous local and distant recurrences could change which people count as local failures. The underlying narrative remains inaccessible.
- [Paioli Table 1](https://link.springer.com/article/10.1245/s10434-020-08737-7/tables/1) separates 14 prior inadequate procedures from 13 local recurrences among 67 people. Combining those categories reaches 40%, but assumes every recurrence followed inadequate surgery. [Bishop](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) includes two negative margins among 14 outside excisions. Neither comparison on its own establishes 30–40% prior incomplete procedures.
- A [later case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376927/) groups Fice with Paioli in discussing survival and local control. Fice supplies no arm-specific survival comparison. The [prior reading](../../2026-12-17-emc-eribulin/gluteal/checks.csv) covers this claim. No inspected passage clearly copied the problematic 8/9. Several citing texts remain unavailable.

## Verification and limits

[Claim checks](checks.csv) include agreements, alternatives and unresolved items. [Coverage](coverage.csv) covers all sections, exhibits and end matter. [References](references.csv) and [passages](passages.csv) distinguish a citation from a measured result. Earlier [radiation-01 and radiation-03](../../2026-12-17-emc-eribulin/radiation/checks.csv) already address the two grouped radiation comparisons. Co-occurring problems can share one cause. No error frequency follows from these rows.

The [source receipts](sources.json) include the PDF, XML, five graphic files, archive listing, metadata and access failures. No separate supplement appeared in those versions. The authors describe data on request. No linked public notice surfaced in PubMed relations, Crossref updates or article metadata. Two additional PubMed search attempts produced translation warnings and carry no weight. ClinicalTrials.gov returned no study for the article identifiers. Overlap with other retrospective series remains unknown. OpenAlex returned 18 citing records. PubMed, OpenCitations and Semantic Scholar returned 11, 11 and 13 leads respectively, all represented in the same list. These are discovery routes only. Access and indexing can change.

Run `python -B check.py` here to replay [the extracted facts](figures.json), all possible surgical subsets, the survival calculations and recorded plot coordinates. Use `python -B check.py PATH_TO_RAW` for file hashes, XML extraction and source comparisons. With Pillow installed this also probes each event and censor mark on the original 712 × 1010 graph. The 0 and 24 year ticks span columns 118–692. The 11 Subjects numbers align with tenths of 286 months. The checks allow less than a month of horizontal reading uncertainty. The plot and table describe the same cohort.

## Next human checks

1. Compare the radiation timing and site notes to rows 5, 7–11 and 15. Can any supported definition reconcile the nine local courses, eight recurrence-free people and the reported lung operation?
2. Compare the last death step with both metastatic follow-up times. Do the source and time origin support a separate 17-month interval, and can one distinguish the two competing deaths from disease deaths?
