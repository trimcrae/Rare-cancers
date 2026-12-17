---
id: DOC-EMC-SUNITINIB-20261217
title: Can the cited diagnoses and published predictions be reproduced?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Audit patient classifications, prognostic claims, treatment outcomes and the sources used to support them.
scope: Sixteenth systematic review packet. AI readings with independent human review pending.
audience: [external reviewers, maintainers]
---

# Can the cited diagnoses and published predictions be reproduced?

## Two findings to verify first

**Two patients used to establish how rare a diagnosis was had a different diagnosis in the cited study.** [Liou et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8387072/) describe their patient as the fifth genetically confirmed vulvar case of extraskeletal myxoid chondrosarcoma (EMC). In [Flucke Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/#Tab2), patients 3 and 4 are under myoepithelial carcinoma. Both test negative for the relevant rearrangement in [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/#Tab4). Remove both from the supporting count. Liou's own diagnosis is separately supported. The remaining historical evidence does not establish a replacement rank.

**A survival score described as perfect cannot produce a perfect ranking under the public reconstruction.** In [a study of 12 people](https://doi.org/10.7717/peerj.21497), Figure S3C gives 35 correct rankings out of 37 comparable pairs. With the displayed outcomes and deposited gene values, changing the three weights can give at most 36. The first person who died has gene measurements that are a weighted average of four people followed longer. A linear score therefore cannot rank this person above all four. This assumes the same data, alignment, survival definition and standard concordance calculation as the published analysis. The [proof and alternatives](risksets/README.md) concern the development sample. The original analysis files could explain the discrepancy. The authors already caution against clinical use. Seven ordinary clinical model results reproduced.

## Working correction table

| Original claim or question | Best-supported reading | Uncertainty and consequence |
|---|---|---|
| [Ten-year survival of 69% attributed to Kawaguchi](reviewfig/README.md) | The cited source reports 88% at ten years. 69% refers to lower-extremity location. Five-year survival agrees. | Retain the source population and follow-up. Neither number predicts an individual's outcome. |
| [No recurrence or metastasis in a later table](drugcourse/README.md) | The source case ends at excision and diagnosis. Use unknown for both labels. | No documented surveillance for this patient. The later authors' own follow-up belongs to another person. |
| [Three relapse events across two rows](cerebellum/README.md) | Original accounts describe five. Both versions identify two people with relapse. | Recurrence burden changes. The patient count does not. Keep the ambiguous falcine diagnosis pending. |
| [A pulmonary case outcome reads “Decreased”](ablations/README.md) | The cited abstract records a death from surgical complications 45 days after diagnosis. | Verify case-level alignment and the timing origin. Do not code shrinkage. The series covers several tumor types. |
| [Evidence for sunitinib in the earlier trial](pettrial/README.md) | One participant had EMC. Neither a site-specific response nor an individual PET outcome follows. | Do not borrow results from other sarcomas. A [later two-case report](course/README.md) labels only one response by RECIST. |
| [Six-month progression-free status versus response](course/README.md) | If the 16 reported progression-free and the 18 with best stable disease are patient counts among 24, at least ten overlap. Only two partial responses are reported. | Follow-up, risk sets and stage membership remain unresolved. Neither the simple fraction nor a possible time-to-event estimate proves a treatment advantage. |
| [Which citations support the EMC trial?](forward/README.md) | A proposed downstream link leads to a different sarcoma. The same abstract number also occurs in another year. | Preserve the false lead as an indexing issue. Do not score it as an error by the review authors. |

## Progress since the panels checkpoint

| Measure | Previous | Current |
|---|---:|---:|
| Known records with paired AI screens | 4,129 | 4,651 |
| Fully audited reports by AI | 67 | 85 |
| Exclusions with reasons | 18 | 32 |
| Partial | 296 | 292 |
| Pending | 3,746 | 4,240 |
| Inaccessible | 2 | 2 |
| Records with checks | 376 | 390 |
| Claim checks | 3,752 | 4,108 |
| Independent human verifications | 0 | 0 |

**Eighteen completed report audits** comprise twelve earlier partials and six previously pending. One is a public byline and affiliation notice. No new clinical correction by a publisher is inferred. Eight pending records entered partial review. Full coverage concerns the specified public report version, including the author manuscript for the mixed trabectedin study. Its final publisher prose needs a separate version check. Unresolved results remain explicit even when every section was assessed. Fourteen separately indexed objects were verified as parts of the same parent study, three already known and eleven newly registered. They are excluded only as independent reports.

The [tracker](../../emc-review-progress/README.md) resolves 117 of 4,651 known records (2.52%) by completed audits plus exclusions. This measures the current list. The fraction of all eligible papers completed remains unknown. [Intake](additions/README.md) added 522 records including contextual comparators. [Paired routing](screen/README.md) used 1,044 AI readings. The 2,930 original records and 15 December publication cutoff are unchanged. Three undated records await date verification. Keep subsequent publications separate and refresh at synthesis.

[356 checks](evidence.csv) cover [28 records](reports.csv). Of these checks, 104 were compatible, 129 conditional, 79 unresolved, 43 conflicting as printed and one concerns an existing public correction. Multiple checks can concern the same issue. They cannot estimate an error rate. [Seventeen human review prompts](priorities.csv) are open. Verify the claims against original sources before publication. No synthesis or manuscript conclusion is authorized by this packet.

## Reproduction

Read the [protocol](../2026-12-16-emc-systematic/protocol.md), both amendments, [plan](plan.txt) and [handoff](handoff.txt). Each section provides public source locators and source retrieval records. From this folder run `python -B replay.py` for the local checks or `python -B replay.py /archive` using external files under each section name and raw receipt key. Articles, private messages and individual source datasets are outside this packet. The replay validates stored readings and calculations. It cannot replace manual inspection of the actual images, claims and case links.

Rebuild with `python -B catalogue.py --write`, refresh and verify the tracker per its README, then run `python -B workbook.py /path/to/EMC-sunitinib.xlsx`. Dependencies include Python 3.12, lxml, openpyxl, XlsxWriter, NumPy, SciPy, python-docx, Pillow and Poppler. See section notes for additional source replay dependencies.
