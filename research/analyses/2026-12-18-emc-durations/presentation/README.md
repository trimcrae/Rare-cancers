---
id: DOC-EMC-DUR-PRESENTATION-20261218
title: Presentation, metastasis and treatment in recent EMC reports
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test clinical claims against public evidence and identify limits on attribution to EMC.
scope: Presentation, metastasis and treatment in recent EMC reports. AI source checks pending human review.
audience: [external reviewers, maintainers]
---

# Presentation, metastasis and treatment in recent EMC reports

AI review on 18 December 2026 under the systematic protocol including amendments 2 and 3. The cutoff remains 15 December 2026. Independent human adjudication is pending throughout. Six recent clinical reports were assigned before review. The seventh record arose from the MRI study bibliography. The number after the prefix in each root follows plan order and identifies the study family within this packet. The domain distinguishes outcomes. No cross-report patient identities were established. Keep each report separate without assuming independent populations.

## Proposed dispositions

| Record | Scope and audit | Public material and reopening route |
| --- | --- | --- |
| [38599736](https://pubmed.ncbi.nlm.nih.gov/38599736/) | Tier 1 primary and secondary, eligible, full AI audit | Gama et al., journal PDF and HTML pp 141–145, online 22 February 2024. All three originals and bilingual abstracts reviewed. No supplements identified. Retain unresolved citation and pathology questions. |
| [39828007](https://pubmed.ncbi.nlm.nih.gov/39828007/) | Tier 1 primary, partial | Indexed abstract, Elsevier images 1–3 and supplementary PDF. Retrieve complete Human Pathology article with captions, tables and supplement list to verify individual genotype and metastasis mapping. |
| [39924782](https://pubmed.ncbi.nlm.nih.gov/39924782/) | Tier 1 primary, partial | Indexed abstract. Obtain Wiley text and pathology plates to distinguish prior leg disease, intervening therapy and recurrence. |
| [41074947](https://pubmed.ncbi.nlm.nih.gov/41074947/) | Tier 1 primary, partial | Springer preview including references, [Table 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/2), both other tables and all eight located figure pages with images. Retrieve complete methods, text, files and analysis settings. Data availability restricts public patient data. |
| [41755350](https://pubmed.ncbi.nlm.nih.gov/41755350/) | Tier 1 primary, partial | Indexed abstract. Retrieve Wiley article, individual follow-up and molecular support for exceptional fusions. |
| [Knee salvage](https://doi.org/10.15674/0030-59872026191-95) | Tier 1 primary, partial | Widagdo and Basuki, 27 March 2026. Crossref deposited abstract. Retry OJS article 355773 and both galley links 341661 and 342623 for diagnosis, stage and MSTS items. |
| [22956238](https://pmc.ncbi.nlm.nih.gov/articles/PMC3563793/) | Tier 3 targeted, partial, uncertain eligibility | Sawamura et al. specialist-reviewed STS cohort. Check for future subtype keys, corrections or explicit downstream EMC attribution. Escalate if clinical EMC patients or claims identified. |

The five incomplete assigned reports have positive clinical evidence. Keep open for full audit. An absent indexed supplement proved insufficient for 39828007. Both variant series describe NR4A2, with different partners. Neither abstract alone settles classification, case novelty or outcome differences. For 41074947 the exposure is available in 34, genetic characterization in 35 and survival plotted for 42 of 44. The exact test in check.py is a sensitivity exercise under a binary complete-case model. A different model or missingness pattern could give a different result.

## Independent verification requested

- Can a second reader locate a local leg recurrence, dated first relapse, primary comparison slides or microscopic margin statement in Gama? Check forearm, lung and bowel separately and distinguish co-location from demonstrable tumour-to-tumour implantation. Verify postoperative drug sequence and whether the four cycles apply to trabectedin.
- Compare the printed pazopanib citation with van Malderen's actual endpoints and the independent phase 2 response denominator. Is the 5.1% restricted to primary malignancies? Re-read the Stout spelling and the MRI caption transposition separately from these clinical issues. Flags are provisional and vary in importance.
- Review the MRI event rows blind to the abstract. Can the enhancement-by-event cells and test be recovered, including the exact 80% boundary? Check whether complementary partner testing, surgical selection and follow-up constrain the nodal interpretation.
- For the remaining cases verify clinical chronology, metastasis pathology, molecular denominators, outcome dates and null findings against the requested complete versions. Determine whether any case or series overlaps earlier publications.

## Source tracing and replay

Receipt prefixes 1–6 follow plan order. The Crossref, OpenAlex and Semantic Scholar responses identify versions and routes. Europe PMC core and citation queries cover the five indexed assignments. No linked update surfaced in the assignment Crossref relations or indexed correction lists. Of the indexed forward results 41755350 and 40828003 citing 39828007 were already tracked. Searches qry3 and qry5 probe Meckel and chondrosarcoma wording, qry4 checks the author and disease. Only the first returned page was examined. No novelty conclusion follows. The earlier WHO chapter was checked through IARC contents, posted corrigenda and PMC7563993. The sunitinib background is unresolved after checking the indexed original and repository listings. No claim of complete access to those linked works is made.

Gama's non-EMC sources inform the intestinal differential and the accuracy of the case discussion. References 3–5 are PMC3671006, PMC4129548 and PMC6582065. References 6–8 are PMC3365818, 10.4158/EP171981.CR (title check) and PMC9057635. Reference 13 is PMC6068795. These concern Meckel disease or other tumour recipients. Extra1–8 were contextual molecular or gynecologic references with no specific EMC lead established in retrieved metadata. The mixed nodal report extra0 was forwarded separately for registration.

Run `python check.py` for structure and arithmetic. Supply the private raw directory as the first argument for SHA-256, PDF and source checks using pdftotext. The URL field records the request. Final locations omit query strings. HTTP 000 denotes failed transport with empty placeholder bytes. Challenge pages and redirects to previews do not count as originals. Raw articles and images stay outside the published packet.
