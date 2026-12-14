---
id: DOC-EMC-NAGOYA-COMPANION
title: Nagoya companion search and four EMC records in Japan's C-CAT cohort
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether shared authors or mixed sarcoma series resolve a pazopanib lung history.
scope: Author, institution and Japanese cohort searches plus an exploratory subgroup calculation.
audience: [maintainers, external reviewers]
---

# Four recorded EMC diagnoses, no linked lung response

The search did not resolve the subtype or conflicting dates for [Aiba case 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC8284672/). Keep it outside EMC outcome estimates. It did uncover a count missing from a previous [retrieval screen](../../2026-12-14-emc-pediatric/aliases/hits.csv). **Four Japanese patients with a recorded EMC diagnosis appear in a national study. The report does not tell us which drugs any of them received.**

## What can the published totals rule out?

[Japan's C-CAT study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10859616/) examined soft tissue sarcoma records registered June 2019 to February 2023. The [Table S1 spreadsheet](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/CAS-115-575-s001.xlsx) gives four extraskeletal myxoid chondrosarcomas in row 20, separate from two mesenchymal chondrosarcomas. Its 54 diagnosis counts sum to 1,761. This establishes inclusion by recorded histology. Molecular confirmation and lung involvement remain unknown.

An exploratory calculation uses the two overlapping ways the authors grouped patients. EMC belongs to “Other sarcoma” in the individual histology rows and to translocation-related sarcoma (TRS) by the Methods definition. Tables 1–3 give best overall response for first use of each drug. They do not separate lung changes, pretreatment growth or the number receiving each drug specifically in EMC.

Subtract the five individually reported TRS histologies from each TRS row, category by category. These are alveolar soft part sarcoma, Ewing sarcoma, myxoid/round-cell liposarcoma, solitary fibrous tumor and synovial sarcoma. Assume nonoverlapping histology rows and consistent coding between Methods and tables. The only Ewing label in Table S1 is Ewing sarcoma of soft tissue (38, row 19). Myxoid/round-cell liposarcoma (58, row 37) matches the Results count for myxoid liposarcoma. Leave the mixed rhabdomyosarcoma row alone. Remaining counts **include other diagnoses**.

| Drug | TRS | Remaining | Complete | Partial | Stable ≥180 days on drug | Other stable | Progression | Possible EMC objective responses |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Trabectedin | 43 | 3 | 0 | 0 | 0 | 0 | 3 | 0 |
| Eribulin | 53 | 6 | 0 | 1 | 1 | 2 | 2 | 0–1 |
| Pazopanib | 83 | 20 | 2 | 2 | 3 | 5 | 8 | 0–2 |

For trabectedin, the five rows cover 40 of 43 patients, including all 22 whose best response was better than progression (one complete response, three partial responses and 18 with stable disease). Under those assumptions, **if any EMC patients were evaluated on trabectedin here, all had progression as their best recorded response**. Zero evaluated EMC patients is also compatible with these totals. This cannot establish drug effectiveness or support a treatment decision. Do not sum patients across drugs.

The pazopanib Results attribute all three complete responses to other diagnoses, including two desmoplastic small round cell tumors. This rules out assigning either remaining TRS complete response to EMC. Only the two remaining partial responses are candidates.

For each response category, cap the remaining count by the corresponding “Other sarcoma” cell and by four. Cap the sum of complete and partial responses at four. A sensitivity calculation leaving both Ewing and myxoid/round-cell liposarcoma unsubtracted relaxes the upper limits for objective responses to 1, 4 and 3 respectively. The separate [doxorubicin Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/CAS-115-575-s007.docx) groups 99 under “Other sarcoma” and gives no equivalent TRS breakdown.

**Table check.** In the [typeset PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/PMC10859616.1.pdf) and PMC Table 3, the non-liposarcoma row gives 182 patients but response cells sum to 181 (3 + 18 + 25 + 74 + 61). Stable counts for liposarcoma and its complement give 14 + 74 = 88 against 89 overall. Do not impute a correction. This separate breakdown is unused above. Individual histology rows and the TRS split each reconcile by response category to the totals in all three tables.

## Other leads

- [Tokai lung series](https://pmc.ncbi.nlm.nih.gov/articles/PMC8590959/) shares two investigator names and Nagoya City affiliations. All 92 received lung surgery or ablation during 2008–18. Four had a broad diagnosis only, as [previously assessed](../../2026-12-14-emc-mie/multi/README.md). No explicit link to the Aiba case emerged. Prior treatment status cannot exclude a later procedure. [Tokai knee series](https://pmc.ncbi.nlm.nih.gov/articles/PMC12166638/) lists three EMC patients among 63 surgical patients at eight hospitals in 2008–19. These figures cannot be combined.
- [Kanazawa carbon ion series](https://pmc.ncbi.nlm.nih.gov/articles/PMC5893521/) Table 1 provides a separate local outcome. Case 5 had viable cells on biopsy at six months yet 36 months of reported local control. The two lung metastasis deaths in the table concern osteosarcoma. A [surgical infection series](https://pmc.ncbi.nlm.nih.gov/articles/PMC6325841/) also includes EMC. Neither links the lung course. The [zaltoprofen study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/) concerns models.
- The [Tokai bone metastasis series](https://pubmed.ncbi.nlm.nih.gov/40698671/) includes 59 patients and a shared investigator name. Its abstract leaves subgroup outcomes unresolved. The publisher denied access here, as for the [national surveillance report](https://pubmed.ncbi.nlm.nih.gov/33283234/) and [Kanazawa dosing series](https://pubmed.ncbi.nlm.nih.gov/27272802/). Next, seek a public accepted manuscript or repository table for the bone series, specifically checking joint lung disease, subtype and named cohort links.

## Reproduction

[Plan](plan.txt) and [source receipts](sources.json). The C-CAT calculation arose during screening. Ten PubMed searches, Europe PMC records with numeric IDs and three references yielded [180 distinct records](screen.csv). Five ranked Crossref searches checked additional title and author leads. PubMed flagged unmatched quoted variants Nagoya-shiritsu and Tokai Musculoskeletal. Separate searches included Nagoya City and unquoted Tokai terms. Investigator matches use exact full names and can miss variants or conflate namesakes. Automated text flags cover 114 linked PMC texts using XML paragraphs and tables or HTML article content. Blank means no linked text scanned. Only targeted leads and supplements were inspected in depth. This AI-assisted screen awaits human checking.

Run `python -B check.py` with lxml for offline [table arithmetic](ccat.csv) and inventory checks. Add a directory of saved responses keyed by receipt name to verify hashes, regenerate the screen in memory, and check the source rows and supplementary files.
