---
id: DOC-EMC-MRI-NAGOYA
title: What the Toronto lung histories and Japanese treatment tables can tell us
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate later lung spread from any spread and identify drug outcomes hidden or misassigned in grouped tables.
scope: Toronto and independent imaging series, Japanese pazopanib records, the national C-CAT study and citation checks.
audience: [external reviewers, maintainers]
---

# Which patients developed lung metastases after surgery?

**Three patients in the Toronto series had lung metastases recorded after surgery with no lung or lymph node spread marked beforehand.** Their lung findings were recorded at 14, 61 and 128 months. Two more had lung findings at 14 and 23 months after surgery, but already had nodal spread. This distinction matters when asking whether an MRI feature predicts new spread.

[Ashburner et al., Table 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/2) resolves the [previous uncertainty](../2026-12-14-emc-interferon/companions/README.md). The three preoperative lung cases and five postoperative cases were eight different people among 44 with extraskeletal myxoid chondrosarcoma (EMC). Blanks cannot certify negative scans. Dates indicate detection. With incomplete follow-up and surgery details, these counts are unsuitable for estimating the probability of developing metastases.

[Table 3](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/3) describes 34 classified contrast scans. Six primary tumors showed a solid pattern, meaning contrast brightened more than 80% of the tumor. The authors associate this pattern with metastatic disease at **any** site. In [two hypothetical examples](bounds/README.md) we can hold that association and even the number who ever had lung spread in each scan group constant, yet reverse which group has more new lung findings after surgery. The examples can reproduce the published P value under one possible test. They do not recover the study data.

[Study flow, figures and statistical checks](toronto/README.md) · [Timing and measurements in Kapoor et al.](mri/README.md). Kapoor's 12 intervals from diagnosis to any metastasis have a median of seven months and a mean of 22.67. The text uses “average” from presentation. Neither statistic establishes a time to first lung spread.

## A treatment table places 26% under the wrong drug if the detailed counts hold

[Mochizuki et al., Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10859616/#cas16050-tbl-0004) explicitly recommends second-line regimens. The “Other sarcoma” row places a 26% disease-control marker under trabectedin. The same group's detailed counts give **1/19 (5%) on trabectedin, 12/47 (26%) on eribulin and 14/48 (29%) on pazopanib**. This could lead a reader to select the wrong column. Different patients received each drug and the groups can overlap. This is neither a direct comparison nor an EMC treatment recommendation.

[Four recorded EMC diagnoses](nagoya/README.md) appear in the national study's supplementary spreadsheet. None is individually linked to those drugs. In the trabectedin subgroup defined by chromosomal rearrangement-associated diagnoses, five other histologies account for 40 of 43 patients, including all 22 with shrinkage or stable disease as their best response. Three progressions remain. Under consistent grouping, zero to three could be EMC. **Zero exposure remains possible.** Do not count any of those outcomes as observed EMC responses or failures.

[Check all 57 rows, the typeset summary and correction records](controls/README.md) · [Check 14 citing records](reuse/README.md). No repetition of the disputed marker was identified in seven accessible texts. Other contexts remain open.

## Where the original question stopped

The [Nagoya preprint and journal tables](jp/README.md) describe the same course with 23 lung deposits. The cavity date changed from six months to eight. Both versions still give a broader diagnosis than EMC. [Dates and repeated events](timeline/README.md), [conflicting response groups](consistency/README.md) and [later citations](citeaiba/README.md) leave the subtype, exact timing and paired measurements unresolved. Exclude this case from quantitative EMC outcomes. The MRI and C-CAT results add no measured lung response or pretreatment growth rate either.

## Decision and handoff

Keep the [existing clinical correction](../2026-12-13-emc-response/note/letter.md) and [verified trial groups](../2026-12-13-emc-validation/README.md) unchanged. The evidence-retrieval paper remains worthwhile. The new EMC cases illustrate why screening supplements and separating histology from drug exposure matter. The mixed-sarcoma marker warrants **separate** human review of Cancer Science pages 581–583 and 585 before considering a clarification. Neither a new efficacy claim nor a separate prediction paper is supported. No submission or outreach is proposed on AI verification alone.

**Next public question.** Does the [Tokai bone metastasis series](https://pubmed.ncbi.nlm.nih.gov/40698671/) name any EMC cases with both lung and bone involvement, timing and first drug response? Look for an accepted manuscript, institution or meeting table and explicit links to the earlier Tokai series before pooling. For Toronto, a new source needs to link contrast groups to preoperative stage, subsequent lung events and follow-up. Prioritize that linkage over further attempts to infer the statistical test.

## Reproduce the results

Run `python -B replay.py` here with Python 3.12 and lxml. Ten sections verify the extracts and calculations offline. `python -B replay.py <cache-root>` also checks local copies of original sources using the folder mapping in the script, PyMuPDF and Poppler. Individual sections give source URLs, receipt dates, limitations and failures. [PubMed verification](pubmed.json) covers linked PubMed articles. Raw reports are excluded.

[Starting question](plan.txt), 14 December 2026 at 22:58 UTC from 5e85066e8f. The lead and six parallel workers used seven slots on version history, companions, citations, response tables and two imaging searches. The C-CAT and Kapoor checks were exploratory and received separate AI readings. The two C-CAT extracts were compared cell by cell. No independent human review has occurred. Model and effort were inherited, usage unavailable. About 17 minutes to analysis and integration before the repository gate. Coverage is targeted and incomplete. Further work requires a new public linkage or source, or human adjudication of the highlighted claims.
