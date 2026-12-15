---
id: DOC-EMC-PROFILING-TABLE-TEST
title: A second test of numbered treatment tables
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether table links lead to a real clinical history when patient identity and diagnosis need separate review.
scope: A new PubMed Central search, excluding the previous 945 accessions.
audience: [external reviewers, maintainers]
---

# What does a second search of treatment tables find?

**One paper connects an author-diagnosed case to radiation after recurrence. A different paper connects a strong genetic clue to an actual drug regimen.** The latter has no verified final diagnosis of EMC. Following the same rule on another set of publications shows why a person must read the diagnosis and the meaning of the numbered columns before accepting any automated link.

The [previous table search](../../2026-12-15-emc-drug/bridge/README.md) prompted a [new test](plan.txt) using the same extraction functions. A PubMed Central search for sarcoma with disease or fusion terms and profiling language returned 715 records. Removing the 164 accessions in the previous search left 551. Of these, 512 supplied readable main articles. Of the 512, 357 contained machine-readable tables, 158 had a row with the narrow disease or gene terms and 163 had treatment language somewhere in a table.

Nine reports passed the numbered-row rule and seven had a matching number in a different table containing treatment language. Broadening the terms and allowing stars beside numbers gave the same nine reports. Removing the numeric requirement and testing only for both kinds of language in the same table produced 38 candidates. This last check also drops some cross-table matches. It surfaced [M2 with lung involvement](../differential/README.md), an earlier unresolved lead. We reviewed the nine standard flags and selected additional leads. The wider screen remains incomplete.

## Reading all nine numbered matches

| Source | What the number means |
|---|---|
| [Intracranial sarcoma series](https://pmc.ncbi.nlm.nih.gov/articles/PMC10288519/) | Tables 2 and 5 identify case 7 as EMC with recurrence at 20 days, radiation after recurrence, no chemotherapy and death at three months. Molecular confirmation is unavailable for that row. The authors explicitly place the lung metastasis in case 9, a mesenchymal chondrosarcoma. |
| [Unknown primary](https://pmc.ncbi.nlm.nih.gov/articles/PMC5538848/) | [Row 13](../differential/README.md) links a characteristic fusion and treatment, without an EMC diagnosis. |
| [BCOR series](https://pmc.ncbi.nlm.nih.gov/articles/PMC12647299/) | Table 2 lists EMC as the **submitted** diagnosis for case 1. Later pathology and molecular classification differ. Do not import the chemotherapy from Table 1 into EMC. |
| [Oral case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC10908772/) | Seven rows mix prior cases with the present case. A report of lung and brain spread after local treatment belongs to an earlier maxillary case. No new response credited from a secondary table. |
| [NFATC2 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6458862/) | EMC appears in a differential diagnosis. The tables include different lists and cannot be joined simply by row number. |
| [Poroid tumors](https://pmc.ncbi.nlm.nih.gov/articles/PMC13176066/) and [salivary tumors](https://pmc.ncbi.nlm.nih.gov/articles/PMC7765068/) | Different diagnoses with NR4A3 among tested markers. |
| [Citation ranking](https://pmc.ncbi.nlm.nih.gov/articles/PMC10727679/) and [microRNA analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6891989/) | Ranked papers and gene lists. Neither number represents a treatment history for an EMC patient. |

## What remains unresolved

[Full inventory](screen.csv) and [review labels](review.csv). Thirty-nine records lacked a usable table source through these routes. They remain missing and their metadata titles are retained. In particular, [the vulval case report](https://www.spandidos-publications.com/10.3892/mco.2019.1822) could be read separately from the publisher, outside the PMC rule. A pelvic radiation recommendation is distinct from a lung treatment result. Unread image tables, different identifiers, supplements and disease aliases limit the search. Distinct accessions can represent overlapping cohorts. The experiment measures neither sensitivity nor completeness. No new confirmed trial response follows.

Run `python -B check.py` for offline counts or supply the original file directory to verify hashes and repeat [the extraction](frozen.py). The [search and download records](sources.json) include the full query, its translation, PubMed Central identifiers, missing-source attempts and file digests. Review the remaining wider hits for therapy descriptions outside the row and search for primary follow-up of the maxillary case. All screening and source checks were AI-assisted.
