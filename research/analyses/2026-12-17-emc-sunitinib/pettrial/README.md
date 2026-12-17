---
id: DOC-EMC-SUNITINIB-PETTRIAL-20261217
title: What do the interim sunitinib reports tell us about the one participant with EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Compare the interim reports, article, plots and trial record, including explanations that would overturn apparent conflicts.
scope: George 2009 and the linked 2008 ASCO clinical and metabolic abstracts.
audience: [external reviewers, maintainers]
---

# The 21 people on the scan plot cannot be identified with the 21 people in group B

[George et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716937/#T1) documents one assessable person with extraskeletal myxoid chondrosarcoma (EMC). The two earlier meeting reports give an opportunity to narrow what happened to that person. **Either short-term stability or progression still fits the public evidence.** The sole confirmed partial response was in desmoplastic small round cell tumor. Table 3 names every diagnosis with control lasting at least 16 weeks and omits EMC. No result assigns the EMC case to the metabolic scans or identifies a lung lesion. The clinical decisions used anatomical scans and clinical information.

This extends the [16 earlier checks](../../2026-12-16-emc-landmarks/sunitinib/checks.csv) and [figure work](../../2026-12-15-emc-linkage/george/README.md). [Checks](checks.csv) report agreements and open questions separately. Repeated checks under the same issue do not count as independent errors. [Coverage](coverage.csv) spans the complete public article, including every display and the full bibliography. Independent human review is pending. The two abstracts remain partial. The indexed texts do not establish interim EMC enrollment or any secondary EMC claim. Original layouts and associated meeting material remain unverified.

## A test of whether the January cohort fixes the answer

[Keohan et al., ASCO 10533](https://doi.org/10.1200/jco.2008.26.15_suppl.10533) and [Van den Abbeele et al., ASCO 10529](https://doi.org/10.1200/jco.2008.26.15_suppl.10529) name each other's reports. They agree on a January 2008 cut, 41 participants and 21 PET assessments. Count one trial across reports. The journal article says accrual continued to March 2008.

- The clinical abstract has 20 in A and 21 in B. Only 39 have results, 20 in A and 19 in B. Six B patients were stable at best and one had a partial response. Their listed diagnoses do not include EMC. Twelve other results and two pending patients remain in B. Even if all 21 people in B were unchanged, the EMC case could have been pending in January.
- To test that possibility, freeze all 39 available best results and treat the unlisted ones as progression. The 11 stable in A, six stable in B, one response and 21 progressions leave four further stable cases and five progressions among nine later results to match the [registry totals](https://clinicaltrials.gov/study/NCT00474994?tab=results). Two later stable chordomas suffice to extend the two interim stable chordomas to four. Either, both or neither pending B result could be stable under these margins. These are feasibility examples under assumptions.
- Even the unchanged roster is uncertain. If the 41 treated by January are included among 52 eventually treated and no one changed A/B assignment, up to four of the early 21 B participants could have been replaced in the final assessable set. There were four treated but unassessed overall. The untreated enrollee must be outside the initial 41 under these assumptions. Matching group sizes cannot identify people.

## Three comparisons to preserve for replication

| Compare | Finding | What could change the interpretation |
|---|---|---|
| 10529 Methods, article Assessments p. 3155 and Figure 2 p. 3158 | In the indexed abstract a fall or rise of exactly 25% qualifies as response or progression respectively. The article assigns both boundaries to stable disease. All 21 person-level bars avoid the dashed lines. Ten fall beyond the response threshold. The closest bar edge is about 0.69 PDF points from a rule. | Check original meeting typography, unrounded target values and analysis code. No patient reclassification is shown. There is no lesion-level plot to test for ties among 86 lesions. |
| PET timing and totals | Both abstracts support imaging near two weeks. The registry defines a cycle as 28 days, at odds with the full Results wording after one cycle. All 21 results and both sets of response totals appear already in January. | The article describes 24 scanned. Recover exclusions, exact scan dates and case linkage. Equal totals cannot identify the three missing comparisons. |
| Figure 1B p. 3157 and Table 3 p. 3156 | Group B has no visible progression-free survival drop near the 28-week progression stopping time for liposarcoma. The last visible drop is near 16 weeks and the last censor near 24. The 24-week surgical choice was in A. The only visible A censor is near 16. | Check time zero, last negative scans, progression dates, cutoff, colors and original assignments. Time on study and follow-up can end on different dates. A censor retains prior follow-up. No suggestion to delete a person. |

The [PDF](https://europepmc.org/articles/PMC2716937?pdf=render) replay uses both panels' vector steps, original group sizes 21, 21 and six, one person per visible censor mark, no delayed entry and an absolute survival tolerance of 0.006. Calibrating the three- and 12-month ticks yields a pooled median near 1.8 months as printed. The compatible fit gives 34 events, nine visible censors and five still in observation at the displayed limit. Varying month length from 30 to 31 days leaves the group B gap. The gray chordoma curve does drop near the reported 51-week progression. These are conditional reconstructions. Coincident censors and unreported event rules could change them. The number with progression as *best* response can be lower than the number who eventually progressed.

## Cautions outside the EMC result

- The article and registry describe overall survival as an objective. Neither gives an overall survival result. The registry eventually posted one pooled response measure. Trial completion followed publication. This comparison cannot establish selective omission.
- The safety table lacks a separate row for the reported other leukopenias, despite its inclusion rules. Check pooling, units and attribution before adding any counts. Serious event categories in the registry can overlap. They cannot fill that row.
- [Reference checks](references.csv) distinguish source support from claim truth. The [2002 IARC catalogue](https://publications.iarc.who.int/Book-And-Report-Series/Who-Classification-Of-Tumours/Pathology-And-Genetics-Of-Tumours-Of-Soft-Tissue-And-Bone-2002) gives third edition, volume five for reference 1. The [fifth edition](https://publications.iarc.who.int/Book-And-Report-Series/Who-Classification-Of-Tumours/Soft-Tissue-And-Bone-Tumours-2020) is from 2020. This corrects the edition only.
- In the Discussion comparison citing 38–39, the [sorafenib abstract](https://doi.org/10.1200/jco.2007.25.18_suppl.10001) explicitly reports no partial responses in synovial sarcoma. The [later article](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/) describes minor change without an objective response in that subgroup. Recover the original pazopanib presentation before adjudicating the combined claim. The [other sorafenib trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC3576704/) illustrates how tumors can change in density while remaining stable in measured size. None of these comparisons establish an EMC benefit.

## Replay and next evidence

Run `python -B check.py` here for the arithmetic, display and ledger checks. `python -B check.py /path/to/raw` adds source hashes and parsing with PyMuPDF and lxml. [Receipts](sources.json) give exact URLs, keys, cached retrieval dates and failed attempts. The figure extraction extends the earlier George replay. [Coordinates](plots.json) are derived from the same archived PDF. The earlier indexed ASCO texts were reconstructed from OpenAlex word positions and identifiers compared with Crossref. No linked public correction was found in the records checked. Publisher denials and a metadata-only PMC XML response leave possible extra files unverified. No separate supplement is indicated in the public article reviewed.

Next seek an original meeting PDF or public trial supplement specifying the group B roster at each cutoff, pre-restaging exclusions, PET assignment and reasons for missing paired scans. Have a second reader compare both threshold rules and trace the color-specific progression and censor marks against Table 3 before treating any timing mismatch as an error.
