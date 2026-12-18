---
id: DOC-EMC-FOLLOWUP-REGISTRY-20261218
title: Which trial participants can be identified as having EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Verify the connection between trial populations, treatment exposure and disease-specific results.
scope: Two registry comparisons and one meeting catalogue reconciliation. AI review only.
audience: [external reviewers, maintainers]
---

# Which trial participants can be identified as having EMC?

**Romidepsin.** [Eligibility](https://clinicaltrials.gov/study/NCT00112463) allows EMC. Neither [the results](https://clinicaltrials.gov/study/NCT00112463?tab=results) nor the [WHO entry](https://trialsearch.who.int/Trial2.aspx?TrialID=NCT00112463) identifies a treated patient with EMC. The posted populations differ for stated reasons.

| Population | Count | Interpretation |
|---|---:|---|
| Started in the registry | 40 | Includes two never treated |
| Treated | 38 | Toxicity, progression and survival denominator |
| Evaluable for response | 35 | Three fewer than treated. Individual linkage unavailable |
| Responded | 2 | 5.71% among evaluable participants across sarcoma types |

The 13 with grade 3 or higher toxicity and the 13 with serious adverse events may overlap. Counts alone cannot establish identical membership. The protocol window for each survival measure provides no evidence that the longest possible follow-up was observed. Preserve the earlier eligibility caveat. Reopen if histology-specific treatment or results emerge.

**Spartalizumab.** The [dose escalation paper, Figure 2B](https://pmc.ncbi.nlm.nih.gov/articles/PMC7073791/#F2) labels one EMC at 5 mg/kg every four weeks. Read stable disease as the best recorded response and progression as the later status. The [registry](https://clinicaltrials.gov/study/NCT02404441?tab=results) includes 319 across phases. Ten received this dose in escalation. No objective responses occurred in this group. Disease control was 20% by RECIST and 30% by immune criteria. Neither group estimate tells us the individual immune assessment. No survival, organ-specific activity or adverse event can be assigned to the illustrated person. See the [protocol](https://cdn.clinicaltrials.gov/large-docs/41/NCT02404441/Prot_000.pdf) and [analysis plan](https://cdn.clinicaltrials.gov/large-docs/41/NCT02404441/SAP_001.pdf). Other arms and analysis details remain open.

**Surgery.** The [catalogue record](https://openalex.org/W7241408515) resolves to [AVESİS](https://avesis.akdeniz.edu.tr/publication/details/987410e3-52b6-4d6c-88a9-dc90764eb777/oai). Its citation_link and DC.identifier name the [meeting DOI](https://doi.org/10.1302/1358-992X.2020.11.005). The proceedings and catalogue differ in date and pages. Preserve both descriptions. Only one supplies independent outcome text. Retain the [journal article](https://pubmed.ncbi.nlm.nih.gov/36326382/) separately but assume possible overlap when summarizing patients. See the [original comparisons](../../2026-12-18-emc-focus/surgery/checks.csv). Figure 1 remains outstanding.

The [source list](sources.json) includes negative lookups and reused receipts. Run the [checks](check.py) with a local source directory to test the flow, all romidepsin safety terms, escalation results and catalogue link. [Coverage](coverage.csv) records the remaining gaps.
