---
id: DOC-EMC-RECURRENCE-IDENTITY-20261216
title: Which chondrosarcoma was profiled in Graz?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve competing disease labels in a sequencing study and recover the corresponding published clinical observations.
scope: One report and its linked tables, two supplementary workbooks and a diagnostic comparator.
audience: [maintainers, external reviewers]
---

# Which chondrosarcoma was profiled in Graz?

**The same sample is labeled both myxoid and mesenchymal.** The balance of published evidence favors extraskeletal myxoid chondrosarcoma (EMC). Count one disputed record. A search on the supplement's subtype alone would miss the only apparent EMC and could put its molecular findings under another disease.

[Scheipl et al.](https://doi.org/10.1177/17588359211029125) profiled tumors from 81 patients operated on in Graz from October 1998 through June 2016. Methods describe central pathology review. The paper discusses profiling localized tumors at one time point. The clinical figure includes subsequent outcomes.

| Where to check | What the reader can recover |
|---|---|
| Table 1, pp 4–5 and Figure 3 legend, p 8 | One myxoid case. The legend expands EMC as myxoid. No second chondrosarcoma subtype in Table 1. |
| Figure 1, p 6 | The second column, EMC 1, uses the myxoid legend color. It shows microscopically clear margins (R0), no recorded local recurrence, distant metastasis and no recorded death. |
| Results p 6 and Table 2 p 10 | The corresponding fusion is assigned to a mesenchymal case labeled EMS. FISH reports NR4A3 involvement. FoundationOne Heme identifies the partner in EWSR1-NR4A3. |
| [S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8317253.1/sj-xlsx-1-tam-10.1177_17588359211029125.xlsx), FMI&Archer, rows 10–21 | Column A contains the same EMC 1 key as the clinical figure. Column E says mesenchymal on all twelve rows. Columns B and C each have one distinct value within that block. Row 13 has the only NR4A3 fusion in column N. |
| Results p 9, S1 rows 12 and 17 | The text associates LRP1B amplification and a SPEN alteration with EMC. Both occur in that same block. S2 compares gene coverage and supplies no second case list. |

**Clinical limit.** The clinical figure supplies no metastatic organ, date of spread, individual follow-up duration or response to treatment for this case. It cannot establish lung spread, a survival interval or therapeutic sensitivity. A negative death flag is time-limited. Keep the clinical linkage conditional on the shared key. No evidence here establishes that the discrepancy changed the patient's diagnosis or care.

**Why favor myxoid?** A different [diagnostic series](https://doi.org/10.1097/PAS.0000000000001441) (Methods and Table 2) explicitly separates eight NR4A3-rearranged extraskeletal myxoid controls from twelve mesenchymal chondrosarcomas. These labels distinguish entities even when tumors arise outside bone. FISH supports the locus only. The concordant sequencing call, clinical figure and case count strengthen the myxoid reading. No separate second patient or explicit reclassification explains the two labels in the Graz paper. A source key error remains possible. Neither pathology slides nor individual diagnostic records were independently reviewed. Keep the original label alongside a provisional myxoid annotation, with a sensitivity analysis excluding the case. Do not count twelve alterations or repeated mentions as independent errors.

## Checks on the competing explanations

The original PDF reproduces the XML discrepancy. Across 1,084 rows with a nonempty identifier, S1 contains 81 identifiers, matching the patient total. A separate denominator conflict affects two other diseases. Table 1 and Results p 10 report 25 myxofibrosarcomas and 11 undifferentiated pleomorphic sarcomas. Figure 1 and the workbook support 24 and 12. Both allocations sum to 36. Discussion p 12 and S1 agree on HGF amplification in 3/24 myxofibrosarcomas (12.5%), one also amplified for MET. No evidence identifies a specific patient to reassign. Three unrelated identifiers have multiple subject entries each. This warrants a data dictionary check and does not disprove the consistent EMC block. No merging with other Graz series or across publications was attempted.

## Verification and next step

This targeted AI check followed the initial table screen (rank 129). It is a candidate reader correction, without independent human confirmation or a literature-wide estimate. PMC8317253.1, Europe PMC record metadata and Crossref metadata did not identify a linked correction. The next numbered PMC XML returned 404, the publisher page 403 and PubMed an interstitial. These checks cannot exclude an update. Five Europe PMC citing titles were screened only. Downstream repetition remains untested.

Run `python -B check.py` for the ledger and arithmetic, or `python -B check.py ../raw` with the files named in [sources.json](sources.json) for source hashes, XML and workbook checks. With Poppler installed, the second command also renders PDF page 6 and compares the centers of five cells in the second column against the legend. Labels and column alignment require human verification.

Next, independently match Figure 1 column two to S1 rows 10–21, compare the publisher's current files and check for a public pathology or key clarification. Revisit the annotation if the key or final tumor classification is revised. The [ledger](checks.csv) links repetitions to their root issue.
