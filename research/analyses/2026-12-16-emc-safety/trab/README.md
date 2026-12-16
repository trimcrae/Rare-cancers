---
id: DOC-EMC-SAFETY-TRAB-20261216
title: What the five treated patients tell us about trabectedin
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconstruct safety and progression results and test how later authors describe them.
scope: Diagnosis screen rank 297, the Japanese phase II trial and selected citing reports.
audience: [external reviewers, maintainers]
---

# What the five treated patients tell us about trabectedin

**Both EMC patients in this subgroup had a severe decrease in neutrophils**, the white blood cells that help fight infection. This follows from [Morioka et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) Tables 2 and 3. Two of five treated patients had EMC, and **all five** had a grade 3 or higher neutrophil decrease recorded as an adverse drug reaction. This deduction depends on the safety table covering those same five patients, as the text indicates. Neither fever nor an infection follows from a low count. Two cases cannot establish the risk for another patient.

[Table 3 counts](safety.csv) include only reactions seen in at least two patients, plus the summary. For any reaction affecting k of five, at least max(0, k − 3) and at most min(2, k) had EMC. A term missing from the list could still affect one patient. The paper reports cycle extensions in all five and a dose reduction in EMC case 1 for increased creatine phosphokinase. These fit with the reported absence of toxicity withdrawals. The 47-day maximum cycle interval needs clarification given the 42-day wording and toxicity delay rule on p2. The paper does not assign the longest interval to a cause or patient.

## Which comparison is available?

[Verma et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8460345/) p54 refs 15–16 give both diagnoses and the correct pair of pooled medians. The [parent trial abstract](https://pubmed.ncbi.nlm.nih.gov/25795406/) distinguishes 76 randomized from 73 analyzed after pathology review in JapicCTI-121850. Eligibility included up to four prior regimens and intolerance or lack of response. The trial-wide 4.7-month difference is between two group medians. The [earlier trial check](../../2026-12-16-emc-recurrence/trial/README.md) links the crossover study and central pathology. Keep one set of two EMC cases.

Morioka pp2–4 specify recent progression, with imaging in the preceding 14 days compared with an assessment within six months. Table 1 gives prior times to progression of 8.7 and 1.1 months. Neither gives an untreated lung growth rate. Both EMC patients received trabectedin and had stable disease as best overall response. Case 2 had a measured decrease in lung target lesions. The partial response occurred in a patient with **mesenchymal chondrosarcoma (MCS)**, a different disease. All three patients receiving supportive care alone had MCS. The conclusion on pp6–7 can describe the mixed comparison. It cannot establish how either EMC case would have fared without treatment.

## Reconstructing the curve

In [Table 2](rows.csv), an asterisk means a censored observation. Keep the elapsed time. At each event the Kaplan–Meier estimate multiplies the previous estimate by the fraction of the risk set remaining event free. Case 6 stopped for progression but has a centrally reviewed censored time at 0.5 months and unevaluable best response. Using the stop reason as an event would move the control median to 0.5. Case 5 withdrew to seek different treatment and has matching uncensored progression-free survival (PFS) and survival times. The event type cannot be distinguished from rounded times.

| Population | PFS times in months, ordered | First time at or below 50% |
|---|---|---|
| Treated, both diagnoses | 7.4, 7.5, 12.5, 13.0, 22.2* | 12.5 |
| Supportive care, MCS | 0.3, 0.5*, 1.0 | 1.0 |
| Treated, MCS only | 7.5, 12.5, 22.2* | 12.5 |
| Treated, EMC only | 7.4, 13.0 | 7.4 |

The last two rows test attribution. For the two EMC cases report both values. An ordinary midpoint would be 10.2 months. Figure 1 agrees with the mixed calculation, including the eight displayed risk counts per arm through month 21, interpreting dashes as empty sets. The treated curve steps to 80%, 60%, 40% and 20%. The control curve stays at two thirds after the censoring. Six-month PFS of 100% among treated patients checks.

**Reversal.** [Masunaga et al., ref 20](https://pmc.ncbi.nlm.nih.gov/articles/PMC11545360/) seemed to assign the pooled median to three MCS cases. Those three independently give the same median. The interval matters. Inverting 95% pointwise complementary log-log bands with Greenwood variance gives 7.4 to unreached for five and 7.5 to unreached for three. This tests one method using rounded times. The original software settings are unknown.

* [Tlemsani et al., ref 27](https://pmc.ncbi.nlm.nih.gov/articles/PMC9862566/) describe MCS using the interval starting at 7.4. That first event was in EMC.
* [Dudzisz-Śledź et al., p14](https://pmc.ncbi.nlm.nih.gov/articles/PMC10527018/) describe all five but give 7.5 for the lower limit. A three-person recalculation could explain it. The cited mixed report prints 7.4. Reference 55 in the same paragraph is a single-arm GDC-0449 study. Use 112 for the trabectedin subgroup and 111 for the parent.
* Povo-Retana et al. in [2020, ref 12](https://pmc.ncbi.nlm.nih.gov/articles/PMC7590144/) and [2024, ref 27](https://doi.org/10.3390/molecules29020331) split one phase II study into phase II EMC and phase III MCS. The [public correction](https://doi.org/10.3390/molecules30112472) concerns affiliation 3 alone. Both reports share the [existing phase issue](../../2026-12-16-emc-systematic/registry/checks.csv). Common wording cannot prove direct copying.

## Keep the Indian series separate

Verma's 20 patients have no individually identifiable EMC case. The named mesenchymal case cannot establish EMC enrollment. Table 1 prints 5 (0) for performance status 2 where the text and denominator give 25%. The two reported febrile neutropenia cases need grades. [CTCAE v4.03, p3](https://evs.nci.nih.gov/ftp1/CTCAE/CTCAE_4.03/CTCAE_4.03_2010-06-14_QuickReference_5x7.pdf) allows grades 3–5 for that term. Check attribution, terminology and possible grade 5 events before accepting or rejecting the statement about no grade 3/4 toxicity.

Table 2 accounts for 11 responders or stable patients out of 20. Even adding three unassessed patients would leave fewer than the 16 implied by 80% clinical benefit. The definition needs checking. [Demetri et al., ref 12](https://pmc.ncbi.nlm.nih.gov/articles/PMC5070559/) require at least 18 weeks for stable disease to count toward benefit. Their reported 34% could rise to roughly 61% under a broader definition. None of these external checks describes EMC safety or response.

## Recheck and continue

AI checks only. See [plan](plan.txt), [ledger](checks.csv) and [retrieval receipts](sources.json). Run `python -B check.py` here. Add a source directory argument for SHA-256 checks, XML table comparisons, citation anchors and selected figure pixels using lxml, PyMuPDF and Pillow. Receipt keys under items name the files. Failed requests and nonarticle HTML responses are retrieval history only.

The [PubMed cited-by set](citations.csv) has 24 links to Morioka, 22 with article XML inspected including two ranged references without a direct anchor. [OpenCitations](leads.csv) adds 19 DOI leads after removing matches and two PMID aliases. OpenAlex reports 45 citations for Morioka and one for Verma. PubMed, Europe PMC and OpenCitations returned none for Verma. Coverage remains open. Crossref update checks identified the affiliation notice among the first citing set. No clinical correction surfaced in that check.

Next, retrieve the remaining citing passages, starting with the [pazopanib trial](https://doi.org/10.1016/S1470-2045(19)30319-5). Check for a true comparison before assigning any transfer. For independent human review, compare pages 3–4 and 7 of Morioka for the safety denominator, the censor mark for case 6 and the lower confidence limit, then compare the exact citations above.
