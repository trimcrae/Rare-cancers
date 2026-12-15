---
id: DOC-EMC-LUNG-RETRIEVAL
title: Recovering EMC lung radiation reports missed at screening
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test which screening decisions conceal lung treatment reports and how readers can recover them.
scope: Two historical searches and all displayed studies in one lung treatment review.
audience: [external reviewers, maintainers]
---

# Finding treated patients when the title omits the diagnosis

**Both lung radiation reports were already in our search results.** One lists five patients with extraskeletal myxoid chondrosarcoma (EMC) and the other lists one. The earlier lung screen set both aside at the title stage. A separate drug study screen had already noticed the second report. It was appropriate to exclude it from the drug question. That exclusion was worth revisiting for radiation.

| Where to look | What the report supports | What remains unknown |
|---|---|---|
| [Longhi et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/#cancers-16-03593-t002) | Five patients had EMC in a cohort treated with focused radiation to lung metastases. [Earlier source check](../2026-12-15-emc-bone/mixedbone/README.md) | Which lung nodules shrank in the EMC group. The mixed results also use different units for patients and nodules. |
| [Novikov et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10073839/) | One patient with EMC appears in the lung irradiation column. [All four supplements](../2026-12-15-emc-bone/sabr/README.md) concern immune measurements. | The patient's tumor response, pretreatment growth and duration of lung control. |

These are two previously identified reports of treatment. Neither establishes how often radiation works in EMC. Do not combine these people with surgical cohorts or count immune measurements as tumor responses.

## A small change to screening

The [lung inventory](../2026-12-13-emc-lung-outcomes/search/discovery.csv) contained 646 distinct PubMed Central records. We filled 54 empty titles from the [subsequent check](../2026-12-13-emc-clinical-search/titles/review.csv). Of the 646, 55 have a matching ID among the [65 earlier decisions](../2026-12-13-emc-lung-outcomes/search/decisions.csv). This includes six initially assessed from archived abstracts. We tested the remaining 591 titles separately.

| Words in title | All 646 | Additional records among 591 |
|---|---:|---:|
| Lung, lungs or pulmonary | 32 | 28 |
| Radiation terms | 11 | 8 |
| Either group | 41 | 34 |
| Both groups | 2 | 2 |

Radiation terms were radiation, stereotactic, SBRT, SABR and words beginning with radiotherap or irradiat. Whole words were matched without regard to case. Counts refer to records. One entry combines many poster titles. We matched the complete stored field and shortened just its display in the [34-record reading list](titles.csv).

**We chose these terms after seeing the examples.** Both matches are real, but this cannot estimate sensitivity or predict the yield of a future search. Removing the lung requirement from a search for stereotactic, SBRT or SABR adds [a third mixed sarcoma report](https://pmc.ncbi.nlm.nih.gov/articles/PMC8848098/). Its earlier exclusion as a real-world radiotherapy series resolves neither the histology nor the site for our purpose. In a different, partly overlapping [945-record trial inventory](../2026-12-13-emc-trials/survey/frame.csv), the combined rule retrieves Novikov and [a pediatric study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11127211/). The pediatric paper had no match in the prior disease text screen. That result is insufficient to classify its patients.

### The same files give different results

1. Both radiation papers appear in the [626-record lung search](../2026-12-13-emc-lung-outcomes/search/queries.json) before adding spelling variants. In [separate disease searches](../2026-12-13-emc-clinical-search/search/searches.json), the quoted full name in PubMed Central finds Novikov. Broader terms also find Longhi. Neither PubMed result list contains either PMID or any of the 58 included review PMIDs. These are dated query results. Database contents and query translation can change.
2. The [second scan](../2026-12-15-emc-bone/mixedbone/screen.csv) and the lung inventory share 152 identifiers. For 89, the URL and nonempty SHA-256 file fingerprint agree. One has no XML body. Among the other 88, 13 had a lung decision. Of the 75 without one, 50 matched in the body, **11 more matched after expanding the fields and changing spacing**, and 14 did neither. Both radiation reports are among those 11. The [scan code](../2026-12-15-emc-bone/mixedbone/check.py) tests tables, figure captions and separately stored material together. The effect of spacing alone is unresolved. Missing or different hashes do not prove that an article changed.
3. Nine of the 11 already had identical files and positive content flags in the trial search. Its [parser](../2026-12-13-emc-trials/survey/check.py) included separately stored tables and spaced text. See the [trial decisions](../2026-12-13-emc-trials/survey/decisions.csv), [other exclusions](../2026-12-13-emc-trials/survey/extra.csv) and [later review](../2026-12-13-emc-validation/reread/assessments.csv). The two absent from the trial inventory are Longhi and [a profiling study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7761870/) with uncertain diagnosis and irradiation site. A search hit, a confirmed diagnosis, treatment and response each require a separate check.

[All 30 expanded-field flags](flags.csv) retain the original drug-screen reasons, including possible false positives. Fourteen occurred in the lung inventory, including the 11 with identical files and three with archived titles. A blank hash comparison means no corresponding inventory row. Zero means that equality of nonempty hashes was not established. The [REGOSARC analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7763753/) illustrates the need to retain later reassessments. A pooled histology entry cannot assign a best response.

## Why readers following a review may miss the relevant papers

In the [Kretzschmar review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) we compared the [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx) with the final reference list. What happens if a reader selects relevant rows and looks up only those numbers? We counted both direct matches and papers found anywhere in the selected set, even under another name. Each paper is identified by PMID.

| Selection | Rows | Number correct on its own row | Intended papers found anywhere in the set |
|---|---:|---:|---:|
| All displayed studies | 53 | 4 | 52 |
| Chondrosarcoma mentioned | 18 | 2 | 7 |
| Of those, with surgery | 10 | 0 | 2 |
| Of those, with focused radiation | 9 | 2 | 5 |
| Of those 18, also mentioning myxoid | 2 | 0 | 0 |

Sambri appears in both treatment groups. The 18 entries are **possible sources**. Each needs primary verification for EMC. Selecting only the two myxoid rows loses both Tetta and Schur. Selecting all 18 recovers Schur through Lin's number. The Longhi number is correct, but its review entry loses the specific EMC name.

Six printed numbers lead to a different mix of treatment columns. Four rows showing only radiation lead to surgery-only rows. For instance, [Lee 2023](https://pubmed.ncbi.nlm.nih.gov/37061679/) is number 32. Its row points to [Ahmed 2022](https://pubmed.ncbi.nlm.nih.gov/34992029/) at 33. These are the review's displayed arms. This test cannot establish all treatments in each primary report or what the reviewers used in their calculations. The [prior audit](../2026-12-15-emc-bone/rad/README.md) found agreement between the main paper and its named figure on both critical exclusions.

**Repair.** Within the 58 included papers, a unique first surname resolves 44 of 53 rows. Use year to resolve the other nine. For the 18 candidates the split is 14 and four. The result agrees with all publisher XML matches and the [previous lookup](../2026-12-15-emc-bone/rad/lookup.csv). Requiring an exact year for every row misses Charrier because of online and print years. The check lowercases surnames and removes the prefix “da Silva ”. This rule was tested within this bibliography only.

**Challenge.** Seven recovered papers is typical for a selection this size. Among all 18-row subsets the mean is 6.69. Matching the treatment mix of nine surgery-only, eight radiation-only and one dual-arm row gives 7.50. The problem is that small selections lose papers even when the entire list looks nearly complete. The chondrosarcoma subset is close to average under both checks.

[18 paired links and review status](leads.csv) · [Retrieval counts](scores.csv) · [Exact comparison counts](controls.csv) · [Methods and verification](methods.md)

## Decision and next check

Keep the [standalone retrieval paper shelved](../2026-12-13-emc-clinical-search/README.md#research-decision) and the clinical letter unchanged. This analysis shows how to find treatment records. It supplies no new measured lung response. A separate correction could use Lee and Schur as verifiable examples after human checking.

With primary access, start with the real-world radiotherapy study above. Check whether its table links a confirmed EMC case to a treated lung lesion, dated sizes before and after treatment, and new disease. Then compare [Frakulli 2015](https://pubmed.ncbi.nlm.nih.gov/26408729/) with the [Salvi meeting abstract](https://doi.org/10.1016/s0167-8140(15)41335-0) and Longhi by institution, enrollment dates and treatment courses. The [meeting metadata](../2026-12-15-emc-bone/rad/meeting.json) name Salvi first, Frakulli second and Longhi third. Shared authors do not prove overlap. Keep Tetta 2021 distinct from the earlier 71-person study unless linked. Complete the pending rows before considering any claim about how often EMC outcomes are missing.
