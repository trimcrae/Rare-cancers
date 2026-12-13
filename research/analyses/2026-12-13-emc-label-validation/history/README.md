---
id: DOC-EMC-ONCOTREE-HISTORICAL-REPLAY
title: Could changes in the cancer dictionary explain the conflicting labels?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test the stability of the public study's label discrepancy under historical cancer vocabularies.
scope: All 42,714 aggregate records in msk_ch_2023 evaluated under 27 dated OncoTree dictionaries and one legacy edition.
audience: [external reviewers, maintainers]
---

# Could changes in the cancer dictionary explain the conflicting labels?

**The ten records with code EMCHS and detailed label Ewing Sarcoma fall on separate branches in all 27 dated OncoTree versions examined.** The same holds in the additional legacy version. Vocabulary changes matter for the study-wide count. Most of that difference comes from losing the ability to interpret older glioma labels.

## Which historical version fits the dates?

The [sample table](https://github.com/cBioPortal/datahub/blob/23a44f95c045d1d40de439ee6426eeaf2595e161/public/msk_ch_2023/data_clinical_sample.txt) was in Datahub on June 17, 2024. The [OncoTree news page available then](https://github.com/cBioPortal/oncotree/blob/e1f4f1e27e2c41e83a88aeaa6db68dabdd706c73/docs/News.md) identified November 2, 2021 as the latest stable release. The [taxonomy in that repository snapshot](https://github.com/cBioPortal/oncotree/blob/e1f4f1e27e2c41e83a88aeaa6db68dabdd706c73/resources/rdf/oncotree-taxonomy-2021-11-02.rdf), the [stable file in March 2025](https://github.com/cBioPortal/oncotree/blob/57de8674deb8f0e5ba0219b9ae80e1dee57d201a/web/src/main/javascript/latest_stable.json) and the [archived November 2021 tree](https://github.com/cBioPortal/oncotree/blob/5d84ef0fd1dc8388f8bccb4f00baa5047f61d56a/trees/oncotree_2021_11_02.json) agree on all 884 non-root code, name and parent combinations. This supports the choice of historical comparator. We cannot tell which dictionary or transformation the importer actually used.

We checked all [27 dated dictionaries](https://github.com/cBioPortal/oncotree/tree/5d84ef0fd1dc8388f8bccb4f00baa5047f61d56a/trees) from June 2017 through November 2026 and the undated legacy 1.1 file. We excluded undated development and candidate builds. These are versions of one vocabulary and largely share their content. They are not independent cohorts. The November 2026 version matches all 898 non-root terms in the [portal dictionary used previously](../../2026-12-13-emc-cohort-labels/labels/terms.json).

## Repeating the comparison

We held all [532 observed combinations](../../2026-12-13-emc-cohort-labels/labels/cross-tab.csv) fixed, weighting by record count. A row is eligible if its code exists and its exact detailed label identifies exactly one dictionary term. A different-branch pair means neither term is the other or its ancestor. The [plan](plan.txt) predates extraction of historical results. Counts exclude ambiguous names even if the observed code is one of the alternatives.

| Classification | November 2021 | November 2026 |
|---|---:|---:|
| Total input records | 42,714 | 42,714 |
| Missing code or label | 412 | 412 |
| Code unavailable in version | 0 | 1,097 |
| Name absent after requiring a valid code | 1,337 | 2,029 |
| Ambiguous name | 606 | 606 |
| Eligible | 40,359 | 38,570 |
| Same term | 23,407 | 22,579 |
| Detailed label broader than code | 212 | 211 |
| Detailed label narrower than code | 2,977 | 2,782 |
| Different branches | 13,763 | 12,998 |

**Among the same 38,570 records interpretable in both versions, 12,997 point to different branches in both.** One additional record flags only in the recent version. Angiocentric Glioma (ANGL) used to sit under Miscellaneous Neuroepithelial Tumor (MNET), its displayed description. [The October 2025 revision](https://github.com/cBioPortal/oncotree/blob/5d84ef0fd1dc8388f8bccb4f00baa5047f61d56a/web/src/main/javascript/docs/news.md) moved ANGL to a different parent. This is a direct counterexample to treating every flag in the latest vocabulary as a historical error.

Another 1,789 records were interpretable only in the historical version. All had broad category Glioma and detailed label Glioblastoma Multiforme, a term removed in the same revision. Of these, 766 formerly pointed to a different branch, 828 matched exactly and 195 had a narrower detailed name. They become unresolved instead of being corrected. Across the 38,343 records eligible under every dated version, 12,882 remain on different branches throughout.

[All versions](versions.csv) · [Paired transitions](transitions.csv) · [Combinations changing status](changes.csv) · [Common coverage](common.csv)

## Additional checks after seeing the results

- **Ambiguity.** The [606 ambiguous detail names](ambiguity.csv) are Embryonal Carcinoma or Choriocarcinoma. In both compared versions, all possible name matches lie on a different branch for 517 of those rows. For 89 rows at least one interpretation gives the same term or an ancestor pair. None enters the main numerator or denominator.
- **Commas.** For all 42,302 records with a detailed label, the broad name matches the 2021 code's mainType exactly. The 409 records with a broad name and no detailed name show “Skin Cancer” or “Peritoneal Cancer”, each matching the text before the first comma in the expected broad name. Three more records lack both name fields. All 1,337 nonempty detailed labels missing from the historical dictionary match a name in their broad category if “, NOS” is appended. This [pattern](commas.csv) suggests testing for lost text at delimiters, but cannot establish the cause. We left the fields unchanged.
- **Order.** If one diagnosis were simply copied from the first or last term under each broad category in the [stable JSON traversal](order.json), the selected detailed name should match that position. We walked the children in file order, visiting parents first and grouping terms by mainType. In 37,680 records the label occurred in that group but matched neither endpoint. The [counts](order.csv) rule out a universal first or last rule in this ordering. Other orderings or import procedures remain possible.

## Reproduction

Run `python check.py` from this folder with Python 3.12. The [historical changes](edits.json) reconstruct the dictionaries backwards from the saved November 2026 terms. Supply `--prior PATH` for an alternative location of the earlier labels directory. Use `--fetch` for the original public dictionaries and release notes, or `--raw PATH` for local files named by the keys of [the source records](sources.json). The checks compare the independently parsed historical RDF and JSON files and validate hashes. The analysis describes the agreement of data fields. It cannot identify a correct diagnosis, a treatment effect or an error in the source study's published outcomes.
