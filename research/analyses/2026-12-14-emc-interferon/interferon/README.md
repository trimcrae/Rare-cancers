---
id: DOC-EMC-INTERFERON-EXPOSURE
title: One interferon course with progression and another with no linked response
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Seek additional evidence behind descriptions of interferon treatment for extraskeletal myxoid chondrosarcoma.
scope: Three named reports, public full-text searches and mixed sarcoma records.
audience: [maintainers, external reviewers]
---

# What else happened on interferon?

**One course had progression as the best recorded response.** This appears only at the level of a treatment row. A separate paper documents ongoing treatment with beta-interferon. The two reports give no specific measurements of lung tumors on these treatments. Neither identifies a second course of the exact product in the 1995 case report.

| Primary evidence | What can be linked | Missing information |
|---|---|---|
| [Rubinger et al., 1995](https://pubmed.ncbi.nlm.nih.gov/7606973/) | The abstract describes a response during 16 months of interferon alfa-2b treatment in a person with lung metastases. | Treatment length alone cannot tell us time to response or how long a response lasted. |
| [Patel et al., 1995](https://pubmed.ncbi.nlm.nih.gov/7900708/) | In an 11-person series, one patient was on **beta-interferon**. Ten received chemotherapy. | The no-objective-response statement refers to cycles of chemotherapy. Whether this person was one of those ten, had lung disease, or had an assessment on interferon is unclear from the abstract. |
| [Drilon et al., 2008, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/table/T4/) | One **interferon** course has a 1 in the progressive disease column and blank entries in both stable disease columns. The [article XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC2779719.1/PMC2779719.1.xml) and table page agree. [Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/table/T5/) separately summarizes Rubinger's partial response. | Type of interferon, treatment site, duration, pretreatment growth and individual assessment method are unavailable. Progression overall cannot establish which lesion changed. |

Drilon accepted radiologic or clinical assessments. Rechecking all 18 regimen rows reproduces 11 courses with progression, 13 with stability under six months and eight with longer stability. These were [32 assessed courses in 21 people](../../2026-12-13-emc-audit/drilon/README.md). Of 39 total courses, 32 were for metastatic disease. Between 25 and 32 can be both metastatic and assessed. Even the indication for the interferon row remains uncertain. [Site totals](../drilon/README.md) cannot identify the recipient. No case-level genetic result is linked to the treatment row. Different centers and labels do not prove patient independence. These three publications cannot supply a response rate.

## Where later wording could mislead

- [Davis et al., Introduction, references 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/) include beta-interferon in a list of therapies across series showing no measurable responses. Their references point to Drilon and Patel. One gives an outcome with no subtype, the other a subtype with no linked outcome in the abstract. Do not join those pieces across papers to code a failure on beta-interferon.
- [Villert et al., Discussion and reference 31](https://pmc.ncbi.nlm.nih.gov/articles/PMC4579798/) mention several studies of interferon alfa-2b. The attached citation leads to Rubinger alone. [An intracranial case](https://pmc.ncbi.nlm.nih.gov/articles/PMC5708947/) discusses beta-interferon but describes postoperative radiotherapy and temozolomide. Its [erratum](https://pmc.ncbi.nlm.nih.gov/articles/PMC5815816/) concerns the author list and affiliation.
- [A pulmonary primary](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487864/) stained for interferon beta. [A molecular series](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/) describes an interferon response pathway. Both are unsuitable for identifying administered treatment. In [a cabozantinib trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/), prior interferon alpha was explicitly linked to alveolar soft part sarcoma.

## Trials and other unresolved groups

[ClinicalTrials.gov results](trials.csv) include 23 records from a broad soft tissue sarcoma or chondrosarcoma query with interferon intervention terms, three with results posted. No explicit EMC term matched the registry records under the article patterns. The narrower query combining disease and drug terms returned zero.

- [NCT00026416](https://clinicaltrials.gov/study/NCT00026416) describes a soft tissue or bone sarcoma study without an enrollment count in the retrieved record. [NCT01957709](https://clinicaltrials.gov/study/NCT01957709) reports eight enrolled. The named diagnoses are synovial sarcoma and myxoid/round cell liposarcoma. [NCT03056599](https://clinicaltrials.gov/study/NCT03056599) lists interferons among candidate agents for a local injection study. Its [pilot](https://pubmed.ncbi.nlm.nih.gov/32299817/) concerns local responses to microdoses. These records cannot establish an EMC treatment assignment.
- [Yi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3282074/) report five soft tissue sarcoma patients among 40 in two trials with no objective regression. The histologies are insufficiently resolved. [Harris et al.](https://pubmed.ncbi.nlm.nih.gov/3948193/) report one partial response among 20 on beta-interferon. The abstract does not identify EMC. [Noorda et al.](https://pubmed.ncbi.nlm.nih.gov/14508836/) report four interferon-gamma exposures during limb perfusion. The myxoid chondrosarcoma mention in a [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12055889/) refers to a different series. None permits attribution to EMC.

## Search boundaries and replay

[Plan](plan.txt) · [Queries, timestamps, failures and hashes](sources.json) · [PubMed records](articles.csv) · [Text flags](flags.csv).

On 14 December 2026, four PubMed routes returned four disease/alias matches, ten broader chondrosarcoma matches, 41 mixed sarcoma matches and ten records linked by trial identifiers, 62 distinct. One quoted phrase for myxoides was not recognized. The other two disease-query matches, [8689636](https://pubmed.ncbi.nlm.nih.gov/8689636/) and [8689637](https://pubmed.ncbi.nlm.nih.gov/8689637/), concern gene deletions. Many mixed studies lack a clinical subtype in indexed text. Historical treatment and limb-perfusion reports without accessible patient tables remain unresolved. The [Toma](https://pubmed.ncbi.nlm.nih.gov/21573659/) publisher download returned payment required.

A PMC query returned 152 records including 60 in the [previous archive of 944](../../2026-12-13-emc-trials/survey/frame.csv). Fourteen PMC links from the mixed and registry-linked PubMed sets added 13 more. Across 1,049 distinct texts, 100 had both a potential disease label and a drug term. The counts in the flags file are matching text units, including paragraphs, table rows and captions, which can overlap. The screen checked drug contexts and followed clinical leads. False matches include unrelated meanings of EMC, conference abstracts about different patients and experimental studies. This search can miss unnamed subtypes, non-English synonyms, text inside images, scanned papers, supplements and references removed before searching. It cannot establish completeness.

Run `python -B check.py` offline. With lxml, add the directory of downloaded responses named by receipt key and the earlier archive directory to check hashes, tables and text flags. An optional third path specifies the earlier frame CSV. The results are AI-assisted and await human review. Seek the Patel full treatment table and Drilon's regimen details before assigning a subtype-specific outcome. Preserve the negative course in discussions of interferon generally.
