---
id: DOC-EMC-REGISTRY-ERIBULIN-20261217
title: What can the single eribulin observation tell us?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile two Japanese surveillance reports including the rare subtype attachment, treatment counts and adverse reactions.
scope: Partial audits. Population-wide discrepancies cannot be assigned to the patient with EMC.
audience: [external reviewers, maintainers]
---

# What can the single eribulin observation tell us?

The [2019 interim report](https://pmc.ncbi.nlm.nih.gov/articles/PMC6886464/) and [2022 follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092704/) cover the same [registered surveillance study](https://clinicaltrials.gov/study/NCT03058406). Preserve both versions. The shared identifiers, enrollment and outcomes support linkage. They do not prove patient identity across versions. The [earlier extraction](../../2026-12-13-emc-validation/eribulin/README.md) and the new checks agree on the EMC outcome.

**Best response was stable disease.** In [Additional file 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9092704.1/12885_2022_9527_MOESM1_ESM.docx) the ninth row contains one patient in both stability columns. The 8.0 months measure time to treatment failure. Treatment can end for many reasons. No site-specific measurement, reason for stopping, pretreatment growth rate or eight-month progression-free interval can be assigned.

[Check table](checks.csv) · [Coverage](coverage.csv) · [Source links and hashes](sources.json)

**The new comparison is between two different totals in the final publication.** Among 100 response assessments outside liposarcoma and leiomyosarcoma, 65 appear in the six large histology rows in Table 4. The supplement accounts for the remaining 35, category by category. For the time endpoint, Table 3 lists 110 people outside those two diagnoses. The same six large histologies account for 69, leaving 41. The 28 supplement rows account for 40. A missing assessment or unclassified diagnosis could explain the gap. There is no basis to assign the residual to EMC. An independent check of the publication and authors' definition of which subtypes entered the attachment is needed.

**Other findings in the mixed study.** The interim Results call 104 people 60.8% without giving the 171 denominator that would require. A different subset remains possible. The final age-group test of severe reactions works as an overall test. The oldest group's printed starting-dose percentage does not follow usual rounding for up to 26 people. A second AI reading checked both. No dosing or treatment recommendation follows.

Run `python -B check.py` or add the folder of original receipts for XML, PDF, registration and Word-table verification. Complete the remaining baseline, safety, discussion and references and inspect the forward passages. Keep these two records partial until then.
