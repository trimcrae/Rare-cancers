---
id: DOC-EMC-ERRORS-PAIRS-20261216
title: Which percentages can we reconstruct from printed counts?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test two narrow checks across an entire search arm with positives and controls.
scope: 681 PubMed records, 625 with abstracts, and selected full report follow-up.
audience: [maintainers, external reviewers]
---

# Which percentages can we reconstruct?

**What readers can use.** In the [apatinib study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/), 28 people stopped treatment. The authors attributed 17 stops to progression and 11 to severe toxicity or deterioration in general condition. That second group represents **39.3% of the 28 stops**. The abstract puts 39.3% next to 11/33 and discusses severe adverse events. Eleven of 33 is 33.3%. Changing the percentage alone would still leave the outcome ambiguous. We cannot assign an adverse-event rate to the three EMC patients in this mixed study. See [response and timepoint checks](../landmark/README.md). The discrepancy was known from [earlier work](../../../literature/emc-census-2026-09-12/apatinib-2020-extraction.json).

## Two tests covering the entire PubMed retrieval

1. Look for adjacent printed fractions and percentages, including the reverse order and “out of” wording. [All matches](pairs.csv) use zero-based character offsets on the normalized title, one space and abstract. Compare with the printed precision by integer arithmetic, allowing either direction for exact rounding ties. Among 54 matches in 15 records, eight fall outside the nearest-rounding interval. Review the context before interpreting any flag.
2. Look for a percentage or “percent”, the substring “median”, and survival wording or possible abbreviations. Read the [31 matches](survival.csv) against the same-curve test. A nonincreasing curve still above 50% at a given time cannot have crossed 50% earlier. **No clear contradiction of that kind in these abstracts.** One lexical match is “paramedian”. The [13-patient surgical report](../surgicalseries/README.md) can have 51.8% survival at 60 months and a median of 61 months. The [registry conflict](../registry/README.md) requires the body of the article. This is a weak stand-alone screening method.

## What the other flags mean

The [imaging abstract](https://link.springer.com/article/10.1007/s00256-024-04800-6) pairs invasion in 11 of 16 with 68.9%. The percentage would be 68.8% at one decimal. This small discrepancy does not affect the outcome totals. Full tables remain unavailable via [previous routes](../../2026-12-14-emc-nagoya/mri/README.md). Two other apatinib flags concern the histology mix. [Individual checks](checks.csv) include results that agree.

Four flags are outside direct EMC outcomes. PubMed ranks 136, 278 and 282 are compatible with truncation of 11/12 in a mixed tissue series, 2/12 in pleomorphic liposarcoma and 41/58 in Ewing tumors. Rank 206 gives 39% for 5/13 undifferentiated pleomorphic sarcomas, which can follow rounding 38.46% first to 38.5% and then to 39%. Its EMC entry is internally consistent at 1/2. These flags have no place in a count of verified EMC errors.

## Limits and verification

The [dated plan](plan.txt) records which signal prompted the added check. Selection was informed by the examples. The pattern misses numbers in words, intervening labels, many punctuation styles, unpaired percentages, missing abstracts and results appearing only in figures or tables. No sensitivity estimate or literature-wide error rate follows. Public linked-notice checks on both focal studies found no PubMed erratum in this retrieval and zero Crossref updates on successful checks. Unlinked changes remain possible. Obtain underlying denominators and event definitions before estimating safety.

Run `python -B check.py` for arithmetic, or pass the archived pairs/raw path with search/raw beside pairs/ for extraction, text and receipt checks. The [article receipts](sources.json) include the successful retry. [PubMed source files and hashes](../search/sources.json) underlie both tests. All interpretations await human verification.
