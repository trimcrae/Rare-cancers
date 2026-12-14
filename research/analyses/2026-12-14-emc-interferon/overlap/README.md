---
id: DOC-EMC-HOUSTON-OVERLAP
title: How many had lung metastases and could two Houston series overlap?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate pulmonary observations, patients and treatment courses in the historical literature.
scope: Two MD Anderson studies, an overlapping institutional search and later descriptions.
audience: [external reviewers, maintainers]
---

# Nine of ten had lung metastases

**A later paper changes the original observation to ten of ten.** [Lubana et al., PDF pp. 5 and 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC4492482.1/PMC4492482.1.pdf) attribute lung metastases in all ten people to [Saleh et al. 1992](https://pubmed.ncbi.nlm.nih.gov/1451062/), reference 9. The original abstract explicitly says all but one, then describes local recurrence in the only patient without known metastases. A later detection could change a person's status, but the citation gives no updated cohort record. Preserve **9/10 at reported follow-up** for this selected series. It cannot establish that lung spread is inevitable.

Lubana's own case has a new **4 mm right lower lung nodule** on follow-up CT (p. 3). The change from 0.8 cm to 1.6 × 1.1 cm is in subcutaneous tissue behind the right shoulder blade (Figure 6). Figure 7 identifies a new spine lesion. Neither supplies two measurements of the lung nodule. The report describes a breast biopsy and declined chemotherapy. A proposed regimen cannot count as treatment. The dates and imaging do not support a lung growth rate.

## How many people did the Houston reports cover?

[Patel et al., publisher abstract preserved in 2025](https://web.archive.org/web/20250915003340/https://journals.lww.com/amjclinicaloncology/abstract/1995/04000/extraskeletal_myxoid_chondrosarcoma_long_term.14.aspx) agrees with the [PubMed record](https://pubmed.ncbi.nlm.nih.gov/7900708/) after standardizing the beta symbol and dashes. Eleven cases were identified over three decades using records that included Pathology. Ten received chemotherapy. Saleh described ten patients from the same institution's Pathology department. No author surname is shared. No patient link is established.

| Constraint | Implication if the records agree |
|---|---|
| Saleh reports six men and four women. Patel reports nine men and two women. | No more than eight people could be shared, giving at least 13 distinct people. |
| Seven had died by Saleh's cutoff. Three had died by Patel's. | **If every shared person's follow-up in Patel reached at least as far as in Saleh**, at most three of the seven deaths could recur in Patel. Adding all three survivors permits at most six people in common, or at least 15 distinct people. Publication order alone cannot establish that assumption. |
| [Drilon, Table 5 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/#T5) count seven treated in Saleh and ten in Patel. | Under the ordered follow-up assumption, 11–17 distinct treated people could be allowed by these bounds. Without that assumption the lower bound falls to ten. Neither extreme is established. |

If the seven treated people in Drilon's Saleh summary belong to the original ten, **six or seven** must have had lung metastases at some point. Of the nine, three also had spread elsewhere. That leaves six with lung spread alone among reported metastatic sites, of whom three to six could have received chemotherapy. The original times relative to treatment and response by site remain unknown. Drilon describes one slight temporary response in Saleh yet places all seven under progression in the table. A short-lived change could fall short of a formal response. Do not infer that every lesion grew.

## Why 23 courses cannot be read as 23 cycles

Drilon's Table 5 and [Han's Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) assign 14 stable and nine progressing **courses** to ten people in Patel. These tables repeat historical findings. The 23 outcomes clearly exceed the headcount. They also fall below the minimum number of treatment cycles under one simple interpretation. If all ten contributed one integer cycle count each, range two to six and exact conventional median four as reported, the sum can be **34 to 46**. Enumerating the ordered possibilities tests this directly. The units could refer to different treatment periods. Neither a patient-level stability rate nor a lung response follows.

The Patel abstract says one patient was receiving **beta-interferon**. [Davis et al., Introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/) group that drug with several others in series without measurable responses. The primary abstract does not say whether that person belonged to the ten receiving chemotherapy, had lung disease or had an evaluable outcome while taking interferon. [Rubinger et al.](https://pubmed.ncbi.nlm.nih.gov/7606973/) describe a different agent, interferon alfa-2b. Keep these observations separate.

## Related institutional material and remaining gaps

- [Wang et al., PDF pp. 2–3](https://www.nature.com/articles/modpathol2008114.pdf) studied tissue from 1991–2007. Two of 16 records in Table 1 concern lung wedge resections, cases 4 and 14. The 90% and 80% are fractions of cells positive on an EWSR1 test. Neither tumor shrinkage nor a specific NR4A3 partner is established by those fractions. The remaining 14 are primary tumor specimens. The sampling dates and patient links cannot be assigned individually.
- [Bishop et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) started with localized disease in 1990–2016. The [prior review](../../2026-12-13-emc-audit/lung/README.md) identified 12 pulmonary relapses among 13 distant relapses. No link to the older groups was established. [The Roth article preview](https://web.archive.org/web/20240426053329/https://www.sciencedirect.com/science/article/abs/pii/S0011384096800037) includes Patel in the references without usable individual outcomes in the inspected material.
- The live Patel publisher routes were restricted. The archived full-text URL led back to the abstract. Crossref, OpenAlex, Semantic Scholar, archive and repository checks did not yield the article's patient tables. Seek pp. 161–163 to verify the treatment units, beta-interferon history, cutoff dates and any explicit reference to the pathology cohort. Human comparison of the 9/10 citation should precede any editorial action.

## Coverage and reproducibility

The [search plan](plan.txt) initially referred to two ten-person studies. Patel's eleven-person denominator was established on opening the abstract. [OpenCitations and Europe PMC](sources.json) gave 99 and 64 candidate PubMed identifiers for Saleh and Patel respectively after combining the two indexes, with 27 shared. These are candidates, including ambiguous links and a correction. Of 124 and 71 OpenCitations links, 34 and 12 lacked PubMed identifiers and were outside the identifier screen. One Saleh link supplied two identifiers. The expanded author or affiliation search returned 34 records. The [combined screen](screen.csv) contains 168 records, including 153 PubMed abstracts and 53 PMC links. Of the latter, 42 XML and ten HTML texts were available. One molecular paper returned a challenge page. Some source bytes came from earlier checks on December 14. Text flags indicate selected author names, interferon, Anderson Cancer Center or 70/72 months in paragraphs or tables. We also checked selected reference contexts. Missing names, figures, inaccessible texts and unindexed reports can obscure cohort overlap. This targeted AI search cannot establish independence or completeness. Human verification is pending.

Run `python -B check.py` for arithmetic and record counts. To compare hashes, regenerate the screen and test article passages with lxml and PyMuPDF, append the directory containing saved responses under their receipt keys. Add `--build` to rewrite the CSV. Downloaded source articles are excluded.
