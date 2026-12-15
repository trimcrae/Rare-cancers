---
id: DOC-EMC-POLLACK-COMPANION-20261215
title: Why a 78% complete response claim fails the trial check
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Verify trial denominators, response categories and follow-up in and around the Pollack study.
scope: Doxorubicin plus pembrolizumab, its cited reports and a targeted check of secondary descriptions.
audience: [external reviewers, maintainers]
---

# Zero complete responses in the trial cited for 78%

**A 2023 article reports a 78% complete response rate for a 37-person sarcoma trial that included one patient with extraskeletal myxoid chondrosarcoma (EMC). The original table accounts for all 37 with no complete responses.** This is a consequential discrepancy across diagnoses. It does not establish what happened to the individual with EMC.

## A verifiable correction candidate

[Husain et al., printed p. e235, right column](https://pmc-oa-opendata.s3.amazonaws.com/PMC10166169.1/PMC10166169.1.pdf#page=3) and [PMC text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10166169/) identify the trial by number, regimen, sample size and reference 55. The sentence describes randomization, a 78% complete response rate and median overall survival not reached. [Pollack et al., Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7489365/#cbr200012t1) and [the registry](https://clinicaltrials.gov/study/NCT02888665?tab=results) establish a single-group, nonrandomized trial.

| Best response, both phases combined | Count |
|---|---:|
| Partial response, confirmed | 7 |
| Stable disease | 22 |
| Progressive disease | 7 |
| Not evaluable | 1 |
| Complete response, by subtraction | 0 |

The published **median overall survival was 27.6 months**. Only the upper confidence limit was unreached. Two different quantities give 29/37 (78.4%). Seven partial responses plus 22 stable cases total 29. Separately, 29 people had a progression-free survival event, meaning progression or death. The two sets can differ. Neither records complete response. The source of the discrepancy is unknown.

**Suggested wording for human verification.** In the nonrandomized study of doxorubicin plus pembrolizumab, four of 31 phase 2 participants (13%) and seven of 37 participants across both phases (19%) had confirmed partial responses. Median overall survival across both phases was 27.6 months.

## Why the conference abstract matters

[Husain Table 2, printed p. e237](https://pmc-oa-opendata.s3.amazonaws.com/PMC10166169.1/PMC10166169.1.pdf#page=5) lists 22% overall response and 7.8 months median progression-free survival in the row printed “Doxorubicin/pemrolizumab”. References 55 and 63 are reports of the same study.

- **2019.** The [meeting abstract](https://doi.org/10.1200/jco.2019.37.15_suppl.11009), recovered from the [Crossref record](https://api.crossref.org/works/10.1200/jco.2019.37.15_suppl.11009), explicitly identifies the trial. It gives 22% response including phase 1, 59% stable disease and 81% disease control. Under ordinary whole-percent rounding among 37, these imply eight responses and 22 stable cases. It does not establish eight confirmed responses.
- **2020.** The full article reports seven confirmed partial responses and mentions two unconfirmed partial responses. Adding the latter to seven cannot recover the earlier eight. There is no case-level explanation of the change. Both the abstract and full article give median progression-free survival of **8.1 months**, with different confidence limits. Neither supports 7.8 months or 78% complete response.
- **2021.** Registry results confirm the 13% phase 2 rate and the 8.1-month median across phases. Time to response and response duration each have a denominator of five. The reason for using five is unclear. Those measurements cannot stand for the full group of seven confirmed responders or for the EMC participant.

The [protocol, pp. 35 and 60](https://cdn.clinicaltrials.gov/large-docs/65/NCT02888665/Prot_SAP_000.pdf) specified replacement of unevaluable phase 2 participants and a threshold of ten responses among 35. Holding the four observed responses fixed, even four more successes and a successful replacement for the one unevaluable patient would yield nine. This generous bound does not require knowing that patient's phase. The protocol permits chondrosarcoma (p. 19) and specifies chest CT (p. 46). Neither identifies a lung target or response.

## Does another source resolve the EMC outcome?

[One later account](https://pmc.ncbi.nlm.nih.gov/articles/PMC12362722/) repeats the five chondrosarcoma cases and three regressions but gives the precise size reduction only for a conventional case. [Another table](https://pmc.ncbi.nlm.nih.gov/articles/PMC9853527/) cites Pollack under pembrolizumab. It cannot establish a single-agent effect. The [separate 30-person trial](https://clinicaltrials.gov/study/NCT03056001?tab=results) excluded chondrosarcoma by wording, and its posted histology rows do not list EMC. Its [supplemental eligibility criteria](https://ndownloader.figshare.com/files/39934641) and four other attachments provide no Pollack patient key.

Maintain the [earlier conditional reading](../../2026-12-13-emc-validation/adjudication/README.md) unless a source confirms that the five plotted lines represent all five people. These external records do not assign the individual outcome. The 78% finding emerged during follow-up and is outside any fixed correction sample. Prioritize human verification of pp. e235 and e237 against the trial table before a separate journal inquiry. No change to treatment advice follows.

## Coverage and reproduction

On 15 December the [search](sources.json) checked PubMed, Europe PMC, ClinicalTrials.gov, Crossref, article references, GEO and DataCite. The [screen](screen.csv) combines PMC-linked records from 98 PubMed citations to Pollack, five to Husain, 17 author-search results and 36 results for either trial identifier in Europe PMC. After deduplication and removing Pollack, 122 XML bodies and six PDF texts were screened. The subtype flag is a broad text cue. Following up the trial number, relevant citations and subtype mentions yielded no independent participant key. Only Husain matched the literal 78% phrase. Abbreviations, paraphrases, attachments and figures can escape this search. It cannot rule out propagation.

No linked correction appeared in Crossref updates, PubMed links or focused title searches. One initial quoted PubMed query missed even the papers themselves. The replacement word-based searches recovered the originals. The Oxford journal page and PDF were inaccessible directly. PMC holds the typeset PDF and XML. Pollack's PMC article XML was accessible. Publisher text of the 2021 letter and reply was unavailable. No trial-number dataset surfaced in GEO or DataCite. These are AI-assisted checks pending independent human review.

Run `python -B check.py` for [counts](counts.json) and internal checks or `python -B check.py ../raw` with the saved inputs, lxml and pdftotext to verify hashes, screening and key source passages. [Initial question](plan.txt).
