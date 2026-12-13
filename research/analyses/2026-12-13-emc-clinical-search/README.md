---
id: DOC-EMC-CLINICAL-SEARCH
title: How to find treatment reports for extraskeletal myxoid chondrosarcoma
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test how well simple searches find known trial evidence and close outstanding clinical source checks.
scope: The previous 659-paper comparison, 34-entry clinical index, 54 missing titles and selected treatment questions.
audience: [external reviewers, maintainers]
---

# How to find the trial evidence

**Reading three papers and following their references reached both known partial responses.** The two additional results uncovered through full-text searching were stable disease. This matters for judging the value of the [earlier analysis](../2026-12-13-emc-validation/README.md). Someone who searches by title and abstract can still read the full papers and check their references.

| Search or reading strategy | Papers selected within the original 659 | Trial groups with a known overall response category reached |
|---|---:|---:|
| Use only what the initial abstracts say | 3 | 1 |
| Open those three reports | 3 | 2 |
| Also follow their direct references in this set | 12 | 3 |
| Search PubMed Central for the quoted disease name and read the matches | 38 | 5 |
| Search downloaded article text for disease terms, including abbreviations | 44 | 5 |

The rows are alternative approaches to an existing set. Counts cannot be added. The five groups each have a reported outcome for at least one patient with extraskeletal myxoid chondrosarcoma (EMC). They do not give five treatment success rates. The two partial responses were in the cabozantinib and nivolumab plus sunitinib trials. Sorafenib and first-line anlotinib contribute stable cases.

[Queries to try and matched results](search/README.md) · [How the citations were checked](citations/README.md) · [Which outcomes count](../2026-12-13-emc-validation/reread/README.md)

Use an expanded spellings search when looking beyond this set. It also reaches a long stable interval on idasanutlin in a trial across cancers. The [eribulin surveillance example](../2026-12-13-emc-validation/eribulin/README.md) shows why a trial query alone remains incomplete.

## What changed in the clinical evidence

- **Lung disease and symptoms.** [A 2018 report](series/README.md) describes stable lung nodules as lymph nodes in the chest enlarged and shortness of breath worsened. This adds a different example to the two [pelvic cases](../2026-12-13-emc-lung-outcomes/search/README.md). The patient's multiple treatments prevent attributing those changes to one drug. A 1987 Japanese title describes lung shrinkage and remains without verified measurements.
- **Apatinib.** [Two archived copies](appendix/README.md) confirm that the original appendix labels two of three myxoid cases as partial responses. The article reports one. The table, dates and chart still cannot establish which case had a confirmed response. The authors' aggregate numbers cannot settle whether the lung-only case met that threshold.
- **Cemiplimab.** [An additional trial figure](cemiplimab/README.md) is consistent with a previously reported stable assessment. The two accounts probably overlap. The site of the 18% decrease remains unknown.
- **Search gaps.** [All 54 missing titles](titles/README.md) have been retrieved. None met the original title rule. The six previously abstract-only title matches now have article checks. No additional paired lung measurements emerged from those checks. Many records have only a title check.

## Research decision

**Shelve a standalone paper claiming better retrieval of clinically important responses from this comparison.** The reported counts are reproducible. Their meaning is narrower than a comparison of abstracts alone with full reports would suggest. Both shrinkage reports were reachable by checking references. The set was selected for public text access and the targets were known when we tested the alternative routes. Unavailable reference lists and studies outside this set could change the result. No comparison here establishes treatment benefit or general sensitivity.

The [quantitative six-month question](../2026-12-13-emc-response/README.md) remains a separate candidate for technical correspondence. Clarification of events and surgery dates could change that interpretation. For the lung question, pursue dated measurements from the same individuals, including those with progression. A new independent set with important results missed by both title searching and citation tracing could reopen the method comparison.

Run `python replay.py` from this directory for the offline checks. Source files and hash checks are described in the linked notes. The earlier retrieval cache is optional. Date of the new searches was December 13, 2026. The clinical analysis began at repository revision `228ea4f903`. Six parallel checks covered titles, the appendix, the case supplement, historical sources, an independent citation challenge and a separate search for datasets. The coordinator compared database queries and integrated the results. All were computational checks by Codex. No independent human review or clinical adjudication is implied.
