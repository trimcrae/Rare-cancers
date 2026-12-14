---
id: DOC-EMC-JAPAN-TWO-CITATIONS
title: What two reports say about a 1987 lung response
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check a lung response citation and verify a later timing claim against the original case.
scope: Targeted citation tracing in public Japanese and English sources, with AI-assisted source review.
audience: [maintainers, external reviewers]
---

# What two reports say about a 1987 lung response

**The drug names have a second source. The diagnosis needs the original page.** Following the same references also revealed a different problem. A 2025 review appears to time lung spread from diagnosis when the original case tracked time from first noticing a lump.

## Two descriptions of one probable report

| Evidence | What it actually establishes |
|---|---|
| [CiNii record](https://cir.nii.ac.jp/crid/1573105975743576576) | 山本正洋, 東北整災紀要 31, p. 182, 1987. The title explicitly says extraskeletal **myxoid** chondrosarcoma (EMC) and a marked effect of chemotherapy on lung metastasis. No drug names or measurements in this record. |
| [Hara and colleagues, 1992, pp. 400 and 402](https://www.jstage.jst.go.jp/article/jjsps/28/2/28_KJ00003312041/_pdf#page=3) | Discussion, lower right on p. 400, reports shrinkage with CDDP and ADM. Reference 10 on p. 402 names 山本正洋, 佐藤光三, 小林顕 and others. It gives the same journal, volume, page and year. The title says 肺転移巣 and 骨外性軟骨肉腫, meaning lung metastatic lesions and extraskeletal chondrosarcoma. **Myxoid is absent.** |
| [Yoshino and colleagues, 2002, p. 282](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf#page=4) | The discussion reports tumor shrinkage with CDDP (cisplatin) and ADM (doxorubicin). Reference 5 uses 肺転移 and 骨外性粘液性軟骨肉腫, matching the indexed title. The next sentence and reference 6 concern a different person receiving interferon. |

The close wording of the discussions could reflect a shared source. Neither proves that its authors read the original page. The later index title might itself reflect citation metadata. Count this as **one lead**. Do not infer a combination schedule, formal partial response, exact lesion, duration or independent histology verification. Retrieve the original p. 182 and any continuation under both titles before treating this as a quantified response.

Hara's own case received postoperative AMD, VCR and ADM, with no metastases or recurrence reported ten months after the second operation (p. 400). Table 1 on p. 402 summarizes ten pediatric cases including that child. Three prior cases list pulmonary involvement (rows 3, 5 and 9), with no paired lung dimensions. The two cases with unknown metastatic status cannot be classified. These historical diagnoses lack a common molecular check. Yoshino's patient declined the proposed chemotherapy for lung metastases. Neither patient is the 1987 observation.

## A separate timing problem in a 2025 review

[Remiszewski and colleagues, 2025, PDF p. 13 of 20, left column](https://pmc-oa-opendata.s3.amazonaws.com/PMC12504171.1/PMC12504171.1.pdf#page=13) cite Yoshino for metastasis “13 years after initial diagnosis.” The [publisher text](https://doi.org/10.1007/s00432-025-06316-5) and [archived XML, CR139](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) point to the same source.

Read [Yoshino's original p. 279](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf) from the lower right, then pp. 280–281.

| Event | What starts or ends the clock |
|---|---|
| Thirteen years before the March 2001 visit | First noticed the groin mass. The English abstract also starts with noticing it. |
| Three years after noticing it | Excision elsewhere. The initial histology is described as myxoid liposarcoma, a different diagnosis. |
| Around 1996 and in 2000 | Mass reappeared around 1996. A different hospital identified recurrence and lung metastasis in 2000. |
| March 2001 evaluation | Pathology and imaging supported EMC. Multiple bilateral lung masses around 1 cm were considered metastatic on chest radiography and CT. |

Page 281 explicitly counts 13 years from the appearance of the mass. Even if first excision were used as diagnosis, that came about ten years before the 2001 visit, and lung disease had already been reported in 2000. Do not calculate an exact latency from approximate dates. A more defensible summary is that the mass was first noticed about 13 years before the reporting team's assessment and lung metastases had been identified by the previous year. This correction concerns one example. It does not dispute the broader possibility of late metastases.

### A local mass described differently in the abstract

The English abstract on p. 279 and [J-STAGE](https://doi.org/10.5227/skincancer.17.279) says the subcutaneous tumor had disappeared one year later. The Japanese course on p. 281, left column, reports little immediate change after radiation to the groin, then 5 × 2 × 5 cm at eight months and **4 × 2 × 3 cm at one year**. It says the surface protrusion had almost disappeared. Figure 6 is an external photograph. Removal of the residual mass was advised. A persistent mass need not contain viable cancer. No formal response category or paired lung measurement follows. Keep the two readings separate until a Japanese-speaking human checks the wording.

## Retrieval and verification

- J-STAGE article full-text search (service 3, text field, 14 December 2026). Both exact long title strings returned ERR_001. Searching 山本正洋 肺転移 returned the two articles. The fragments 化学療法が肺転移に著効を示した and 肺転移巣に著効を示した骨外性 returned only Yoshino and only Hara, respectively. The broad-title variant did not return a CiNii record in the exact query. The same phrase in a citation and index is insufficient to prove provenance. Some National Diet Library and OpenAlex requests failed or were rate limited.
- In Semantic Scholar, Yoshino has one identified forward citation, the 2025 review. J-STAGE, Crossref and OpenAlex each show a count of one. OpenCitations returned none. Hara's zero count in OpenAlex and Semantic Scholar is incomplete. [Hashimoto et al. 1998, p. 116, reference 2](https://doi.org/10.5035/nishiseisai.47.113) cite Hara. Their own brachial plexus case supplies no lung measurements. The Yoshino references retrieved by OpenAlex correspond to the 1997 combined therapy report and interferon, missing Yamamoto.
- Crossref's updates query and the PubMed record for the 2025 review showed no linked correction in the checked fields. Semantic Scholar returned six later citations. A targeted screen of their accessible text for Yoshino, Yamamoto and the 13-year interval did not verify further propagation. One similar interval concerns local recurrence after resection. Crossref counted nine citing records and OpenAlex nine, so this is incomplete. Other broad search results, including combined conference volumes, remain unscreened for additional cases.
- [Source receipts](sources.json) include links, hashes, access failures and the selected query results. Run `python check.py` for the saved query comparison or `python check.py --fetch` with Poppler to recheck the three main sources. A local directory keyed by receipt ID can be supplied via `--cache`. The text layer misreads the superscript 10 and some characters in the 1992 report. The reference number and title were also verified on the rendered pages. These are AI checks. Both apparent discrepancies warrant independent review before any published correction.
