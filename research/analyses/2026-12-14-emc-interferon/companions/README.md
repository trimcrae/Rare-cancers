---
id: DOC-EMC-CANADA-COMPANIONS
title: The Canadian interferon case and an MRI study that cannot yet predict lung spread
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test for companion reports of the 1995 case and check which Canadian data link imaging, site and outcome.
scope: Author and institutional records for Rubinger, plus a separate sensitivity analysis of two Toronto series.
audience: [external reviewers, maintainers]
---

# Is there a second account of the interferon response?

**No additional patient history could be securely linked through these authors or institutions.** The [1995 PubMed record](https://pubmed.ncbi.nlm.nih.gov/7606973/) indexes a middle-aged man, secondary lung tumors, radiography and “Neoplasms, Unknown Primary.” The abstract says “of unknown cause.” Treat the unknown primary as an indexing clue until checked against the clinical text. Neither phrase establishes a tumor originating in the lung. The abstract describes 16 months of treatment. It gives neither the time to improvement nor how long improvement lasted.

[Crossref](https://api.crossref.org/works/10.1378/chest.108.1.281) identifies Morel Rubinger, Ian H. Plenderleith, Morley Lertzman and Ann J. Worth. PubMed gives a Winnipeg first-author affiliation. Two other matches to pairs of surnames concern breast cancer in British Columbia, in [1993](https://pubmed.ncbi.nlm.nih.gov/8246030/) and [1994](https://pubmed.ncbi.nlm.nih.gov/8114832/). The former includes M Rubinger and IH Plenderleith. These connections justified widening the search. They cannot identify where the patient was treated.

Of five local disease-term records, only Rubinger has a Winnipeg or Manitoba affiliation. The others concern [chondroid lipoma](https://pubmed.ncbi.nlm.nih.gov/8865499/), [EWSR1-NFATC2](https://pubmed.ncbi.nlm.nih.gov/30994538/), [GREB1-rearranged uterine tumors](https://pubmed.ncbi.nlm.nih.gov/31094921/) and [extraskeletal chondrosarcoma after hip replacement](https://pubmed.ncbi.nlm.nih.gov/38096339/). The last abstract does not establish the myxoid subtype. The [three Ontario pulmonary cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC7492874/) describe observation without systemic intervention. See the [prior review of all three](../../2026-12-14-emc-lung-growth/natural/README.md). Keep these histories separate from the interferon exposure.

## A separate Canadian finding about lung risk

**14 December update.** The [publisher tables](../../2026-12-14-emc-nagoya/toronto/README.md) confirm eight distinct lung cases and 34 classified contrast scans. The following abstract-only range and hypothetical group of 38 are superseded. See [two revised examples using the actual margins](../../2026-12-14-emc-nagoya/bounds/README.md).

[Ashburner et al., publisher abstract](https://link.springer.com/article/10.1007/s00256-025-05050-w) and [PubMed](https://pubmed.ncbi.nlm.nih.gov/41074947/) report pretreatment MRI in 44 patients with extraskeletal myxoid chondrosarcoma (EMC). They report pulmonary metastases in three cases before surgery and five after surgery (14–128 months), plus four patients with lymph node spread on preoperative imaging. The abstract does not explicitly say whether a patient can appear in both lung counts. Five to eight distinct people could contribute. There are 25 EWSR1::NR4A3 and six other NR4A3 fusion cases. None of the site counts by itself identifies a particular fusion. No link to the interferon case was found.

The authors report an association between a “solid” pattern of contrast enhancement in the primary tumor and metastatic disease (P = 0.035). **The abstract cannot tell us whether this feature predicts later lung spread.** Some patients already had metastases. The reported enhancement percentages also point to a smaller analysis group.

| Possible number with enhancement classified | Solid (18%) | Mixed (53%) | Sparse (29%) |
|---:|---:|---:|---:|
| 17 | 3 | 9 | 5 |
| 34 | 6 | 18 | 10 |
| 38 | 7 | 20 | 11 |

These are all possibilities for three exhaustive, mutually exclusive counts sharing a denominator up to 44 and rounded to whole percentages. This could simply reflect which patients had contrast imaging. The actual denominator, exclusions and statistical model require the methods and tables.

### Why the P value cannot answer the lung question

Here is one deliberately hypothetical comparison. Suppose 38 have classified scans. Three of seven with solid enhancement and two of 31 others have any metastasis. A two-sided Fisher exact test gives P = 0.03463, rounding to 0.035. The following **invented** allocations both give that result and every reported site count. Each cell lists counts for four exclusive categories in this order — preoperative lung alone, postoperative lung alone, nodes alone, nodes plus preoperative lung. The remaining patients in each group have no recorded metastasis.

| Example | Solid (7) | Mixed or sparse (31) | Unclassified (6) | Postoperative lung spread among classified |
|---|---|---|---|---|
| A | 0, 0, 3, 0 | 0, 2, 0, 0 | 2, 3, 0, 1 | 0 of 7 versus 2 of 31 |
| B | 0, 3, 0, 0 | 0, 0, 2, 0 | 2, 2, 1, 1 | 3 of 7 versus 0 of 31 |

Even the direction reverses. These examples assume all postoperative lung cases are new, one person has both nodal and pulmonary disease, and all six unclassified patients have metastases. The examples illustrate missing information. They carry no probability weights, do not reconstruct actual records and cannot verify the authors' test.

### Could another series supply the missing cases?

The MRI study cites [Basile et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32910462/) at reference 11. Four author surnames and initials match (Demicco, Ferguson, Griffin and Wunder), with Mount Sinai Hospital, Toronto affiliations. Basile reports 9.3% nodal spread for EMC within 2,689 extremity soft-tissue sarcoma cases. If rounded to one decimal from whole counts, the smallest possible fraction is 4/43. The similar 4/44 in Ashburner counts nodes **before surgery**, in a series selected for available pretreatment MRI. Neither overlap nor identical nodal ascertainment is established. Do not add the counts or assign Basile's mixed-sarcoma survival to EMC.

## Coverage and next step

The [plan](plan.txt) concerned the interferon case. The MRI analysis is exploratory. The [screen](screen.csv) covers 86 distinct PubMed records across eight searches. Author and disease terms returned ten, pairs of surnames three, alternate names and broader disease terms two, initials during 1990–2000 returned 41, and mixed local sarcoma titles during 1980–2015 returned ten. The national and local queries returned 25 and five respectively after explicit grouping of disease names, historic labels and NR4A3 terms. A targeted Toronto author check returned both reports. The [receipts](sources.json) include preliminary queries superseded by the grouped searches, ignored name variants and separate differential diagnosis probes. The final search counts use only keys with result IDs. This is a title and indexed metadata screen with targeted text review. Namesakes, missing affiliations, unindexed abstracts and different referral teams limit sensitivity.

- Across four Crossref name and title searches only the index paper matched one of the four exact family names. [University of Manitoba](https://mspace.lib.umanitoba.ca/) searches returned four records each for the disease phrase and Plenderleith, with no linked case in the displayed metadata, and zero combining chondrosarcoma with Rubinger or Lertzman. [CancerCare Manitoba](https://www.cancercare.mb.ca/search/index.html?q=Rubinger) displayed six Rubinger results with no linked history in the snippets. The chondrosarcoma search returned none. UBC and Toronto library routes were blocked. The BC Cancer page did not yield usable results.
- Five [Canadian registry search](https://clinicaltrials.gov/search?term=%22myxoid%20chondrosarcoma%22&locStr=Canada) matches contained the disease phrase in eligibility text. This cannot identify enrollment or connect a person to this case. No patient linkage is claimed from a trial listing.
- The two Toronto reports were current on Crossmark at retrieval. The MRI PDF route returned the abstract page. No linked dataset emerged in DataCite or Figshare. OpenAlex marked the article closed. The suggested public Wiley PDF for Basile returned 403. No full-text adjudication of these cohorts was possible here. Prioritize the MRI table of contrast availability, precise outcome definition, overlap of sites and new lung events among initially lung-negative patients. Leave the MRI association out of any lung-specific risk model pending those checks.

Run `python -B check.py` offline. Add a directory with responses saved by receipt key to check hashes and reproduce the indexed evidence checks. The calculations and source readings are AI-assisted and await independent human review.
