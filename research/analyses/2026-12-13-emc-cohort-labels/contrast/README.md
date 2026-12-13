---
id: DOC-EMC-DATAHUB-HIERARCHY
title: Are incompatible labels common in the other studies?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test the index study against the same hierarchy across study files and live alternatives.
scope: 466 pinned data files and 41 live API comparisons kept separate.
audience: [external reviewers, maintainers]
---

# Are incompatible labels common in the other studies?

**The 2023 blood study has the largest count of records flagged, but other studies can have a higher proportion.** We looked for two recognized terms in different branches of the same vocabulary. The [first comparison](../scope/README.md) instead asked whether many codes shared one name. Both issues matter. A study with a single code could never be flagged by that earlier condition.

| Source | Studies examined | Studies with eligible records | Studies with any flag | Largest count in one study |
|---|---:|---:|---:|---:|
| Index file, msk_ch_2023 | 1 | 1 | 1 | 12,998 of 38,570 |
| Other pinned files | 465 | 409 | 10 | 108 of 108 |
| Live API for missing files | 41 | 39 | 0 | 0 |

The 465 other files had 134 flags across 231,448 eligible rows. Eleven of the 466 files, including the index file, therefore had any flag. The 41 live checks had 80,611 eligible rows. Files may overlap or include models. These counts describe database entries. They cannot be interpreted as rates of misdiagnosis.

The largest other count was in [lusc_cptac_2021](https://github.com/cBioPortal/datahub/tree/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/lusc_cptac_2021), with LUSC and the name Lung Adenocarcinoma in 108 entries. [bladder_columbia_msk_2018](https://github.com/cBioPortal/datahub/tree/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/bladder_columbia_msk_2018) includes seven upper tract codes with bladder labels and seven bladder codes with upper tract labels. Even unchanged totals could conceal changes to which records get selected. Small counts elsewhere merit individual checks before attributing any discrepancy to curation. Terminology versions, ambiguity and intentional grouping can all affect results.

Of the 43 other pinned files with at least 1,000 eligible rows, none had more than 0.10% flagged. Among 244 with at least 100 eligible rows one reached 100%. The seven live comparisons with at least 1,000 eligible rows had no flags. Do not select a cutoff to exclude a counterexample.

## What the script does

For both data sources we uppercased values and collapsed whitespace. A code must exist in the [dictionary](../labels/terms.json), and the supplied name must resolve uniquely. We ignored unrecognized and ambiguous terms in determining disagreement and show their counts separately. Matching terms and terms related as ancestor and descendant do not count as flags. We never infer a replacement label. A clean result also cannot establish that either field is correct. These rules were recorded [after the initial case and control checks](plan.txt).

Run `python check.py` to verify the [aggregate counts](studies.csv). Add `--raw DIR [DIR ...]` with the 466 sample tables named as described in the [file comparison](../scope/README.md) to recompute those counts and reuse the 41 [API frequency tables](../api/counts.csv). The API checks have their own source replay.

You can screen an additional tab-delimited sample file locally with `python check.py --sample-file PATH`. It needs the fields `ONCOTREE_CODE` and `CANCER_TYPE_DETAILED` for any pairs to be eligible. It prints aggregate results and makes no network requests. Check the eligible count before interpreting a zero.
