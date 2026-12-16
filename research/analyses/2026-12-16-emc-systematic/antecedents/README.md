---
id: DOC-EMC-SYSTEMATIC-ANTECEDENTS-2013
title: Which earlier chemotherapy results belong to which EMC series?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether the comparisons on page four of the 2013 Italian paper can be traced to their original denominators and reports.
scope: Cited historical comparators and selected related clinical statements in one original paper.
audience: [external reviewers, maintainers]
---

# Correcting the historical comparison

**One reference leads indirectly to the right result. Another points to the wrong study.** The distinction matters because a reader of [Stacchiotti et al. 2013, Discussion p. 4 and references p. 6](https://link.springer.com/content/pdf/10.1186/2045-3329-3-16.pdf) could assign both two responses and zero responses to the same six people.

## What a reader can safely say

| Original report and reference number in the 2013 paper | What the comparison supports |
|---|---|
| [McGrory 2001, no. 13](https://web.archive.org/web/20231205072048/https://journals.lww.com/clinorthop/fulltext/2001/01000/extraskeletal_myxoid_chondrosarcoma.25.aspx) | Of 16 Mayo patients, six received multiagent therapy for systemic disease. The Response to Chemotherapy section reports one partial and one complete response. It does not identify the agents. |
| [Patel 1995, no. 12](https://web.archive.org/web/20250915003340/https://journals.lww.com/amjclinicaloncology/abstract/1995/04000/extraskeletal_myxoid_chondrosarcoma_long_term.14.aspx) | MD Anderson identified 11 patients. Ten received chemotherapy, mainly regimens based on doxorubicin and dacarbazine. No objective responses were reported. The abstract also mentions three second-line ifosfamide recipients without benefit. |
| [Ogura 2012, no. 15](https://link.springer.com/article/10.1007/s00402-012-1557-9) | The Methods abstract gives 23 consecutive patients, also in the title. Results report 22 patients who had primary surgery and four who received ifosfamide-based chemotherapy without objective response. No assignment of all four to the surgery group follows. |
| [Drilon 2008, no. 11](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/#T4) | Twenty-one people received 39 courses. Response was reported for 32 courses, with no objective responses. Eight courses had stable disease for at least six months. Estimated progression-free survival was 40% at six months. The median was 5.2 months. |
| [Han 2010, no. 19](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) | The treatment account and Figure 1 describe local MRI clearance after four cycles of adriamycin and ifosfamide following prior excision. Remission had lasted six months. This supplies no lung-specific comparison. |

**Why keep the MD Anderson result?** McGrory's Discussion distinguishes the two responses in its own six patients from a different center's ten recipients with zero responses. Its reference **5 leads to Patel**. Drilon's Discussion also gives Patel's result via reference 15. Thus the 2013 pointer to 13 works through an intermediary. For clarity, use 11 and 12 directly for the two negative series and retain 13 for the positive series. This qualifies the [earlier reference check](../../2026-12-14-emc-series/han/README.md). The two MD Anderson citation checks share one root in [the ledger](checks.csv).

**Why change the Ogura reference?** The 2013 text attaches no. 12 to Ogura. That is Patel, published 17 years before Ogura. Point to no. 15 and distinguish **23 reviewed from 22 having primary surgery**. The subgroup explains how 22 might arise. The four-person negative treatment finding holds. This is a reporting correction to a historical comparison. It leaves the 2013 study's own [response count and survival questions](../surgery/README.md) unchanged.

## Did most of the historical group receive similar treatment?

The 2013 paper describes the earlier two-center regimens as mostly anthracycline based. The [2012 Italian paper, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) makes the same comparison. Its local references 20, 21, 23 and 24 lead respectively to Drilon, McGrory, Patel and Han. The two Italian reports quote the same historical groups, so this wording supplies no independent confirmation.

Drilon's Results call doxorubicin regimens the largest subgroup. [All 18 Table 4 rows](courses.csv) give 10 doxorubicin courses and 22 others. The ten include CyVADIC and CHOP, as the table footnote specifies. That is **31.25% of evaluable courses**. Even if every documented doxorubicin course went to a different person, those rows identify at most ten of 21, short of a majority.

A broader reading is possible. Doxorubicin is one anthracycline. Eight courses are grouped as investigational and the seven missing course outcomes lack individual regimen assignments in Table 4. At least seven additional qualifying courses would be needed for a majority of 32, or ten for a majority of 39. Assigning even all seven missing courses would give 17 of 39 without any further qualifying drugs from the other group. Assigning some investigational courses as well could change the conclusion. A patient majority requires at least one additional distinct person beyond the maximum ten, potentially more if people contributed repeated courses. No such mapping is reported. **Use the documented drug and course count.** These stress tests cannot identify the actual treatment mix.

Likewise, 8/32 = 25% is a proportion of courses. No whole number out of 21 rounds to 25% at percentage-point precision. Drilon's own Table 5 explicitly separates courses from patients despite shifting terminology in Results. The 2013 phrase “median-PFS” attached to 40% conflates the name of the measure with a landmark rate. Keep the original 40% and the median in months separate. The [prior endpoint check](../../2026-12-13-emc-audit/drilon/README.md) details the missing progression times. No pooled or comparative efficacy estimate follows.

## Coverage and limits

- [Plan](plan.txt) and [retrieval receipts](sources.json) cover a previously known, targeted calibration case. Checked 16 December 2026 against the review cutoff of 15 December. Evaluated the 2013 public text and both PDF versions, original reports as linked above, the 2012 paper's two sunitinib histories and historical comparison, and the relevant [Italiano 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3811906/) results. The conventional bone tumor comparison belongs outside EMC outcomes. No supplemental data file appeared in the 2013, Drilon or 2012 XML. The [index audit](../surgery/README.md) checked the two submitted figure files.
- **Evidence limits.** Patel and Ogura were checked at abstract level. Full-text requests returned an access barrier or HTML preview. The McGrory archive supplies prose and references. Prior work flags [uncertain survival linkage](../../2026-12-14-emc-series/han/README.md) and [possible Patel overlap with Saleh](../../2026-12-14-emc-interferon/overlap/README.md). Distinct cohort counts cannot guarantee distinct people. Do not assume contemporary pathology or response criteria across these reports.
- For background checks see the ledger. [Kawaguchi 2003](https://pubmed.ncbi.nlm.nih.gov/12599237/), included in the 2013 introduction's range 11–15, has 42 cases but no usable chemotherapy count in the abstract. The publisher routes were inaccessible. [Gelderblom 2008](https://pubmed.ncbi.nlm.nih.gov/18378543/) was available at abstract level. [Hinrichs 1985](https://pubmed.ncbi.nlm.nih.gov/3967207/) was checked at abstract level for the chromosome claim. Earlier priority and molecular assay history remain pending. The nine records checked through PubMed XML showed no linked corrections. **Gelderblom was outside those nine.** Its Europe PMC record links an [erratum on page 618](https://doi.org/10.1634/theoncologist.2007-0237erratum). Crossref confirms the title and page. Neither the publisher HTML nor PDF was accessible. Its effect on the background statement remains open. [Notice receipts](../identifiers/notice.json). Crossref records checked for the ten antecedents showed no update links. These checks can miss unlinked notices.
- **Next step.** Check any recovered Patel or Ogura full report for exact treatment groups, time windows and ten-year outcomes. Seek a public Drilon regimen breakdown for the seven missing and eight investigational courses before assigning an anthracycline majority. Wider claims of priority, “only” prior responses, cohort size ranking and independence need systematic full-text assessment and human review. This AI check supplies no prevalence estimate.

Run `python -B check.py` here. The course inputs reuse the [prior extraction](../../2026-12-13-emc-audit/drilon/table4.csv). For archive verification save evaluated items under the manifest filenames outside Git and run `python -B check.py ../raw` with lxml. Hashes include web metadata that may change. The archive mode tests the references against the 2013 XML, the alternate 2012 mapping, primary source passages and each regimen count against Drilon's XML.
