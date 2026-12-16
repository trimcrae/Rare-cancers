---
id: DOC-EMC-TABLES-CLASSIFIER-20261216
title: How many EMC specimens matched the sarcoma methylation classifier?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
audience: [maintainers, external reviewers]
purpose: Check the interpretation and arithmetic of one diagnostic study.
scope: Six EMC specimens and the surrounding classifier tables in PMC10842611.319.
---

# Five of six EMC specimens matched

Miettinen et al. ([10.1097/PAS.0000000000002138](https://doi.org/10.1097/PAS.0000000000002138), [PMID 37921028](https://pubmed.ncbi.nlm.nih.gov/37921028/)) included six specimens with a final diagnosis of extraskeletal myxoid chondrosarcoma (EMC). Table 1 lists the available class, EMCS. **Table 2 implies that five of six specimens matched at the high cutoff and also at the broader cutoff.** Only five matches round to 83% with that denominator. The lower cutoff therefore added no true positives under a cumulative interpretation. The sixth specimen may have received a different label or no match.

The two 100% entries under specificity answer a different question from sensitivity. The authors explicitly measured positive predictive value (PPV) in Methods P7 and Results P10. Of the specimens called EMC, how many had that final diagnosis? With five correct matches, even one false match would reduce PPV to 83%. Thus 100% implies **five correct calls out of five** under the stated formula. These are inferred counts. The study supplies neither individual scores nor an EMC confusion matrix.

Conventional specificity asks what proportion of specimens without EMC avoided an EMC call. The two measures could both equal 100% in a fully scored series with no false positives. The two columns supply no true-negative count. Counting every non-EMC specimen in the nominal analysis as negative would give 535 using the narrative flow or 526 using the table total plus the same 142 comparators. Neither count is established. These small, selected case series cannot establish perfect discrimination in practice.

Most specimens came from diagnostic consultations, supplemented by typical examples. The final diagnoses could incorporate classifier results and additional testing (P6–P9). Table 2 uses a revision mark where the classifier prompted a diagnostic change. There is no such mark for EMC. Independent adjudication, NR4A3 confirmation, donor independence and the individual scores are unknown. These data cannot establish patient outcomes or comparative treatment benefit.

## Which numbers agree?

Use the [PMC author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842611/), with XML paragraph IDs and table rows numbered from one including each header.

* T1 has 62 non-control entries plus three controls. EMC is row 29. T2 row 15 lists six cases separately from the five mesenchymal chondrosarcomas in row 28.
* Results P10 describes 399 classifier-covered cases in T2. It adds 142 cases outside the classifier for PPV and excludes 74 unclassified and four inadequate samples. That accounts for all 619. The 43 T2 rows sum to **390**, agreeing with the table foot P55 and leaving a gap of nine relative to P10. Row 10 has a missing opening parenthesis but displays 10. The ten revision marks identify revised diagnoses within rows. They cannot explain nine additional cases. P22 separately describes seven desmoids versus ten in T2, which would widen the gap if substituted. The evidence does not establish the intended overall denominator or locate any gap in EMC.
* P7 defines high scores as at least 0.90 and overall sensitivity using all scores at least 0.30. The T2 header and P508 use an underlined greater-than sign. Plain text can lose that underline. T3 explicitly includes 0.90. We found no basis to assert a boundary error. However, the last parenthesis in P7 restricts all PPV matches to below 0.90. That lower-only reading would leave zero correct EMC calls and a PPV of zero or undefined. The cumulative interpretation fits the EMC row.

## Checks across the other diagnoses

These are checks of the mixed table. They do not overturn the EMC row.

[Numeric inputs](inputs.csv) preserve all T2 and T3 rows as counts and percentages without diagnostic text. We allowed rounding within half a percentage point including either tie. Each sensitivity must arise from an integer numerator. Conditional on such a numerator, each PPV needs an integer number of predicted positives between one and 619. This deliberately broad upper bound favors reconciliation. We did not test PPVs in rows 24–25 against individual rows because the footnote pools these liposarcoma classes. Repeated matches, a different reference set, nonstandard rounding or unstated exclusions could change these tests.

| Test | Result |
|---|---|
| Sensitivity | T2 rows 22, 23 and 25 cannot produce the displayed any-match values from 8, 9 and 17 specimens. The other sensitivity cells allow an integer numerator. P25 reports five high lipoma matches, while 13% implies one. P27 supports six high myxoid liposarcoma matches in nine, yet the any-match percentage is lower. |
| PPV given feasible sensitivity | No denominator works for high and any in rows 9, 31 and 42, high in row 40, or any in rows 27 and 29. For example, seven true positives in row 9 would yield 78% with nine predicted positives or 70% with ten. Neither gives 75%. |
| Zero PPV | Row 30 and P17 support two neurofibroma matches. To round PPV to zero would require at least 400 calls. The other arithmetically feasible rows alone require at least 249 correct calls. That exceeds the study size under one mutually exclusive call per specimen. |
| Undifferentiated sarcoma | T3 row 2 reproduces T2 row 43 sensitivities from 30 high and 41 total correct matches among 55. T3 rows 4–37 give 76 overall spurious matches and 33 high versus 76 and 34 in row 38. The T2 PPVs require denominators of 51 high and 91 or 92 overall. Including or omitting the superficial and unclassified groups independently gives 60–69 high and 107–126 total calls. Even changing the high count by one does not close the gap. P23 refers to low matches, so scope remains unresolved. |

## Evidence and limits

This AI review targeted a known discrepancy. It tests internal reporting in one manuscript. It cannot estimate error frequency or classifier performance across studies. [Checks](checks.csv) separate compatible results and open questions. [Sources](sources.json) records 16 December 2026 retrievals, hashes, search paths and failed routes.

* Evaluated the XML and PMC HTML of NIHMS1938376. Both show the same EMC entries and conflicting totals. They represent one manuscript. No linked correction was identified in PubMed, Crossref updates or Europe PMC title results. The final journal text could not be verified. The PMC PDF returned a preparation page and SD1 returned an access challenge. P8 describes SD1 as antibody methods. The archive listed no separate scores. PubMed links, GEO and DataCite searches found no linked specimen data. These searches do not rule out unlinked data.
* Screened 48 OpenAlex citing titles for notices and related analyses. [10.1186/s12885-024-13159-9](https://doi.org/10.1186/s12885-024-13159-9) repeats low specificity for two other entities in the paragraph citing reference 38. [10.1007/s00432-026-06494-w](https://doi.org/10.1007/s00432-026-06494-w) discusses other diagnostic limitations in Par24 and Par31. Neither passage supplies an EMC breakdown. Wider full-text citation tracing, abstracts without verified full texts and review leads in the source log remain pending.
* Keep this internal check in the reporting catalogue. Defer any stand-alone performance claim. Reopen with journal tables, a correction or specimen-level diagnosis, match and exclusion data. Before wider interpretation, complete public evidence coverage, assess cohort overlap and obtain human review.

From this directory run `python -B check.py` for numeric checks. With the local archive use `python -B check.py ../raw` to verify hashes, re-extract both tables and check source metadata. Archive files remain outside the repository. The scripts verify arithmetic and source anchors. Interpretation and access assessments are AI judgments.
