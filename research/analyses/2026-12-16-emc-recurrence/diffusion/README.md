---
id: DOC-EMC-RECURRENCE-DIFFUSION-20261216
title: Which postoperative MRI findings can be called recurrences?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Identify the units and endpoints used for diffusion imaging after sarcoma surgery and test their subsequent use.
scope: Four explicitly labeled EMC patients in Zampa et al., the mixed diagnostic results and selected claims in citing papers.
audience: [maintainers, external reviewers]
---

# Which postoperative MRI findings can be called recurrences?

**Two of four patients with extraskeletal myxoid chondrosarcoma (EMC) had tumor confirmed after surgery. We cannot tell whether that tumor had returned or had remained after surgery.** The distinction matters because the study combined scheduled follow-up with examinations after an unplanned operation or a positive margin. Calling two of four a recurrence rate would be misleading.

An important error arose in a later review. The original study divided 37 confirmed tumor nodules by **size**. The review lists 16 malignant and 21 benign tumors, exactly the numbers in the size comparison. Both groups were confirmed sarcoma. The numerical match does not show how the error arose.

## What the original study establishes

[Zampa et al., 2023](https://doi.org/10.1007/s11547-023-01613-w), rank 3, retrospectively assessed 64 consecutive patients between June 2016 and January 2022. The authors list Pisa, Italy, affiliations. The recruitment site is less explicit. Fifty-two patients had scheduled follow-up and twelve had scans after unplanned excision or positive margins (page 468). Suspected tumor was checked by pathology after excision. Those with negative scans had MRI every three months for at least a year (pages 468–469). That follow-up cannot exclude all late recurrences.

- Tables 2 and 3, page 470, give four primary EMC patients, two at the thigh and one each at the knee and foot. Two patients at the thigh had confirmed postoperative tumor. A pelvic extraskeletal chondrosarcoma is listed separately in both tables. No molecular results, individual diagnostic scores, symptoms, surgical indications, time to detection or subgroup survival establish a more precise EMC result. The paper's figures do not identify these individuals. No patient linkage to other imaging studies is established.
- Nine patients with solitary tumors came from the group scanned after unplanned surgery or positive margins. Twenty people had 28 recurrent nodules. With no cross-tabulation, either, both or neither of the two EMC patients could fall in the latter group. Even the 18.5-month mean interval reported after excluding unplanned surgery cannot be assigned to EMC.
- Table 2's 17 patient counts sum to 63 against 64. Table 3 accounts for 29 and includes one forearm rhabdomyosarcoma without a matching Table 2 row. Both tables already list a separate pleomorphic rhabdomyosarcoma in the thigh. The forearm row is a possible lead, not sufficient to fill in the missing primary case.
- Thirty suspected positive patients had 38 nodules. One positive scan had negative pathology. The abstract, main results and Table 3 support **37 confirmed nodules in 29 patients**. The later visibility paragraph on page 471 retains 30 patients for the confirmed group. The 37 nodules include 16 measuring at most 1 cm and 21 above 1 cm (page 470).

## Checking diagnostic performance

The reference standard, degree of certainty and test being scored differ. Diffusion-weighted imaging (DWI) is a type of MRI. The apparent diffusion coefficient (ADC) is a number calculated from diffusion images. The visual DWI test alone counted any bright nodule. A separate reading added DWI to conventional images to judge visibility and confidence. Contrast imaging was selective. The numerical ADC cutoff came from this same study's confirmed lesions.

| Reading | True positive | False positive | True negative | False negative | Accuracy |
|---|---:|---:|---:|---:|---:|
| MRI, reconstructed per person | 29 | 1 | 34 | 0 | 63/64 = 98.4% |
| DWI alone, published cells | 38 | 7 | 28 | 0 | 66/73 = 90.4% |
| ADC alone, published cells | 21 | 7 | 28 | 17 | 49/73 = 67.1% |

The MRI figure of 98.6% on page 472 is possible with one error in 72 or 73 observations. For example, 37 confirmed nodules plus 35 people without proven tumor would make 72, mixing units. No such rule is documented. The other reported MRI percentages fit a person-level reconstruction. Both standalone calculations agree arithmetically with their printed cells but each requires **38 diseased observations** where 37 nodules were confirmed. The original false positive cannot supply an additional proven tumor. Retain the unresolved unit rather than revising the measured counts. No basis for EMC-specific sensitivity or specificity follows.

The reported Cohen agreement coefficient of 0.944 for binary MRI diagnosis is impossible after rounding for any complete 64-examination two-reader table. For example, a different analysis with 72 observations, 38 positives per reader and two disagreements can give that value. This example is mathematical only. Missing readings, weighting by lesion or another analysis set require the original pairing data.

**A result that holds up.** Pages 469–471 give counts of low, medium and high reader confidence. Enumerating all 315 possible paired three-level tables, the two-sided signed-rank normal approximation gives P below 0.001 in every case for conventional imaging with versus without DWI. For nodule visibility, four of 210 possible paired tables give the reported 0.069 after rounding. We used average ranks for ties, omitted zero differences and applied no continuity correction. These checks do not recover actual pairings, address clustering of lesions within people or establish improved outcomes. Results for selectively performed contrast imaging remain incompletely testable.

## What later readers were told

[Rehman et al., 2026](https://doi.org/10.1007/s00256-026-05223-1), reference 37, issue pages 2429 and 2440, Tables 1 and 3, includes the Zampa series in a benign versus malignant comparison. Alongside the incorrect 16 and 21 split, Table 3 gives 100% sensitivity and 80% specificity. These correspond to the visual postoperative DWI test. Even a hypothetical simple specificity among 21 benign tumors cannot round to 80% with integer counts. **Move the finding to postoperative detection and preserve the supported reader-confidence statement in the discussion.** The paper dates the same study to both 2022 and 2023. The original appeared in March 2023.

A second comparison in that review tests whether the problem is confined to one row. The 45-person Hong 2019 series in Tables 1 and 3 concerns tumor margin infiltration among patients with sarcoma. [Hong's original abstract](https://pubmed.ncbi.nlm.nih.gov/30413958/) identifies 33 with infiltration. The table combines sensitivities for conventional MRI (100% and 97%) with specificities for MRI plus DWI (67% and 42%). The paired sensitivities for the latter were both 94%. Reference 35 in Table 1 identifies the correct source. Table 3 instead cites reference 44, a [30-person spectroscopy report](https://pubmed.ncbi.nlm.nih.gov/21376496/). The 45-case abstract resolves the comparison. We lacked the full patient table and do not assign any EMC patients to that study.

Thus at least two of the twelve entries for Aim 2A require a different diagnostic question. The review's abstract gives a 63–94% specificity range compared with 73–92% in Results. With mixed tests and readers, do not replace it with a new range calculated from the table. Conversely [Wang et al.](https://doi.org/10.7150/jca.62131), the source of the review's pooled sensitivity and specificity of 0.80 and 0.63, searched through September 2020. That analysis predates Zampa. These observations do not demonstrate that a pooled estimate changed.

## Coverage, reproducibility and next step

The [citation ledger](citations.csv) tracks ten publications indexed as citing Zampa by OpenAlex, including eight from Europe PMC. Eight citing passages were accessible. The remaining two were unverified. A further [Russian-language review](https://journals.tnmu.uz/index.php/gtfj/article/download/7096/7332) citing Rehman through reference 15 gives conventional MRI ranges from Aim 1, with no identified repetition of the disputed DWI split. A guideline's qualified statement about reader confidence also survives. Similar citations do not establish independent evidence for EMC.

Both main papers have matching publisher and PMC PDF hashes within each pair. No supplement appeared in either versioned PMC listing. PubMed related notices, title searches and Crossref update queries yielded no relevant public correction on 16 December 2026. The second Rehman title hit was part 2. These routes cannot establish absence of all corrections. Challenges, timeouts and inaccessible texts remain in the [receipts](sources.json). The Hong PDF route returned HTML and the radiology site and PMC routes for another citation provided no usable paper.

Read the [initial question](plan.txt) and [test ledger](checks.csv). Run `python -B check.py` for the numerical checks or supply a directory holding the receipt-keyed archives to check SHA-256, XML, PDF text via pdftotext, references and selected claims. A successful HTTP status alone does not verify a paper. This is AI work. Independent human reviewers should transcribe both tables, verify paragraph and reader definitions and seek any modality-specific case mapping. Reopen the recurrence split with case-level data or a public correction. Keep these findings in the broader review. A stand-alone clinical study or change to surveillance practice is unsupported.
