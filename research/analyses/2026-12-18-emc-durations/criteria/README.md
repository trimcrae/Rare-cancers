---
id: DOC-EMC-DUR-CRITERIA-20261218
title: Eligibility, dosing and trial summaries
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test clinical claims against public evidence and identify limits on attribution to EMC.
scope: Eligibility, dosing and trial summaries. AI source checks pending human review.
audience: [external reviewers, maintainers]
---

# Eligibility, dosing and trial summaries

18 December 2026. Partial AI audit of PMID 28332083 extending registry18 review-01 through review-04. Keep the clinical distinction between selection and treatment. The review supplies no EMC outcome. Its footnote attaches to five trials. One clearly excludes EMC by name in the national fields checked, GeDDiS. Other field sets are incomplete or use broader labels. That does not estimate how common exclusion was.

## What changes

- In Table 2 the GeDDiS median PFS order switches relative to the investigative-first order in the headers, OS and disease control. Reading only that cell as standard-first reproduces the source. No label signals this switch. Abstract 10500 gives 23 weeks doxorubicin and 24 combination. The later paper also supports this direction. Neither medians nor fitted hazard ratio alone compare the primary 24-week proportions. The archive's CR28 metadata links the later paper. The reference text names the 2015 abstract. Its results are reconstructed from the OpenAlex index and checked against the later publication. The publisher abstract was inaccessible here.
- T-SAR has different randomized totals within the review. The final counts support 103. GOG-0250 switches arm order for OS in the paragraph. Reading placebo first reconciles those values but reverses the preceding PFS order. Both corrections concern other populations or pooled effects.
- The EFC10145 record links six countries. Competent authority decisions in 2008 were BE March 13, FR April 17, GB April 25, ES June 20, HU July 10 and IT July 25. All E.3 entries support both prior treatments including Spanish and Italian wording. These dates do not date the text of a particular amendment. The 14 November 2013 version 2 synopsis follows the final April 2013 cutoff. Its inclusion text differs even from its own title. No baseline split by prior ifosfamide establishes which rule applied at each site. The synopsis lists four additional countries outside these European records. ClinicalTrials.gov history requests gave a shell or access failure.
- GeDDiS UCL 09/0060 registration 11 September 2009, last edited 24 January 2022, differs from the UK EudraCT fields and final Methods on timing and prior chemotherapy. Do not infer the sequence of changes from these dates. The registry output list identifies a results paper and plain-English results, with no IPD sharing plan at registration. Day 8 omission in the Discussion precludes assuming delivery to everyone. Neither the registry PDF nor the indexed abstract links treatment dates to histology. Preserve arm assignment and some treatment, with docetaxel exposure unknown.

## Limits and replay

See coverage.csv for reopening conditions. No attempt to certify every non-EMC subgroup result. Europe PMC identifier searches and a DataCite search supplied no verified case-level dose record. Search hits were used for source location only. A 200 response can be a JavaScript prompt, especially isr and sarcappend. Use gedpdf for the ISRCTN record. The initial schedule and protocol dates remain open.

Run python check.py for ledger checks and python check.py PATH_TO_RAW for hash and source assertions. Sources include prior cached raw objects with original receipts plus new retrievals and failures. The PDF checks use pdftotext. No external adjudication.

The GeDDiS published appendix identifies the reclassified participant as GEDD199 in the pathology comparison. Only one occurrence was found in the appendix text, in that comparison. Exact label searches returned zero in Europe PMC (GEDD199 or GEDD-199) and DataCite (GEDD199). See gedcase and gedcasedata for query receipts. These indexes can miss attached files, including the known appendix, so the negative search does not establish absence of any other linked record.
