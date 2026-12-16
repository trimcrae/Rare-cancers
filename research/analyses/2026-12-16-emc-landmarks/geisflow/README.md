---
id: DOC-EMC-LANDMARKS-GEISFLOW-20261216
title: Which GEIS patients contributed to the treatment results?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve eligibility of an excluded EMC enrollee and test the mixed trial across versions.
scope: GEIS phase I and II doxorubicin plus gemcitabine trial, earlier meeting records and citation comparisons.
audience: [external reviewers, maintainers]
---

# One EMC enrollment, no identifiable EMC result

**Proposed full-text decision — Excluded. Independent human verification pending.** [López-Pousa et al.](https://doi.org/10.1038/sj.bjc.6603187), [PMID 16721358](https://pubmed.ncbi.nlm.nih.gov/16721358/), explicitly identify an extraskeletal myxoid chondrosarcoma (EMC) enrollee in the phase II opening paragraph on [p 1799](https://www.nature.com/articles/6603187.pdf#page=3). This is the only EMC observation. All four ineligible enrollees were excluded from every analysis. Keep that record of enrollment. The reason for this individual's exclusion, any treatment received and its consequences remain unknown.

Under the [protocol](../../2026-12-16-emc-systematic/protocol.md) and both amendments, mixed outcomes remain eligible if an identifiable person with EMC contributes clinical data. Here the disposition label alone supplies no clinical history, diagnostic course or care observation. The 36 assessable patients exclude the named enrollee. No secondary EMC assertion, attributed specimen, research analysis, model or accession appears in the six pages or four tables. A broad other-histology row cannot identify another EMC case. The pharmacokinetic observations concern plasma and blood cells without an EMC attribution. This is an exclusion based on content after checking the full report. Retain the [earlier eight checks](../../2026-12-16-emc-combination/screen/checks.csv) and the work here for context. None of the mixed-study discrepancies belongs in a count of errors affecting EMC.

## Why the two counts of 36 can mislead

- The [Spanish group's history, PDF page 3, entries 18 and 21](https://scielo.isciii.es/pdf/onco/v29n2/01.pdf#page=3) links two meeting presentations to this research programme. The [2004 ASCO abstract 9033](https://doi.org/10.1200/jco.2004.22.90140.9033) cites ASCO 2003 abstract 3317 as the phase I precursor. The 2003 poster was unavailable. For 9033, Crossref verifies the record and the [OpenAlex abstract index](https://api.openalex.org/works/https://doi.org/10.1200/JCO.2004.22.90140.9033) supplies the text. The conference publisher returned HTTP 403. Confirm the numbers against an original poster before relying on these comparisons.
- The same group, sequence, doses, infusion time, schedule and December 2003 closing month support a common study. The meeting text starts in April 2002, counts 36 entered, describes 23 and gives response in 20. The paper starts phase II in July 2002, counts 40 entered and reports response in 36 after exclusions. Keep the versions linked provisionally. Neither summation nor guaranteed nesting is justified.
- The meeting account gives two partial responses among 20. This cannot settle whether the first 17 passed the stated interim rule on [p 1798](https://www.nature.com/articles/6603187.pdf#page=2). Timing, chronology, complete remissions and later responses matter. Even adding one response at the last planned slot leaves the final decision unchanged.
- Both versions give a maximum of nine cycles, whereas the published methods set a ceiling of six. An amendment or further treatment outside protocol could explain the difference. The earlier account also gives two people with grade 4 thrombocytopenia. [Table 2](https://www.nature.com/articles/6603187/tables/2) gives 2%, compatible with one of 44. Exclusions, missing assessments or changed grades could break the apparent link. Nothing identifies which patients were affected.

## Checks that change interpretation

1. The toxicity table percentages cannot all come from the stated 44 by simple nearest rounding. In [Table 3](https://www.nature.com/articles/6603187/tables/3), all five stomatitis grades fit 35 patients. Five and two cases of febrile neutropenia also fit the 14% and 6% cells at 35. That would allow three more in a different group to make the ten described in prose. The phase split remains unknown. On pp 1798–1799 the printed granulocyte units merit source verification before any clinical reuse.
2. The printed two-stage rule, under a common binary response definition and independent responses, gives a 10.247% false positive probability. Changing the interim minimum from three to four gives 9.478%. The distinction can disappear at the precision of the stated 0.10 target. This sensitivity analysis supplies no evidence that investigators continued incorrectly.
3. On [p 1800](https://www.nature.com/articles/6603187.pdf#page=4) the text gives P = .03 for peak intracellular triphosphate. [Table 4](https://www.nature.com/articles/6603187/tables/4) gives .02. Neither reading changes the nominal side of .05. The statistical methods specify signed ranks and the footnote uses sign-test wording. Six untied pairs give a minimum exact two-sided signed-rank P of .03125. Approximation can account for some reported values. The actual paired measurements and test implementation remain unknown.

[Checks](checks.csv) retain the original claim, competing explanations and practical limits. [Coverage](coverage.csv) records all sections, including absent figures and supplements. [Passages](passages.csv) compares all 32 references in printed order against the available bibliographic or abstract evidence and distinguishes citation leads from verified use. For example, the [Gómez abstract](https://pubmed.ncbi.nlm.nih.gov/11510035/) reports toxicities by cycle using broader grades than the comparison by patient on p 1800. Only the full cited tables could resolve that comparison. For the [identified citing paper](https://pubmed.ncbi.nlm.nih.gov/18351342/) the bibliography was accessible and the passage was unavailable. No propagation claim follows.

## Reproduction and limits

Run `python -B check.py` in this folder. It checks the ledgers, enumerates two-stage outcomes and exact signed ranks, and tests all grade distributions over denominators 1–51, allowing half-point ties either way. Dashes are treated as zero for this sensitivity test. The febrile row allows unlisted lower grades. The largest candidate denominator is all 11 plus 40 enrollees, included as a numerical stress test only. Example cycle vectors establish feasibility only.

With the named files in [the source receipt](sources.json) and lxml and PyMuPDF installed, run `python -B check.py /path/to/raw`. This also verifies hashes, publisher and PMC PDF text, [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC2361345.1/PMC2361345.1.xml), all four publisher tables, indexed meeting results and selected reference passages. URLs, retrieval times, earlier cached downloads and failed routes are in the receipt. No full papers are redistributed.

Crossref reverse update searches for the paper and 9033 returned no linked notice. The PMC file listing contained no separate supplement. ClinicalTrials.gov searches by PMID and by both agents plus sarcoma with start years 1999–2003 returned no match. The broader GEIS search and the EU register hit concerned other trials. These checks leave open unindexed records. This was an AI review.

**Next step.** Check any newly available original GEIS poster or protocol for a phase-specific accounting of exclusions, treatment exposure and toxicity. Reopen the EMC decision if identifiable clinical or research data or a substantive EMC statement surfaces.
