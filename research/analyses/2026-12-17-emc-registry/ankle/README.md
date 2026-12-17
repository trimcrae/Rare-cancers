---
id: DOC-EMC-REGISTRY-ANKLE-20261217
title: Can lung nodules grow while a person feels well?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test the clinical course, diagnostic claims and treatment comparisons in a report of ankle EMC.
scope: Full AI coverage of one case report with a clinical review. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# Can lung nodules grow while a person feels well?

Yes. The important distinction in [Bonilla et al., pp. 84–85, §3.4](https://zenodo.org/records/17205217/files/GSCARR-2025-0194.pdf#page=5) is between **few symptoms, slow growth on scans and stability during treatment**. The paper says many patients can have long-term stable disease even without systemic treatment. The passage cites reference 19.

- [Reference 19, case presentation, Figures 1–4 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/) describes extensive lung disease with few symptoms. After three drug trials the patient started pazopanib and also received pelvic and groin radiation. The authors describe four years of overall stability while continuing pazopanib.
- The nearby [reference 18, §§2.1–2.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7492874/) does include patients receiving no systemic treatment. Cases 1 and 2 had slow growth of lung nodules despite no pulmonary symptoms at 50 and 70 months. Case 3 had breathlessness with activity by ten years. [That paper’s reference 9, Figures 3–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6065618/) shows new and growing nodules while the patient remained free of symptoms.
- A less literal reading of stability as remaining clinically well is plausible. [Bonilla reference 8, §4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) allows possible stability for months or years. [Reference 9, treatment results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) describes drug breaks averaging 22.8 months. These observations leave the frequency of untreated stability on scans unknown.

**Suggested wording for review** — Some people with lung metastases can feel well for years even while lung nodules grow slowly. These reports do not establish how often scans remain stable without treatment. Slow growth alone need not meet formal progression criteria. No choice between treatment and observation follows from these examples.

The [ankle case itself, pp. 80–82 and 84](https://gsconlinepress.com/journals/gscarr/sites/default/files/GSCARR-2025-0194.pdf#page=3) had excision and radiation at the primary site. Three lung nodules appeared 19 months after surgery. All three were removed and chemotherapy was declined. No serial lung measurements allow a growth rate. The 26 and 29 months reported after lung surgery could be successive assessments. Retain the [five earlier comparisons, operative-29 through operative-33](../../2026-12-17-emc-completion/operative/checks.csv), including the lack of a matching resectable-lung comparison in [reference 17, Tables 1–3 and Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/). No benefit or harm from chemotherapy can be inferred from that survival comparison.

## A diagnostic exception that could matter

Page 83 §3.3 describes negative cytokeratin and epithelial membrane antigen (EMA) staining. Table 1 on p. 84 lists negative cytokeratin. The authors also caution that staining alone cannot diagnose EMC. Read as a typical profile, the description is plausible. **Using it as a rule to exclude EMC would miss documented exceptions.**

[Sugino et al., abstract, Methods and results](https://pubmed.ncbi.nlm.nih.gov/36754860/) report four deliberately selected fibrotic EMCs with both keratin AE1/AE3 and EMA staining. Two stained diffusely for keratin and two focally. Three had EWSR1 and one TAF15 fused with NR4A3. Two were initially thought to be myoepithelial tumors. [Flucke et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) found no pan-keratin staining in five cellular EMCs but EMA staining in two. Keep the ankle patient's reported negative stains and allow exceptions in the general summary. These selected cases cannot estimate prevalence.

Two other distinctions follow from [Oliveira et al., Tables 3–4 and Results, pp. 903–905](https://www.nature.com/articles/3880161.pdf#page=4).

- Thirteen of 18 tested tumors stained for synaptophysin. Six were focal. At most seven of 18 (38.9%) could therefore have been diffuse in this series. The table does not certify diffuse staining in those seven. This tests Bonilla’s generalization using the same counts reviewed in eleven-25.
- Ki-67 measured overall at a threshold of 10% and in a hot spot at 25% gave different univariate overall survival results (P = 0.563 and P < 0.0001, respectively). The thresholds describe different measurements. Bonilla's Table 2 ranges do not define a validated risk score. The patient's 30% exceeds 20% but equals 30%, and 6.5 cm exceeds 5 cm but falls below 7 cm. The report does not specify the field-selection method for Ki-67. Figure 1A–C shows routine tissue sections only. Also retain the author-reported fusion while recognizing that the two split-signal percentages alone cannot establish the exact pairing.

## Coverage and verification

[Plan](plan.txt) · [44 additional checks](checks.csv) · [Coverage](coverage.csv) · [All 24 references](references.csv) · [Alternative sources](alternatives.csv) · [Public retrieval records](sources.json)

The journal and archived files are byte-identical. The nine pages contain one three-panel figure and two tables. Page 86 places the data in the paper. No supplement is named, embedded or evident in the accessible records. The journal landing page and archive API could not be fully checked. References 7 and 16 resolve to the same work. The 23 distinct works agree exactly with the outgoing links in [OpenAlex](https://openalex.org/W4412102348), despite zero references deposited in Crossref. No citing result surfaced in the checked OpenAlex, Semantic Scholar or OpenCitations routes and no Crossref update was found. Index coverage can be incomplete.

Run `python -B check.py` here to replay arithmetic and file checks. With PyMuPDF and the receipt files, run `python -B check.py /path/to/ankle/raw` to verify hashes, reference identity, passages and table counts. Compare rendered symbols with the PDF text layer, which encodes some plus and minus signs as digits. Counts describe checks, never independent errors.

Some cited papers were available only as abstracts. Retrieve [reference 15](https://pubmed.ncbi.nlm.nih.gov/9781944/) in full to assess the PET-CT attribution. Its abstract describes a pathology comparison and the publisher route was unavailable. For independent human review, verify the treatment timeline and scan wording in references 18 and 19 (ankle-01) and whether Table 1 could exclude the four molecularly characterized tumors in Sugino (ankle-06). Reopen any affected finding if fuller case data, a different intended source, a supplement or a correction appears.
