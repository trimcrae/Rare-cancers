---
id: DOC-EMC-STUDY-VIEW-CHOICE
title: Does the choice of field reach the Study View filter?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test the effect of diagnosis selection in the published cBioPortal Study View client.
scope: One mixed study, public metadata, client filter extraction and offline counts.
audience: [external reviewers, maintainers]
---

# Does the choice of field reach the Study View filter?

**A researcher can avoid the mismatch by selecting Oncotree Code.** In [msk_ch_2023](https://www.cbioportal.org/study?id=msk_ch_2023) the [public attributes](https://www.cbioportal.org/api/studies/msk_ch_2023/clinical-attributes) include both “Cancer Type Detailed” and “Oncotree Code” as sample-level text fields. We ran the published client function that converts a field and value in a study link into a clinical filter. It preserved the chosen field each time. We then applied the resulting literal tests to the [published aggregate counts](../../2026-12-13-emc-cohort-labels/labels/cross-tab.csv).

| Field | Value | Rows matched | Of these, coded EMCHS |
|---|---|---:|---:|
| Oncotree Code | EMCHS | 10 | 10 |
| Cancer Type Detailed | Extraskeletal Myxoid Chondrosarcoma | 0 | 0 |
| Cancer Type Detailed | EMCHS | 0 | 0 |
| Cancer Type Detailed | Ewing Sarcoma | 452 | 10 |

The ten records concern blood samples from a study of clonal hematopoiesis. The code does not establish a pathology diagnosis. A missing detailed name does not mean no records carry that code.

## Where this can matter

- The homepage [study search](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/shared/components/query/StudyListLogic.ts#L44-L79) examines study and category metadata, with [text fields](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/shared/lib/query/textQueryUtils.ts#L41-L46) for name, description, study identifier and tags. It is a different operation from identifying individual samples within a mixed study. We do not claim a homepage search misses exactly ten.
- Within a study, the [clinical table](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/studyView/table/ClinicalTable.tsx#L168-L201) searches the displayed values for a substring. Ticking a value [passes that value](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/studyView/tabs/SummaryTab.tsx#L77-L84) with the [chart's own clinical field](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/studyView/StudyViewPageStore.ts#L3573-L3606). An absent name would not become a selectable row. Typing a code in a detailed-name table does not switch fields.
- The [configuration](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/studyView/StudyViewConfig.ts#L122-L134) prioritizes both cancer name fields. The code field also has positive priority in this study. There were only six listed attributes, fewer than the [documented default of 20](https://github.com/cBioPortal/cbioportal/blob/5c23eb8394c87b6d82b0bc208d3685cab8977238/docs/deployment/customization/Studyview.md#L7-L12). The [actual limit is configurable](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/studyView/StudyViewPageStore.ts#L9298-L9342), and saved layouts matter. We cannot assume the code is hidden, which field anyone used or how often a researcher would miss these samples.

## What we tested

[Study View](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/studyView/StudyViewPage.tsx#L253-L289) accepts a study ID, field and values. With no higher-priority filter JSON, the [store](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/studyView/StudyViewPageStore.ts#L2792-L2814) calls the [clinical query extractor](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/studyView/StudyViewQueryExtractor.ts#L134-L187). The published [ClickHouse mapper](https://github.com/cBioPortal/cbioportal/blob/5c23eb8394c87b6d82b0bc208d3685cab8977238/src/main/resources/mappers/clickhouse/studyview/ClickhouseStudyViewFilterMapper.xml#L548-L601) uses the specified clinical attribute and a case-insensitive comparison. Our four terms contain no wildcard characters. This is an offline check of the query construction and a calculation from all 42,714 rows. We did not run the live UI, submit any filters to a server, check deployment versions or infer what a user sees after a zero match.

The [optional extractor](extract.mjs) ran under Node 24.22.3 with the source files pinned in [receipts](sources.json). It supplies a local replacement for the metadata request using the six published attributes, a store that records the filters and simple lookup functions. To repeat, save StudyViewQueryExtractor.ts and StudyViewUtils.tsx from the receipt URLs under their names in one directory. Run `node extract.mjs DIRECTORY` and compare with [the four example links and filters](requests.json). Run `python check.py` to verify those filters and recount the matching rows without downloading anything.
