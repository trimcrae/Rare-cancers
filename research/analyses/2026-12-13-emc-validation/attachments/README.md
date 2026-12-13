---
id: DOC-EMC-ATTACHMENT-FINDINGS
title: Which diagnoses did the supplementary files reveal?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Quantify file coverage and describe recovered diagnoses and cases.
scope: Documents linked from the 659 fixed papers, plus an exploratory alias check.
audience: [external reviewers, maintainers]
---

# Searching attached files found a treatment observation

**One participant in a Japanese eribulin surveillance study had a best response of stable disease.** The main article’s text did not trigger the original search. [Additional file 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9092704.1/12885_2022_9527_MOESM1_ESM.docx) reports the diagnosis and the outcome. The [interim paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6886464/) uses the spelling *myxochondrosarcoma*. Both belong to [one prospective observational study](../eribulin/README.md), outside the interventional comparison. This result qualifies the earlier finding that the 629 additional articles yielded no further trial group.

[Local plan](plan.md) · [Paper counts](articles.csv) · [File ledger, with each hit explained](files.csv) · [Receipts](requests.json) · [Original eligibility frame](../../2026-12-13-emc-trials/survey/frame.csv)

## How much could be searched?

| Stage | Files | Distinct papers |
| --- | ---: | ---: |
| Direct links found | 722 | 291 |
| Retrieved | 468 | 197 |
| Searchable text | 410 | 193 |
| At least one broad match | 45 | 36 |

Of 615 papers without a prior title, abstract or article text match, 268 had identified attachment links, 178 contributed searchable attachments and 29 produced at least one broad hit. The 44 previously flagged papers contributed another 15 with searchable files. We checked every text hit for patient attribution. A negative text result cannot exclude a result visible only in a figure. The [Pollack graph](../adjudication/README.md) illustrates the problem in file 559.

- File 601 recovers [one stable case after trabectedin in the Italian TrObs series](../../2026-12-13-emc-audit/overlap/README.md). The series was retrospective and already in the repository. Two similar diagnostic labels in the table are separate.
- Files 121 and 267 name EMC in eligibility lists covering multiple cohorts. File 395 reports an ineligible diagnosis. The remaining signals include generic chondrosarcoma, genes without a linked clinical diagnosis, review search strategies and a binary text coincidence.
- Files 212, 218 and 224 use a chondrosarcoma label. The [underlying T-VEC trial, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6990941/) distinguishes chondrosarcoma and EMC. The generic label cannot supply the missing EMC category.

## Methods and boundaries

We enumerated JATS media references and article download links in the saved HTML on 13 December 2026. The unit is a distinct link within each paper. The screen does not enumerate every graphic, external hosting page or supplementary item. We tried public PMC object storage and article file links. When files remained inaccessible, we also tried Europe PMC archives for 101 papers, matching members by exact file name. The ceiling was 8 MiB per file and 16 MiB per collection. Five videos were set aside, 249 files remained unavailable and 58 produced insufficient usable text. Other modules used additional routes to individual files. Their access counts should not be added to this screen.

We extracted PDF text, Office XML text nodes, simple text files, printable legacy Word strings and supported archive contents. Structured table relationships are not preserved by string extraction. Search terms include chondrosarcoma, EMC abbreviations, NR4A3 and selected historical aliases. An additional [optical text check](optical.csv) on 54 of the 58 files without usable text, using Tesseract sparse-text mode, triggered no hits. Small labels and color encodings can still be missed.

After seeing the interim eribulin report we repeated a broader [alias check](aliases.py) on the available article bodies. It identified three more papers outside the original 44 in the fixed frame. The other two were [a background mention](https://pmc.ncbi.nlm.nih.gov/articles/PMC10598203/) and [two cases without a myxoid qualifier](https://pmc.ncbi.nlm.nih.gov/articles/PMC5833654/). This was an exploratory check. The original flags are retained.

Run `python3 scan.py` to check totals offline. Add the file cache and optionally the optical output folder to check digests and repeat text extraction with PyMuPDF. Cache keys are in the receipts. A saved document is either a standalone file or a named member of a retrieved collection. Run `python3 aliases.py ARTICLE_DIRECTORY` with lxml for the additional alias check. The article file names and hashes are in the original frame.
