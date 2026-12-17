---
id: DOC-EMC-PANELS-REVIEW-20261217
title: What disappeared after radiation, and when did the cancer spread?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check the English summary against the Japanese case and the diagnostic and clinical claims made in a later review.
scope: One complete case audit, selected comparisons in two reports, five registry rows and forward tracing.
audience: [external reviewers, maintainers]
---

# What disappeared after radiation, and when did the cancer spread?

**The groin mass shrank substantially. A mass was still present at one year.** [Yoshino et al., pp279–282](https://doi.org/10.5227/skincancer.17.279) describe a man aged 51 with recurrent disease. The English summary says the subcutaneous tumor disappeared. The Japanese course on p281, immediately before Figures 5 and 6, says 表面への突出はほぼなくなり (the outward bulge had almost gone), followed by 4×2×3cmの皮下腫瘤 (a subcutaneous mass measuring 4 × 2 × 3 cm). Surgery for the residual mass was proposed and declined. A remaining mass might contain nonviable tissue. No biopsy after treatment establishes that either way.

| Event | Most defensible interpretation |
|---|---|
| About 13 years before 16 March 2001 | Patient first noticed a lump. Excision about three years later was initially called myxoid liposarcoma. |
| Around 1996, then 2000 | Local recurrence followed by prior evaluation reporting lung disease. Current work-up favored EMC. Lung lesions were presumed metastatic on imaging. |
| Local radiation, 19 sessions of 2 Gy | Total 38 Gy. No immediate reduction. Proposed subsequent surgery and chemotherapy declined. |
| Eight months and one year | 5 × 2 × 5 cm then 4 × 2 × 3 cm locally. Initial clinical and MRI dimensions differ. No paired lung response assessment. |

**Two time origins change in the [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/).** In section 8, second paragraph, the Japanese case becomes 13 years from diagnosis to spread. The adjacent 28 months in [Bishop et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) starts at completion of local treatment and describes the 13 of 41 people who developed distant disease. The original estimated 69% remained free of distant metastasis at ten years. The 28 months therefore cannot be the median for the whole group. No evidence here that this passage repeats a claim of complete local disappearance.

In the preceding paragraph, [Brodsky et al.](https://pubmed.ncbi.nlm.nih.gov/36825763/) give 26/44 ever metastatic (59%). Of 15 recurrences after surgery, 11 involved distant disease. The number of patients undergoing curative-intent surgery is needed before estimating their recurrence risk. In contrast, [Chiusole et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) do report 20/49 after curative-intent treatment.

**Diagnostic caution.** Section 4 calls KIT consistently negative. [Giner et al.](https://pubmed.ncbi.nlm.nih.gov/36376703/) report 84% focal or diffuse CD117 positivity. The supplement lists CD117. Recover staining details before reconciling methods. KIT positivity alone cannot rule out EMC or demonstrate response to a targeted drug. For another marker, INSM1, the approximate 90% in Table 1 matches [Yoshida et al.](https://pubmed.ncbi.nlm.nih.gov/29327709/) under a stated threshold, while Giner reports 38.7%. Do not average the two.

**Surveillance.** Table 4 describes studies as of August 2025. [Current records](trials.csv) include [EA7201](https://clinicaltrials.gov/study/NCT06526897), planned to compare CT against chest X-ray. The registry update of 3 December 2026 lists withdrawal for lack of funding with zero enrolled. No outcomes for choosing a surveillance test. Historical versions were unavailable for verification. Changes since the table date are separate from errors.

## Reproduction and limits

[Coverage](coverage.csv), [source comparisons](checks.csv) and [receipts](sources.json) distinguish the fully read case from the two partial reports. CR numbers in the [reference map](references.csv) follow PMC XML. S0 is the abstract, S1–S10 are body sections in order. The suffix numbers paragraphs from one and table rows from zero. Retrieval labels reflect this pass through PubMed and PMC plus the original Japanese PDF. A mapped citation need not verify a claim. [Forward checks](forward.csv) reconcile all nine OpenAlex leads against four Europe PMC and six Semantic Scholar links. Two passages remain unavailable. The shared ten-year survival range appears in both this review and [Wąż](../metastasectomy/README.md). Its lower bound matches a seven-year figure in Shao. This does not prove copying or rule out another source. No update linked by the three Crossref update queries. This cannot rule out an unlinked notice.

Run python -B check.py with optional review/raw directory. Next have a Japanese reader compare both endpoints and the original site wording. Retrieve the Giner main tables and resolve the 2025 review’s remaining claims and figures before completion. All readings here were AI-assisted. No independent human verification or treatment recommendation.
