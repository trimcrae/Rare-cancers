---
id: DOC-EMC-LANDMARKS-WOUNDS-20261216
title: How many patients developed a major wound complication?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test the denominator and disease attribution in a surgical cohort and later reviews.
scope: The 2022 Tübingen series, its references, and selected downstream passages.
audience: [external reviewers, maintainers]
---

# Two ways to recover the wound count

[Potkrajcic and colleagues](https://link.springer.com/article/10.1186/s13014-022-02166-4) included **at least three people with extraskeletal myxoid chondrosarcoma (EMC)** in a single-center series of 74 adults treated with surgery and radiation for localized soft tissue sarcoma in 2011–17. The [combination screen](../../2026-12-16-emc-combination/) rank is 44. [Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9768905.1/PMC9768905.1.pdf#page=3) lists “Extrasceletal myxoid chondrosarcoma” for 3 of 39 patients with lower extremity tumors, a category including the groin. The overall histology list pools 21 under Other. Molecular confirmation, any further EMC cases, timing, drug use and outcomes for these three cannot be resolved. Staging included a lung scan. Lung metastasis and response cannot be inferred.

[Results and Table 2, page 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9768905.1/PMC9768905.1.pdf#page=6) give **21 patients and 24.3%**. With 74 patients, 21 means 28.4%. Two separate partitions support **18 of 74 (24.3%)** if their margins are accurate.

* By site, 14 lower extremity, one upper and three trunk sum to 18.
* By timing of radiation, the only counts that round to 31.8% of 44 before surgery and 13.3% of 30 afterward are 14 and four.
* The three-site exact test gives the reported .054. Among possible totals from 14 through 49 given the lower subgroup, only 18 can reproduce all five published tests for size, depth, concurrent chemotherapy, hyperthermia and sequential chemotherapy under the tested assumptions.

These are numerical cross-checks within one paper. The patient count needs source confirmation. [Table 3, page 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC9768905.1/PMC9768905.1.pdf#page=8) distinguishes 14 lower patients from 30 complications. Any number of the three identified EMC patients from zero through three could be affected. **The percentage cannot estimate risk for EMC.**

## What changes with the analysis?

[The exact tests](fisher.csv) show how much depends on the denominator and tail. We enumerated fixed margins, calculating the one-sided probability in the observed direction and the two-sided sum of probabilities no larger than that observed. The methods name Fisher's test without specifying the tail. Selecting a tail after observing the data would invalidate confirmatory inference. Here the purpose is to identify compatible calculations.

* For any major complication in the lower group, 11/24 before surgery versus 3/15 afterward yields .097 one-sided and .171 two-sided. Only the former meets the authors' trend definition. Infection, 8/24 versus 0/15, remains below .05 either way. The whole-group any-complication values are .059 and .098.
* Two pairs of printed percentages in Table 2 fit 73 people. Another pair, 2/74 labeled 2.4%, fits neither 73 nor 74. Keeping the subtype counts fixed and reducing the upper extremity denominator by one reproduces all 18 site-versus-rest subtype probabilities allowing either convention per row. No other single site reduction does. Using 44 versus 29 reproduces all six whole-group timing probabilities for subtypes directionally. Infection 10/44 versus 1/29 then gives 22.7% versus 3.4% and .022 as printed. With 30 the latter is 3.3%. Both two-sided comparisons remain below .05.
* This sensitivity exercise estimates no actual exclusion. Whole-group timing subtype counts in the replay are compatible allocations using site totals, lower counts and published tests. The age analysis similarly allows incompatible nested counts if all 74 were evaluable, yet can fit if only 73 were. An interrupted postoperative course is reported without any link to missing data.
* Only distant metastasis-free survival among four outcomes in Figure 2a shows a nominal difference by risk burden. Three curves are displayed despite a grouped comparison in the caption. Figure 2b and Table 1 support higher use of preoperative and combined treatment in the highest-risk group. Treatment selection, sparse events, multiple tests, uncertain risk coding and missing adjusted results preclude a causal safety or survival conclusion.

## Follow the claims

[The EMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#CR92) cites this paper for trunk EMC. The explicit EMC entries are in the lower extremity column. Remove this source as direct support for the trunk claim while evaluating [Wang, the other citation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9052449/), separately. [A review of surgical complications](https://pmc.ncbi.nlm.nih.gov/articles/PMC11353844/) lists 36 under female percentage in Table 1. The original gives 36 women or 48.6%. Its 58.1% corresponds to concurrent chemotherapy, which could be given on either schedule. Table 2 converts follow-up from years to months correctly but recasts disease-free survival as recurrence-free survival.

The original also says [a randomized trial](https://pubmed.ncbi.nlm.nih.gov/12103287/) showed no survival difference. The cited abstract reports slightly better overall survival with preoperative radiation, p=.0481. This was a secondary outcome. The primary comparison concerned wound complications within 120 days of surgery. Preserve trial populations, outcomes and follow-up.

[Passages](passages.csv) map 45 references and the 23 citing records retrieved through OpenAlex. These are bounded source checks. Grouped citations, inaccessible passages and partial abstract evidence cannot establish transmission. One [later report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13395846/#CR30) strengthens the timing claim to a significant independent wound risk. The index reports only a trend for any wound and supplies no adjusted estimate for that claim. A [German dissertation](https://open.fau.de/bitstreams/6f8cc3ed-b277-4e1e-b797-dec89fc5f7a4/download) reproducing the hyperthermia paper is a version link. A targeted PubMed search for institutional overlap returned 73 leads. [SarkoLife](https://pmc.ncbi.nlm.nih.gov/articles/PMC11708100/) has one explicit EMC and a possible shared year in 2017. Patient overlap remains unknown. Do not pool.

## Verification and next step

[Coverage](coverage.csv) maps the 11 pages, all sections, three tables, four figures, results and supporting evidence to [checks](checks.csv). Only selected claims were assessed in the two later reviews. Publisher and PMC PDFs matched byte for byte. No supplement or public correction surfaced in the publisher, PMC inventory, PubMed metadata or Crossref update check. The paper describes data access by request. No patient records were available. AI assessment only, independent human review pending.

Run `python -B check.py` with SciPy. For original downloads use `python -B check.py DIRECTORY` with PyMuPDF and the files under their keys in [sources.json](sources.json). Hashes apply to the saved responses. Live indexes can change. The PDF check uses plateau heights for the lower curves after visual inspection at five years, and vector heights for Figure 2b in points per patient. The tallest right bar is clipped. Its count of 33 is inferred from 49 minus 16 and checked against the printed probability. The script tests compatibility with displayed values. It cannot regenerate survival curves or establish the authors' actual analysis set.

First have an independent reader reconstruct Table 2 from the site and timing margins and check whether any documented missingness explains the apparent denominator of 73. Then check Table 1 against the EMC review's location citation, preserving uncertainty for other sites. Refresh the public correction record before synthesis.
