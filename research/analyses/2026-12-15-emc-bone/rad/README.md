---
id: DOC-EMC-SBRT-REFERENCES
title: Matching the lung radiation and surgery review to its primary studies
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether the review's supplement can identify the original EMC cohorts and reproduce study exclusions.
scope: All 53 Supplementary Table 1 study rows, 58 included publications and the public risk-of-bias chart.
audience: [external reviewers, maintainers]
---

# The numbers in the supplement lead to different studies

**In 49 of 53 rows, the bracketed reference points to a different first author in the published review.** The [lookup sheet](lookup.csv) gives both paths and links directly to each intended PubMed record. Use the name and year when checking these results.

[The review by Kretzschmar et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) compares focused radiation (SBRT) with surgery for sarcoma that has spread to the lungs. We followed a primary study in Bologna into [Supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx) to see whether a search for extraskeletal myxoid chondrosarcoma (EMC) could recover treated patients. Two relevant rows exposed the numerical mismatch. We then checked **every** study row against the final [published references](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/PMC12804006.1.pdf).

## Why EMC is hard to find

| Supplement row, counting studies only | What a reader finds by number | Article matching the name | What is supported |
|---|---|---|---|
| 5 · Longhi 2024 | 11 · Longhi | [11 · Longhi](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/#cancers-16-03593-t002) | Primary Table 2 separates five EMC patients from the bone tumors. The supplement lists “Chondrosarcoma” twice and loses the explicit EMC label. It does carry the 37% five-year survival from first SBRT. The primary study also gives 49% from first lung metastasis or progression, a different starting point. Neither percentage describes EMC alone. |
| 16 · Tetta 2021 | 39 · Kawamoto | [38 · Tetta](https://pubmed.ncbi.nlm.nih.gov/33639455/) | 164 patients and 447 nodules in the review. Keep separate from the [71-patient Tetta study](../tetta/README.md) unless overlap is resolved. |
| 39 · Schur 2014 | 62 · Matsumoto | [57 · Schur](https://pubmed.ncbi.nlm.nih.gov/24997493/) | 46 people and 322 nodules agree with the original abstract. The histology still needs [primary verification](../vienna/README.md). |

The latter two rows use the unusual phrase “Extraskeletal Myxoid Sarcoma Chondrosarcoma”. None of the 53 histology cells contains the contiguous usual full name, with or without a hyphen. Eighteen mention chondrosarcoma. These are retrieval leads, not 18 confirmed EMC cohorts. The table is selective by study size and can group subtypes. A missing label alone is not an error.

## How we matched the papers

The text describes [58 publications](references.csv). All 58 titles were located by the indexed PMIDs, with matching first author and print year. Fifty-six have matching DOIs in the reference list and PubMed. We accepted a shortened surname for da Silva Sardenberg and the online 2024 date for Charrier, printed in 2025. With these conventions all 53 rows have a unique author and year match. No reassignment relies on outcomes.

An independent check uses the publisher's identifiers. For all 53 rows the article XML reference ID equals a lowercase b followed by five times the supplement number, zero-padded to four digits. For example Tetta is b0195 (39 × 5) and displays as 38 in print. This is consistent with different numbering orders. It cannot establish the cause, chronology or responsibility. The [protocol](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc4.pdf) supplies no alternative numbered bibliography.

- The fixed numbers are 5, 11, 12 and 72. No uniform offset repairs the others. [All joins](crosswalk.csv) include the two treatment columns separately.
- The caption excludes references 21–25. Author matching instead leaves 21–24 and 74 out of the table. This is consistent with 142 patients in Eisenberg (25) and 18 in Gutkin (74). The five omitted samples give 12 + 13 + 7 surgery patients and 16 + 18 radiation patients when using the relevant sarcoma subgroups. Adding these to the 4,113 and 608 in the table gives exactly the reported 4,145 and 642. These are summed arm counts, with distinct people across studies unverified.
- The six studies named in the paper as lacking overall survival results also agree with the author matches. These cross-checks favor the article's numbering for interpreting its methods.

## Would the lookup change the conclusions?

[Supplementary Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc2.jpg) identifies studies by name. Attaching its risk-of-bias judgments by printed supplement number instead changes **33 of 53** labels, including 26 switches across the low/moderate versus serious/critical boundary. Both methods preserve the same totals by category. The chart agrees with the article's two critical-risk exclusions, Soyfer (51) and Matsumoto (62). Applying 51 and 62 literally to the supplement would instead discard Chudgar and Schur. Schur is low risk in the chart.

We compared only the 53 displayed rows. We kept treatment arms with reported survival and removed the two exclusions by either rule. Counts below sum the displayed treatment denominators even when follow-up is incomplete.

| Rule for finding the two exclusions | Surgery arms | Surgery patients | SBRT arms | SBRT patients |
|---|---:|---:|---:|---:|
| Study identity | 35 | 3,570 | 12 | 539 |
| Literal supplement number | 34 | 3,014 | 13 | 561 |

As a sensitivity check, use the paper's exponential survival assumption. For [each reported point](survival.csv), divide minus the natural log of survival by the years elapsed. Average within each study arm, then weight by its patient count. Estimated annual rates with the two methods are 0.194 vs 0.190 for surgery and 0.226 vs 0.223 for radiation. Fitting minus log survival against time through the origin instead gives 0.192 vs 0.188 and 0.233 vs 0.229. This exploratory comparison omits five smaller studies, lacks original model code and uses rounded, heterogeneous survival measurements. **There is no evidence here that the authors excluded the wrong studies or that their treatment comparison reverses.**

A separate question concerns the rationale for the exclusions. The text describes multiple serious domains for both critical judgments. [The figure](bias.csv) shows two for Matsumoto and just one for Soyfer. Five other papers with Soyfer's seven displayed domain ratings have an overall serious judgment. Additional judgment may explain this. We retain the published labels.

## Verification and next step

Use `python -B check.py` for the joins, 78 survival observations and aggregate comparisons. Pass a cache folder to check the sources with Pillow, including 464 chart cells against color votes in each circle. Figure names were transcribed visually. A second AI reading reproduced the two mismatched EMC leads, all 49 shifts and critical assignments. No human adjudication yet.

The [source log](sources.json) includes the discovery searches on lung therapy and direct citations. PubMed screening returned 178 distinct records. The decisive citation was found by several indexes. Two more limited leads were a meeting report and the [Maastricht thesis](https://doi.org/10.26481/dis.20231016ct), for which institutional file access failed. We did not re-review all underlying reports for clinical eligibility. Crossmark listed the review as current, Crossref's update search returned zero and no formal correction was evident among the retrieved citing titles on 15 December 2026. This can miss separate notices.

**Next step.** Have a human compare the published references, supplement and named bias figure, starting with Schur and Soyfer. If confirmed, propose a renumbered table, a direct identifier per study and clarification of Soyfer's domains. Preserve the published pooled analysis pending the model inputs. Treat this as a separate review-level correction candidate. The primary [Bologna](../mixedbone/README.md) and [prospective lung radiation](../sabr/README.md) reports still provide no individual EMC lung response.
