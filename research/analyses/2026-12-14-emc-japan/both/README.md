---
id: DOC-EMC-JP-SITE-CHECK
title: Which tumor was measured in the Japanese reports?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Distinguish a primary tumor measurement from treated lung metastases and identify probable duplicate reports.
scope: Targeted follow-up of 44 CiNii records and related primary publications.
audience: [external reviewers, maintainers]
---

# Which tumor was measured in the Japanese reports?

**We found tumor dimensions before and after arterial chemotherapy. They describe a heel mass.** Separate reports document lung spread, and one explicitly identifies the fusion in the surgical material. These observations cannot be combined into evidence of a measured lung response.

## A treatment change hidden in the first printed page

[Okada et al., 2002, p. 565](https://webview.isho.jp/cover/first?img=J00764.2002229543.png), initial examination in the left column and treatment course at right, gives approximately 3 × 3 × 2 cm initially and about 2.5 × 2.5 × 1.0 cm by external appearance after four courses. The authors describe slight shrinkage. The [online summary](https://doi.org/10.15106/J00764.2002229543) adds wide excision and a surgical and histologic diagnosis of extraskeletal myxoid chondrosarcoma (EMC). No molecular result or treated lung lesion is established in this material. Pages 566–568 remain unchecked.

The printed brand ブリプラチン is identified as cisplatin in a [Japanese product information citation](https://cir.nii.ac.jp/crid/1571698601161453440), [Japanese drug index article](https://cir.nii.ac.jp/crid/1523669555904875776) and [English nomenclature in a separate study](https://pubmed.ncbi.nlm.nih.gov/1804388/). Only the drug name is taken from these other sources. The route in the case was intra-arterial. Do not infer cumulative exposure or a systemic treatment effect.

Using the printed numbers, the longest dimension decreased by **16.7%**, while the product of all three dimensions decreased by **65.3%**. This product would track volume only with additional shape and measurement assumptions. It is neither a directly measured volume nor a formal response category. The figures are approximate, and the accessible report does not establish comparable image planes or precise examination dates. Do not transfer these measurements or even the drug identity to another case on the basis of a shared diagnosis. A [1999 foot report](https://cir.nii.ac.jp/crid/1573387449174232320) has a similar title but different authors.

[Honda et al., separate local treatment timeline](honda.md) describes another arterial platinum regimen combined with radiation for a pelvic primary. This report provides a particularly useful check of the difference between time from starting treatment and time in complete response.

## Three ways lung spread was documented

* **Disease before surgery.** [Kawashima et al., 2010, pp. 342–345](https://www.jstage.jst.go.jp/article/jjscc/49/5/49_5_342/_pdf) describe a thigh mass noticed roughly ten years before presentation. Multiple lung metastases were detected before referral. The ten years refer to the history of the thigh mass. The [indexed summary](https://cir.nii.ac.jp/crid/1390001204697154944) omits the pulmonary course. The clinical history continues from bottom right p. 342 to upper left p. 343. Skin involvement was present, the primary was resected for quality of life, and the authors report skull metastasis on postoperative CT, radiation and transfer for palliation. The surgical material established cellular variant EMC with TAF15–NR4A3 (section VI, p. 344 and Photo 4). Neither molecular analysis of lung lesions nor a lung radiation response was documented. The institution and broad dates permit overlap with [Minami's 35 surgical cases](https://pubmed.ncbi.nlm.nih.gov/32014950/). A [different mixed study](https://pubmed.ncbi.nlm.nih.gov/41006009/) explicitly excluded EMC. Another [TAF15–NR4A3 report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13136674/) describes three years without recurrence or metastasis. These cases cannot quantify risk from the fusion.
* **Disease after surgery.** The [Yasuda 2005 overview](https://doi.org/10.15106/J00764.2006040974) describes initially negative chest radiography and CT, a left lung metastasis four months after surgery, repeat operations for lung and nodal disease, and death from respiratory failure with multiple lung metastases three years and one month after the first operation. The nominal interval after first lung detection is **33 months** (37 minus 4), including intervening treatment. The [printed p. 1569](https://webview.isho.jp/cover/first?img=J00764.2006040974.png) credits the 30th bone and soft tissue tumor meeting. A [1997 title](https://cir.nii.ac.jp/crid/1572261550173561856) matches the Japanese title and has overlapping authors. Treat as probable overlap.
* **Follow-up after chemotherapy.** The [Kamei abstract](https://doi.org/10.11360/jcsoa.25.147) reports chemotherapy for pulmonary metastasis in case 1 following local surgery and radiation. The ten-year statement gives no date of chemotherapy or direct drug response. Case 2 had no reported metastasis at six months. A [second 2013 record](https://doi.org/10.11359/chubu.2013.1165) has the same first author, the same Japanese title after removing whitespace, and all six authors among the eight on the first paper. Both mention chemotherapy and wide excision in indexed terms. Both PDF routes returned subscription sign-in pages. Keep overlap provisional. Do not count four independent cases.

## Coverage and remaining uncertainty

[Records](records.csv) list the 33 identifiers present in both the English search and the four Japanese searches combined, plus all 11 additional DOI-bearing Japanese records. We reused the [earlier CiNii queries](../../2026-12-14-emc-mie/variants/README.md) and inspected all 44 titles and available descriptions. A row marked pending or with an unknown course has not been ruled out by primary review. Clinical cases previously checked are identified in the ledger. These are records, including nonclinical items and probable duplicates.

Additional leads preserve distinct endpoints. A [1997 combined treatment title](https://cir.nii.ac.jp/crid/1570291224724701568) reports activity with radiation, arterial therapy and hyperthermia but does not establish the treated site. A [skeletal series](https://pubmed.ncbi.nlm.nih.gov/17437101/) describes bone metastases after pulmonary metastases twice and before them once. Do not merge it with an [earlier abstract](https://cir.nii.ac.jp/crid/1570572699395025280) on bone metastases. A [separate thigh case](https://pmc.ncbi.nlm.nih.gov/articles/PMC3362353/) reported no recurrence or metastasis over 55 months. The report of a [primary pulmonary sarcoma with EWSR1–CREB1](https://pubmed.ncbi.nlm.nih.gov/23252871/) concerns a different diagnosis.

[Receipts](sources.json) include publisher routes, search results, metadata, unavailable routes and selected alternative sources. Run `python check.py` for offline arithmetic or `python check.py --fetch` with Pillow and PyMuPDF for selected original source checks. Local cache directories can be passed instead for exact provenance checks including the prior search files. Some search requests timed out or were rate-limited. The Japanese sources and image labels require independent human review. These are targeted AI checks. Reopen first on a full Kamei report identifying treatment dates, lung assessments and concurrent interventions. Keep the heel and pelvic examples separate from the evidence for metastatic disease.
