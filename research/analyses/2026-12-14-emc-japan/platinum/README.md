---
id: DOC-EMC-JAPAN-PLATINUM
title: What a platinum drug mention can tell us about lung response
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check for independent primary evidence relevant to the 1987 chemotherapy citation.
scope: Two targeted Europe PMC searches, primary reports and selected citing papers.
audience: [maintainers, external reviewers]
---

# What a platinum drug mention can tell us about lung response

**Follow-up, 14 December 2026.** The [archived journal PDF and timeline](../../2026-12-14-emc-pediatric/report/README.md) now establish that the authors described lung pathology consistent with metastasis. There are still no measurements isolating the first course of chemotherapy. The original abstract-only assessment follows.

**The patient with the most relevant lung history also had surgery.** In [Ibrahim et al., 2014, abstract](https://pubmed.ncbi.nlm.nih.gov/25550031/), a right lower lung mass was noted five months after amputation for reported pediatric EMC. The patient received one course of ifosfamide, carboplatin and etoposide, had the mass removed, then received eight further courses. The authors describe remission on imaging at two-year follow-up. They do not give dimensions on either side of the first course in the abstract. A [later case report, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6485760/) calls the earlier lesion metastatic. We could not verify its pathology or the reference date for the remission assessment from the full original. The publisher PDF returned an access error. This is a different combination from the one cited in 1987. There is no way to isolate a drug effect from the available account.

Tracing this citation led to the [Ankara surgical study](../timing/README.md). Its individual rows do not specify chemotherapy drugs. The earlier pediatric case must not be counted in that series on the strength of a citation.

## Other relevant reports

- [Aggressive EMC, Case Report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3177793/). One course of cisplatin plus doxorubicin was followed by a different combination. The authors report continued rapid growth of flank and nodal disease despite chemotherapy. They give no response measurement between the two regimens. This is an unfavorable clinical course without evidence of what an individual lung lesion did.
- [Neck primary, Case Presentation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4727951/). A platinum agent was discussed in profiling, with carboplatin and paclitaxel planned after the reported early radiographic response. The reported improvement preceded that plan. [Nasopharynx report, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC5889844/) lists cisplatin among previously used drugs. It supplies no linked lung response.
- [Combination courses and other regimens](../cohorts/README.md) cover Drilon, the Japanese registry, the trabectedin trial, Honda and the 2025 review. In the trabectedin trial a prior platinum combination belonged to another diagnosis. The [Japanese heel case](../both/README.md) supplies measurements of a local tumor. A [peritoneal case with an NR4A3 fusion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13818668/) received a regional platinum combination but the diagnosis is a mesothelial neoplasm. A gene match alone would include a different disease.

## Search limits

On 14 December 2026 the [Europe PMC search receipts](sources.json) recorded two complete targeted result lists. One searched the title for the phrase “myxoid chondrosarcoma” or NR4A3, with platinum terms anywhere. The other searched title or abstract for the disease or gene and selected drug terms. Their 13 and five hits contained 15 distinct records. Nine titles used the disease phrase. All nine are covered above or in the linked notes. The remaining titles concerned other conditions or biology. The search through citations was selective. Broader discovery queries returned many nonspecific records or timed out. They were not comprehensively adjudicated. No pooled estimates or assurance that all cases have been found follows.

Run `python check.py` to repeat the count from stored records. Use `--fetch` for fresh public queries and primary wording checks, or `--cache DIR` for the archived bytes named by receipt key. Live indexes can change. A useful next source is the [2014 full article](https://doi.org/10.1177/230949901402200331), especially any imaging and pathology of the lung mass before resection. Human review remains pending.
