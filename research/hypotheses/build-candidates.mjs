#!/usr/bin/env node
// Build research/hypotheses/candidates.json: a broad, scored drug-repurposing
// landscape for EMC. Candidates and their evidence are defined here with explicit
// sub-scores; the composite priority score and ranking are computed. Reproducible
// and self-contained (citation metadata hardcoded from verified records).
// Run: node research/hypotheses/build-candidates.mjs

import { writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const pmc = (id) => `https://www.ncbi.nlm.nih.gov/pmc/articles/${id}/`;
const CITES = {
  remiszewski2025: { short: "Remiszewski 2025 (review)", title: "From pathogenesis to the patient's bedside: a comprehensive review of extraskeletal myxoid chondrosarcoma", authors: "Remiszewski P, et al.", journal: "J Cancer Res Clin Oncol", year: 2025, pmcid: "PMC12504171", doi: "10.1007/s00432-025-06316-5", url: pmc("PMC12504171"), verified: true },
  zaltoprofen2023: { short: "Higuchi 2023 (zaltoprofen)", title: "A nonsteroidal anti-inflammatory drug, zaltoprofen, inhibits the growth of extraskeletal chondrosarcoma cells by inducing PPARγ, p21, p27, and p53", authors: "Higuchi T, et al.", journal: "Cell Cycle", year: 2023, pmid: "36636023", doi: "10.1080/15384101.2023.2166195", url: "https://doi.org/10.1080/15384101.2023.2166195", verified: true },
  emcCellLine2025: { short: "Iwata 2025 (NCC-EMC1-C1)", title: "Establishment and characterization of NCC-EMC1-C1: a novel patient-derived cell line of extraskeletal myxoid chondrosarcoma", authors: "Iwata S, et al.", journal: "Human Cell", year: 2025, pmid: "40580361", doi: "10.1007/s13577-025-01250-7", url: "https://doi.org/10.1007/s13577-025-01250-7", verified: true },
  kitMutation2018: { short: "Urbini 2018 (KIT)", title: "Identification of an Actionable Mutation of KIT in a Case of Extraskeletal Myxoid Chondrosarcoma", authors: "Urbini M, et al.", journal: "Int J Mol Sci", year: 2018, pmcid: "PMC6073125", doi: "10.3390/ijms19071855", url: pmc("PMC6073125"), verified: true },
  emcNGS2017: { short: "Davis 2017 (NGS)", title: "Next generation sequencing of extraskeletal myxoid chondrosarcoma", authors: "Davis EJ, et al.", journal: "Oncotarget", year: 2017, pmcid: "PMC5400622", doi: "10.18632/oncotarget.15568", url: pmc("PMC5400622"), verified: true },
  nor1Pga2_2005: { short: "Kagaya 2005 (PGA2/NOR1)", title: "Prostaglandin A2 acts as a transactivator for NOR1 (NR4A3) within the nuclear receptor superfamily", authors: "Kagaya S, et al.", journal: "Biol Pharm Bull", year: 2005, pmid: "16141523", doi: "10.1248/bpb.28.1603", url: "https://doi.org/10.1248/bpb.28.1603", verified: true },
  nr4aReview2019: { short: "Herring 2019 (NR4A review)", title: "Function of Nr4a Orphan Nuclear Receptors in Proliferation, Apoptosis and Fuel Utilization Across Tissues", authors: "Herring JA, et al.", journal: "Cells", year: 2019, pmcid: "PMC6912296", doi: "10.3390/cells8111373", url: pmc("PMC6912296"), verified: true },
  warmke2023: { short: "Huang SC 2023 (TAF15::NR4A3)", title: "Extraskeletal Myxoid Chondrosarcomas: The Uncommon Clinicopathologic Manifestations and Significance of TAF15::NR4A3 Fusion", authors: "Huang SC, et al.", journal: "Mod Pathol", year: 2023, pmid: "36948401", doi: "10.1016/j.modpat.2023.100161", url: "https://doi.org/10.1016/j.modpat.2023.100161", verified: true },
  emcModels2023: { short: "Bangerter 2023 (USZ-EMC models)", title: "Establishment, characterization and functional testing of two novel ex vivo extraskeletal myxoid chondrosarcoma (EMC) cell models", authors: "Bangerter JL, et al.", journal: "Human Cell", year: 2023, pmcid: "PMC9813045", doi: "10.1007/s13577-022-00818-x", url: pmc("PMC9813045"), verified: true },
  giner2023ihc: { short: "Giner 2023 (p53/Ki-67/CDK4)", title: "Extraskeletal myxoid chondrosarcoma: p53 and Ki-67 offer prognostic value for clinical outcome - an immunohistochemical and molecular analysis of 31 cases", authors: "Giner F, et al.", journal: "Virchows Arch", year: 2023, pmid: "36376703", doi: "10.1007/s00428-022-03453-x", url: "https://doi.org/10.1007/s00428-022-03453-x", verified: true },
  imatinibCase2021: { short: "Jennings 2021 (imatinib case)", title: "Sustained response to imatinib in patient with extraskeletal myxoid chondrosarcoma and novel KIT mutation", authors: "Jennings B, et al.", journal: "BMJ Case Rep", year: 2021, pmcid: "PMC8395296", doi: "10.1136/bcr-2021-242039", url: pmc("PMC8395296"), verified: true },
  sorafenibSTS2009: { short: "Maki 2009 (sorafenib STS)", title: "Phase II study of sorafenib in patients with metastatic or recurrent sarcomas.", authors: "Maki RG, et al.", journal: "J Clin Oncol", year: 2009, pmcid: "PMC2716936", doi: "10.1200/JCO.2008.20.4495", url: pmc("PMC2716936"), verified: true },
  cabozantinibSTS2022: { short: "O'Sullivan Coyne 2022 (cabozantinib STS)", title: "Clinical Activity of Single-Agent Cabozantinib (XL184), a Multi-receptor Tyrosine Kinase Inhibitor, in Patients with Refractory Soft-Tissue Sarcomas", authors: "O'Sullivan Coyne G, et al.", journal: "Clin Cancer Res", year: 2022, pmcid: "PMC8776602", doi: "10.1158/1078-0432.ccr-21-2480", url: pmc("PMC8776602"), verified: true },
  transcriptionMech2016: { short: "Kim 2016 (TFG-NR4A3 transcription)", title: "The TFG-TEC oncoprotein induces transcriptional activation of the human β-enolase gene via chromatin modification of the promoter region", authors: "Kim AY, et al.", journal: "Mol Carcinog", year: 2016, pmid: "26310886", doi: "10.1002/mc.22384", url: "https://doi.org/10.1002/mc.22384", verified: true },
  lnpImmuno2023: { short: "Exp Mol Med 2023 (LNP immunogenicity)", title: "Immunogenicity of lipid nanoparticles and its impact on the efficacy of mRNA vaccines and therapeutics", authors: "(review, Exp Mol Med)", journal: "Exp Mol Med", year: 2023, pmcid: "PMC10618257", doi: "10.1038/s12276-023-01086-x", url: "https://doi.org/10.1038/s12276-023-01086-x", verified: true, nonEmcContext: true },
  keynote942: { short: "Weber 2024 (KEYNOTE-942)", title: "Individualised neoantigen therapy mRNA-4157 (V940) plus pembrolizumab versus pembrolizumab monotherapy in resected melanoma (KEYNOTE-942): a randomised, phase 2b study", authors: "Weber JS, et al.", journal: "Lancet", year: 2024, pmid: "38246194", doi: "10.1016/S0140-6736(23)02268-7", url: "https://doi.org/10.1016/S0140-6736(23)02268-7", verified: true, nonEmcContext: true },
};

// sub-scores: each 0-3 (see scoring rubric). composite = sum (max 18).
const CANDIDATES = [
  { id: "imatinib-kit-subset", drug: "Imatinib (and other KIT inhibitors)", drugClass: "KIT/ABL tyrosine kinase inhibitor", regulatoryStatus: "FDA/EMA-approved (CML, GIST, DFSP)", notTriedInEmc: false, subsetRestricted: true, registryEligible: "T3 — eligible for emergingTreatments pending clinician review",
    enumeratedAgents: ["dasatinib", "nilotinib", "ponatinib", "masitinib", "midostaurin", "quizartinib", "ripretinib"],
    enumerationProvenance: "Systematic DGIdb enumeration (target-drug-matrix.json) lists these approved KIT inhibitors as alternatives for the KIT-mutant subset; choice should match the specific KIT mutation's drug sensitivity, not just KIT positivity.",
    mechanism: "Inhibits KIT receptor tyrosine kinase signalling; exon-11 KIT mutations are the most imatinib-sensitive class in GIST.",
    emcVulnerability: { claim: "A somatic, imatinib-sensitive-class KIT exon-11 mutation occurs in a minority of EMC, and CD117/KIT is expressed in roughly half of cases.", sourceId: "kitMutation2018" },
    supportingEvidence: [
      { claim: "An EMC patient with a KIT exon-11 mutation (c.1669T>G) and pulmonary metastases achieved stable disease on imatinib for 3 years.", context: "EMC (clinical, n=1)", sourceId: "imatinibCase2021" },
      { claim: "Somatic heterozygous KIT exon-11 in-frame deletion (D579del) with high KIT mRNA and receptor phosphorylation in 1/20 EMC; exon-11 mutations are the most imatinib-sensitive in GIST.", context: "EMC", sourceId: "kitMutation2018" },
      { claim: "CD117(KIT) immunopositivity in 52.6% and a KIT p.E554K mutation in 2/48 EMC.", context: "EMC", sourceId: "warmke2023" } ],
    rationale: "For the molecularly-selected minority with an actionable KIT exon-11 mutation, imatinib is a shelf-ready, biomarker-driven option — and a KIT-mutant EMC patient has already achieved 3-year disease stabilization on it, making this the most clinically-supported lead. Applies only to the KIT-mutant subset, not EMC generally.",
    evidenceTier: "T3-emc-clinical-evidence", speculationLevel: "low",
    keyRisks: "Single case; only ~5% carry an actionable KIT mutation; CD117 expression alone does not prove KIT dependence; requires NGS selection.",
    openQuestions: ["What is the response rate to imatinib across KIT-mutant EMC beyond single cases?"],
    scores: { emcEvidence: 3, mechanisticFit: 2, availability: 3, safety: 3, biomarker: 3, novelty: 1 } },

  { id: "zaltoprofen-pparg", drug: "Zaltoprofen (PPARγ-inducing NSAID)", drugClass: "NSAID / PPARγ inducer", regulatoryStatus: "Approved NSAID (Japan)", notTriedInEmc: true,
    mechanism: "Induces PPARγ (via Krox20, C/EBPβ/α), upregulating p21/p27/p53 and driving cell-cycle arrest and apoptosis.",
    emcVulnerability: { claim: "PPARγ is an antitumour target in chondrosarcoma; inducing it arrests EMC cell growth.", sourceId: "zaltoprofen2023" },
    supportingEvidence: [
      { claim: "Zaltoprofen induced PPARγ and inhibited proliferation of EMC cells in vitro AND inhibited tumour growth (with apoptosis) in a mouse EMC model, while being well tolerated.", context: "EMC (in vitro + in vivo)", sourceId: "zaltoprofen2023" } ],
    rationale: "An approved, low-toxicity NSAID with direct in vivo anti-EMC activity through a defined mechanism — one of the strongest repurposing leads in EMC.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "moderate",
    keyRisks: "Preclinical only; PPARγ induction by an NSAID may not translate to clinical efficacy; NSAID class GI/renal/CV effects with chronic use.",
    openQuestions: ["Does zaltoprofen (or direct PPARγ agonists) show activity in EMC patients or PDX models?"],
    scores: { emcEvidence: 2, mechanisticFit: 2, availability: 3, safety: 3, biomarker: 1, novelty: 3 } },

  { id: "vegfr-tki-extension", drug: "Regorafenib, cabozantinib, lenvatinib, nintedanib, sorafenib, axitinib, vandetanib, tivozanib, fruquintinib (approved multi-target VEGFR-TKIs)", drugClass: "anti-angiogenic multikinase (VEGFR) TKI", regulatoryStatus: "FDA/EMA-approved (other indications)", notTriedInEmc: false,
    enumeratedAgents: ["nintedanib", "sorafenib", "axitinib", "vandetanib", "tivozanib", "fruquintinib", "regorafenib", "cabozantinib", "ponatinib"],
    enumerationProvenance: "Systematic DGIdb target->drug enumeration (research/hypotheses/target-drug-matrix.json): each carries an 'inhibitor' interaction against EMC's VEGFR/PDGFR/KIT/RET targets in the original screen. Target overlap does not establish whether a patient with EMC has received a drug. Triaged OUT of this cluster: erlotinib & romiplostim (no inhibitor edge - indirect/regulatory) and rabeprazole (a PPI - biologically implausible DGIdb artifact).",
    mechanism: "VEGFR2-centred multikinase inhibition suppressing tumour angiogenesis.",
    emcVulnerability: { claim: "Anti-angiogenic TKIs are EMC's most consistently active systemic class, and EMC expresses VEGFR/PDGFR-family kinases.", sourceId: "remiszewski2025" },
    supportingEvidence: [
      { claim: "Pazopanib ORR 18%, median PFS 19 months (phase 2); sunitinib ~60% partial responses.", context: "EMC", sourceId: "remiszewski2025" },
      { claim: "Transcriptome profiling of metastatic EMC measured expression of sunitinib-target kinases KDR/VEGFR2, PDGFRA/B, KIT, RET, FLT1/4.", context: "EMC", sourceId: "emcNGS2017" },
      { claim: "Cabozantinib had six confirmed partial responses across 54 evaluable sarcoma patients. Table 1 lists three people with EMC enrolled and Results identifies one confirmed partial response in EMC. The assessment denominator for EMC is unclear.", context: "EMC within a mixed prospective trial", sourceId: "cabozantinibSTS2022" },
      { claim: "Appendix Table A3 lists one person with EMC and stable disease on sorafenib among patients without progression at six months or beyond. This selected subset cannot supply an EMC response rate.", context: "EMC within a mixed prospective trial", sourceId: "sorafenibSTS2009" } ],
    rationale: "Several drugs in this class affect targets implicated in EMC. Cabozantinib and sorafenib have published EMC observations. Those observations do not establish benefit or justify extending a claim to the other agents. Evaluate each candidate separately.",
    correctionNote: "2026-12-13. Corrected the group-wide claim of no prior EMC exposure after checking the trial results and appendix. The flag is false when any listed agent has been tried. Novelty reduced from 2 to 1 without raising the class evidence score. See research/analyses/2026-12-13-emc-trials.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "low",
    keyRisks: "Class toxicity (hypertension, hand-foot, bleeding); likely to share pazopanib's resistance; TAF15::NR4A3 tumours may respond less.",
    openQuestions: ["Does fusion partner (EWSR1 vs TAF15) or KDR expression predict response across the class?"],
    scores: { emcEvidence: 2, mechanisticFit: 3, availability: 3, safety: 2, biomarker: 2, novelty: 1 } },

  { id: "pioglitazone-pparg", drug: "Pioglitazone (and other PPARγ agonists)", drugClass: "PPARγ agonist (thiazolidinedione)", regulatoryStatus: "FDA/EMA-approved (type 2 diabetes)", notTriedInEmc: false,
    mechanism: "Direct PPARγ agonism; whether this is beneficial in fusion-driven EMC remains unresolved.",
    emcVulnerability: { claim: "Davis et al. discuss the NR4A3/PPARγ axis as a research rationale; this does not establish an antitumour dependency.", sourceId: "emcNGS2017" },
    supportingEvidence: [
      { claim: "One patient with diabetes received pioglitazone and had stable metastatic EMC for 13 months before unequivocal progression. The authors explicitly state that pioglitazone's contribution to disease control is unknown.", context: "EMC (reported clinical exposure, n=1; uncontrolled)", sourceId: "emcNGS2017" } ],
    rationale: "Pioglitazone has already been administered to an EMC patient. The uncontrolled observation supports checking the mechanism and treatment timeline, but establishes neither efficacy nor a novel untried therapy.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "moderate",
    keyRisks: "PPARγ agonism is preclinically rational but unproven in EMC; pioglitazone class warnings (fluid retention, bladder-cancer signal).",
    openQuestions: ["Does PPARγ agonism alter growth in molecularly confirmed EMC models under matched controls?", "Can the reported clinical observation be separated from EMC's sometimes indolent natural history?"],
    correctionNote: "2026-09-12: corrected prior untried-in-EMC claim after reading Davis 2017 Discussion. Clinical exposure does not upgrade efficacy evidence; novelty score reduced from 3 to 1.",
    scores: { emcEvidence: 1, mechanisticFit: 2, availability: 3, safety: 3, biomarker: 1, novelty: 1 } },

  { id: "hdac-inhibitors", drug: "Romidepsin / panobinostat (HDAC inhibitors)", drugClass: "histone deacetylase inhibitor", regulatoryStatus: "Approved (CTCL/PTCL; myeloma)", notTriedInEmc: true,
    mechanism: "HDAC inhibition reshapes the chromatin/transcriptional state on which fusion oncoproteins depend.",
    emcVulnerability: { claim: "EMC is driven by an NR4A3 fusion transcription factor; epigenetic/transcriptional state is a candidate dependency.", sourceId: "remiszewski2025" },
    supportingEvidence: [
      { claim: "High-throughput screen of 221 anticancer drugs on a patient-derived EMC cell line (NCC-EMC1-C1) identified romidepsin, panobinostat and brigatinib as low-IC50 hits.", context: "EMC (cell line)", sourceId: "emcCellLine2025" } ],
    rationale: "An unbiased drug screen on an EMC cell line flagged two approved HDAC inhibitors — concrete, EMC-derived preclinical support for an epigenetic strategy.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "moderate",
    keyRisks: "Single cell-line screen; HDAC-inhibitor toxicity (cytopenias, cardiac); in vitro IC50 may not translate.",
    openQuestions: ["Do HDAC inhibitors show activity in EMC PDX/in vivo models?"],
    scores: { emcEvidence: 1, mechanisticFit: 2, availability: 3, safety: 2, biomarker: 0, novelty: 3 } },

  { id: "ntrk-inhibitors", drug: "Larotrectinib / entrectinib", drugClass: "TRK inhibitor", regulatoryStatus: "Approved (NTRK-fusion cancers)", notTriedInEmc: true, weakRationale: true,
    mechanism: "Inhibit TRK (NTRK) receptor kinases.",
    emcVulnerability: { claim: "EMC shows pan-Trk immunopositivity and NTRK2/3 transcript upregulation.", sourceId: "warmke2023" },
    supportingEvidence: [
      { claim: "Pan-Trk positive in 35.4% of EMC with NTRK2/3 upregulation by RNA sequencing — but NO NTRK gene fusion was identified.", context: "EMC", sourceId: "warmke2023" } ],
    rationale: "Pan-Trk/NTRK expression raises the question of TRK inhibition, but EMC lacks NTRK fusions and expression alone rarely predicts TRK-inhibitor response — included to document the lead and its weakness.",
    evidenceTier: "T0-mechanistic", speculationLevel: "high",
    keyRisks: "Expression is not an NTRK fusion; TRK inhibitors work in fusion-positive disease, so the mechanistic rationale here is weak.",
    openQuestions: ["Is any EMC TRK-pathway-dependent in functional assays?"],
    scores: { emcEvidence: 1, mechanisticFit: 1, availability: 3, safety: 2, biomarker: 1, novelty: 3 } },

  { id: "brigatinib-screen-hit", drug: "Brigatinib", drugClass: "ALK/ROS1 (multikinase) inhibitor", regulatoryStatus: "Approved (ALK+ NSCLC)", notTriedInEmc: true,
    mechanism: "ALK/ROS1 and multikinase inhibition; mechanism of any EMC effect is undefined (possible off-target multikinase activity).",
    emcVulnerability: { claim: "Empirical sensitivity in an EMC cell-line drug screen, mechanism not yet defined.", sourceId: "emcCellLine2025" },
    supportingEvidence: [
      { claim: "Low IC50 in the NCC-EMC1-C1 patient-derived EMC cell-line screen.", context: "EMC (cell line)", sourceId: "emcCellLine2025" } ],
    rationale: "A hypothesis-generating screen hit worth mechanistic follow-up; included for completeness with the caveat that its EMC mechanism is unknown.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "high",
    keyRisks: "Single-cell-line screen; no mechanistic rationale; ALK/ROS1 not implicated in EMC.",
    openQuestions: ["What target mediates brigatinib's effect in EMC cells?"],
    scores: { emcEvidence: 1, mechanisticFit: 1, availability: 3, safety: 2, biomarker: 0, novelty: 3 } },

  { id: "nr4a3-modulation", drug: "NR4A3/NOR1-directed modulators (e.g. prostaglandin-A2-related compounds, NR4A ligands)", drugClass: "nuclear-receptor modulator", regulatoryStatus: "No clinical-grade agent; research compounds", notTriedInEmc: true,
    mechanism: "Pharmacologically modulate the NR4A3 (NOR1) nuclear receptor that, as the EWSR1::NR4A3 fusion, drives EMC.",
    emcVulnerability: { claim: "The EWSR1::NR4A3 fusion transcription factor is EMC's defining oncogenic driver, and the NOR1 ligand-binding domain is pharmacologically engageable despite 'orphan' status.", sourceId: "nor1Pga2_2005" },
    supportingEvidence: [
      { claim: "Prostaglandin A2 binds the NOR1 ligand-binding domain and transactivates it, indicating NOR1 is druggable.", context: "biochemical", sourceId: "nor1Pga2_2005" },
      { claim: "NR4A-family receptors regulate proliferation/apoptosis and are an emerging therapeutic target class.", context: "general", sourceId: "nr4aReview2019" } ],
    rationale: "The highest-value but hardest target: hit the fusion's DNA-binding receptor directly. Mechanistically central; pharmacologically immature.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "high",
    keyRisks: "No clinical-grade NR4A3 drug exists; whether to agonise or antagonise the fusion is unclear; selectivity within the NR4A family.",
    openQuestions: ["Can a drug-like molecule modulate EWSR1::NR4A3 transcriptional output and kill EMC cells?"],
    scores: { emcEvidence: 1, mechanisticFit: 3, availability: 1, safety: 1, biomarker: 0, novelty: 3 } },

  { id: "transcriptional-bet-cdk", drug: "BET (BRD4) or CDK7/CDK9 inhibitors", drugClass: "transcriptional inhibitor", regulatoryStatus: "Investigational (oncology trials)", notTriedInEmc: true,
    mechanism: "Inhibit transcriptional co-regulators (BRD4, CDK7/9) that fusion oncoproteins depend on.",
    emcVulnerability: { claim: "EMC's NR4A3 fusion is a chimeric transcription factor that activates target genes via chromatin modification — a candidate transcriptional/chromatin dependency.", sourceId: "transcriptionMech2016" },
    supportingEvidence: [
      { claim: "The EMC fusion oncoprotein (TFG::NR4A3) drives transcriptional activation of target genes via chromatin modification of their promoters, indicating a chromatin/transcription dependency.", context: "EMC (mechanistic)", sourceId: "transcriptionMech2016" } ],
    rationale: "Targets the fusion's transcriptional/chromatin addiction (an EMC-native mechanism); related EWSR1-fusion sarcomas such as Ewing are reportedly BET/CDK-sensitive, though that analogy is unconfirmed for EMC. Investigational agents, no EMC drug data yet.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "high",
    keyRisks: "Narrow therapeutic window/toxicity; the Ewing analogy may not transfer; no EMC data.",
    openQuestions: ["Is EWSR1::NR4A3 transcriptionally dependent on BRD4 or CDK7/9 in EMC models?"],
    scores: { emcEvidence: 1, mechanisticFit: 3, availability: 1, safety: 1, biomarker: 0, novelty: 3 } },

  { id: "mrna-vaccine-checkpoint", drug: "mRNA-LNP vaccine + PD-1/PD-L1 checkpoint inhibitor (± anti-angiogenic TKI)", drugClass: "innate-immune agonist + checkpoint inhibitor", regulatoryStatus: "Components approved; combination investigational", notTriedInEmc: true,
    mechanism: "mRNA-LNP innate-immune agonism (type-I IFN) to convert a cold tumour hot, then checkpoint blockade to license a T-cell response.",
    emcVulnerability: { claim: "EMC is immunologically quiet, with checkpoint inhibitors not systematically active and only isolated immune responses reported.", sourceId: "remiszewski2025" },
    supportingEvidence: [
      { claim: "mRNA–lipid-nanoparticle vaccines are intrinsically immunostimulatory, driving type-I interferon and innate-immune activation (TLR/RIG-I/MDA5) without a separate adjuvant.", context: "mRNA-LNP immunology (general)", sourceId: "lnpImmuno2023" },
      { claim: "In resected high-risk melanoma, adding an individualised neoantigen mRNA vaccine to pembrolizumab improved recurrence-free survival vs pembrolizumab alone (HR 0.56) in a randomised phase 2b trial (KEYNOTE-942).", context: "melanoma (not EMC)", sourceId: "keynote942" } ],
    rationale: "Address the cold-microenvironment problem with a readily available immune stimulant plus checkpoint blockade; the EWSR1::NR4A3 junction is a theoretical neoantigen.",
    evidenceTier: "T0-mechanistic", speculationLevel: "high",
    keyRisks: "Sarcoma immunotherapy generally underperforms; low neoantigen load; immune toxicity; no EMC data.",
    openQuestions: ["Is the EWSR1::NR4A3 junction presented/immunogenic?", "Does EMC have enough T-cell infiltration to reinvigorate?"],
    scores: { emcEvidence: 0, mechanisticFit: 1, availability: 2, safety: 2, biomarker: 0, novelty: 3 } },

  { id: "cdk4-6-inhibitors", drug: "Palbociclib / ribociclib / abemaciclib", drugClass: "CDK4/6 inhibitor", regulatoryStatus: "FDA/EMA-approved (HR+ breast cancer)", notTriedInEmc: true,
    mechanism: "Inhibit CDK4/6-cyclin-D to restore RB-mediated cell-cycle arrest; CDKN2A loss increases dependence on CDK4/6.",
    emcVulnerability: { claim: "EMC expresses CDK4 (100% by IHC in one series) and shows CDKN2A/CDKN2B copy loss, suggesting cell-cycle/CDK4-6 dependence.", sourceId: "giner2023ihc" },
    supportingEvidence: [
      { claim: "CDK4 immunopositive in 100% of cases in a 31-case EMC series.", context: "EMC", sourceId: "giner2023ihc" },
      { claim: "Copy losses including CDKN2A/CDKN2B observed on EMC exome analysis.", context: "EMC", sourceId: "emcNGS2017" } ],
    rationale: "CDK4 expression plus CDKN2A/2B loss is a recognised CDK4/6-inhibitor-sensitising context; palbociclib is approved and untried in EMC.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "moderate",
    keyRisks: "Expression/copy-loss is not proven functional dependence; CDK4/6-inhibitor cytopenias; EMC's quiet genome may limit single-agent effect.",
    openQuestions: ["Is EMC RB-proficient and CDK4/6-dependent in functional assays?"],
    scores: { emcEvidence: 1, mechanisticFit: 2, availability: 3, safety: 2, biomarker: 2, novelty: 3 } },

  { id: "venetoclax-bcl2", drug: "Venetoclax", drugClass: "BCL-2 inhibitor (BH3-mimetic)", regulatoryStatus: "FDA/EMA-approved (CLL, AML)", notTriedInEmc: true,
    mechanism: "Inhibits anti-apoptotic BCL-2 to lower the apoptotic threshold.",
    emcVulnerability: { claim: "Patient-derived EMC ex vivo models show venetoclax activity ONLY IN COMBINATION — the primary text records no monotherapy response in the validation. Any apoptotic-vulnerability inference rests on combination additivity/synergy, not on single-agent sensitivity.", sourceId: "emcModels2023" },
    supportingEvidence: [
      { claim: "Venetoclax showed NO monotherapy response in the EMC validation (Bangerter 2023: \"no response to venetoclax as a monotherapy in the validation\"). What is supported is COMBINATION activity only — dose-dependent additive and synergistic effects with carfilzomib and doxorubicin, synergistic in USZ20-EMC1 and additive in USZ22-EMC2. Corrected 2026-08-06 by the route framing audit; the prior wording claimed monotherapy sensitivity 'validated across two models', which the primary text refutes.", context: "EMC (ex vivo)", sourceId: "emcModels2023" } ],
    rationale: "An approved BH3-mimetic with COMBINATION-ONLY activity in EMC ex vivo models — no monotherapy response was observed, and the 40-drug discovery panel ran on USZ20-EMC1 alone; a biomarker-testable (BCL-2) repurposing lead, especially in combination.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "moderate",
    keyRisks: "Ex vivo only; BCL-2 dependence not yet confirmed in vivo; tumour-lysis/cytopenia risks.",
    openQuestions: ["Does venetoclax (alone or with anthracycline) show activity in EMC in vivo?"],
    scores: { emcEvidence: 1, mechanisticFit: 1, availability: 3, safety: 2, biomarker: 1, novelty: 3 } },

  { id: "carfilzomib-proteasome", drug: "Carfilzomib", drugClass: "proteasome inhibitor", regulatoryStatus: "FDA/EMA-approved (multiple myeloma)", notTriedInEmc: true,
    mechanism: "Irreversible proteasome inhibition causing proteotoxic stress and apoptosis.",
    emcVulnerability: { claim: "Patient-derived EMC ex vivo models are sensitive to carfilzomib.", sourceId: "emcModels2023" },
    supportingEvidence: [
      { claim: "Carfilzomib sensitivity identified and validated across two patient-derived EMC ex vivo models, including synergistic combinations.", context: "EMC (ex vivo)", sourceId: "emcModels2023" } ],
    rationale: "Approved proteasome inhibitor with validated EMC ex vivo activity; worth mechanistic follow-up and combination testing.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "moderate",
    keyRisks: "Ex vivo only; mechanism of EMC sensitivity undefined; cardiac/renal toxicity.",
    openQuestions: ["What drives proteasome-inhibitor sensitivity in EMC, and does it hold in vivo?"],
    scores: { emcEvidence: 1, mechanisticFit: 1, availability: 3, safety: 2, biomarker: 0, novelty: 3 } },

  { id: "anthracycline-combination-synergy", drug: "Anthracycline + venetoclax or carfilzomib (combination)", drugClass: "cytotoxic + targeted combination", regulatoryStatus: "Individually approved; combination investigational", notTriedInEmc: true,
    mechanism: "Pair standard anthracycline cytotoxicity with an apoptotic (BCL-2) or proteotoxic (proteasome) sensitiser identified as synergistic in EMC models.",
    emcVulnerability: { claim: "EMC ex vivo models showed drug synergies between doxorubicin and venetoclax/carfilzomib.", sourceId: "emcModels2023" },
    supportingEvidence: [
      { claim: "Synergistic combinations (doxorubicin with venetoclax/carfilzomib) were identified by functional screening in patient-derived EMC models.", context: "EMC (ex vivo)", sourceId: "emcModels2023" } ],
    rationale: "EMC is anthracycline-treated already; adding a screen-validated synergistic partner is a low-barrier way to improve on a current backbone.",
    evidenceTier: "T1-preclinical-or-analog", speculationLevel: "moderate",
    keyRisks: "Ex vivo synergy may not translate; overlapping toxicities; combination trials are harder in an ultra-rare disease.",
    openQuestions: ["Does anthracycline + venetoclax/carfilzomib improve response over anthracycline alone in EMC models?"],
    scores: { emcEvidence: 1, mechanisticFit: 2, availability: 3, safety: 2, biomarker: 0, novelty: 2 } },
];

for (const c of CANDIDATES) c.priorityScore = Object.values(c.scores).reduce((a, b) => a + b, 0);

// Evidence TYPE — what we actually know about this drug IN EMC. This is the honest axis for
// "is this a real lead", kept ORTHOGONAL to novelty (notTriedInEmc / scores.novelty). The
// composite priorityScore deliberately mixes the two and so must NOT be used as a discovery
// ranking; presentation is organised by (evidenceType x novelty) instead.
//   clinical       = direct EMC patient evidence
//   clinical-class = the drug class is clinically active in EMC; these specific agents are extensions
//   in-vivo        = animal EMC model
//   ex-vivo        = patient-derived EMC cell model / functional drug screen
//   genomic        = EMC tissue IHC / genomic rationale, not yet functional
//   mechanistic    = mechanism / analogy only, no EMC-specific data
const EVIDENCE_TYPE = {
  "imatinib-kit-subset": "clinical",
  "vegfr-tki-extension": "clinical-class",
  "zaltoprofen-pparg": "in-vivo",
  "carfilzomib-proteasome": "ex-vivo",
  "venetoclax-bcl2": "ex-vivo",
  "anthracycline-combination-synergy": "ex-vivo",
  "hdac-inhibitors": "ex-vivo",
  "brigatinib-screen-hit": "ex-vivo",
  "cdk4-6-inhibitors": "genomic",
  "pioglitazone-pparg": "mechanistic",
  "ntrk-inhibitors": "mechanistic",
  "nr4a3-modulation": "mechanistic",
  "transcriptional-bet-cdk": "mechanistic",
  "mrna-vaccine-checkpoint": "mechanistic",
};
const EVIDENCE_RANK = { clinical: 5, "clinical-class": 4, "in-vivo": 3, "ex-vivo": 2, genomic: 1.5, mechanistic: 1 };
for (const c of CANDIDATES) {
  if (!EVIDENCE_TYPE[c.id]) throw new Error("missing evidenceType for candidate " + c.id);
  c.evidenceType = EVIDENCE_TYPE[c.id];
  c.evidenceStrength = EVIDENCE_RANK[c.evidenceType];
}
// `rank` stays the (documented, secondary) priorityScore order; presentation in the manuscript
// and figures is organised by evidenceType x novelty, not by this rank.
CANDIDATES.sort((a, b) => b.priorityScore - a.priorityScore);
CANDIDATES.forEach((c, i) => (c.rank = i + 1));

const used = new Set();
for (const c of CANDIDATES) { used.add(c.emcVulnerability.sourceId); (c.supportingEvidence || []).forEach((e) => e.sourceId && used.add(e.sourceId)); }
const citations = {};
for (const k of Object.keys(CITES)) if (used.has(k)) citations[k] = CITES[k];

const doc = {
  schemaVersion: 1,
  disease: "extraskeletal myxoid chondrosarcoma",
  diseaseSlug: "emc",
  landscapeNote: "EMC has a genomically QUIET landscape: clinical NGS of metastatic EMC found no recurrent clinically-actionable mutations (CDKN2A/2B copy loss noted), and the KIT mutation is a rare (~5%) exception. Repurposing should therefore target the NR4A3 fusion / lineage biology (angiogenesis, PPARγ, transcription/epigenetics, apoptosis) and lean on unbiased patient-derived-model drug screens, rather than expecting actionable driver mutations.",
  disclaimer: "RESEARCH HYPOTHESES ONLY. These are mechanistic ideas and prioritization scores for investigation - not treatments, not medical advice, and not endorsed for clinical use. None of these drugs is known to work in EMC. Not for the cited clinical registry, and not for any patient-facing use. See research/hypotheses/METHODOLOGY.md.",
  tiers: {
    "T0-mechanistic": "Mechanistic rationale only; no EMC or close-analog data.",
    "T1-preclinical-or-analog": "Preclinical signal (in vitro/in vivo/screen) or strong analogy in a related fusion-driven sarcoma.",
    "T2-emc-case-signal": "Case report(s)/molecular signal in EMC.",
    "T3-emc-clinical-evidence": "Prospective or substantial clinical evidence in EMC (eligible to graduate into the clinical registry's emergingTreatments after clinician review).",
  },
  scoring: {
    method: "Each candidate is scored 0-3 on six criteria; composite priorityScore = sum (max 18). A transparent triage heuristic ONLY, NOT a probability of success and NOT a discovery ranking: it sums evidence with novelty/safety/availability, which floats already-known drugs to the top. Read candidates by evidenceType x novelty (these orthogonal fields), not by priorityScore.",
    criteria: {
      emcEvidence: "Strength of EMC-specific evidence (0 mechanism-only … 3 EMC clinical).",
      mechanisticFit: "Directness of engagement with a validated EMC driver.",
      availability: "0 preclinical-only … 2 investigational w/ human safety … 3 approved.",
      safety: "Tolerability/known safety (0 narrow window … 3 well-tolerated).",
      biomarker: "Existence of a biomarker to select likely responders.",
      novelty: "Degree to which it is untried in EMC.",
    },
  },
  citations,
  candidates: CANDIDATES,
};

const out = join(dirname(fileURLToPath(import.meta.url)), "candidates.json");
writeFileSync(out, JSON.stringify(doc, null, 2) + "\n");
console.log(`Wrote ${CANDIDATES.length} candidates (${Object.keys(citations).length} citations).`);
console.log("Ranked by priority score:");
for (const c of CANDIDATES) console.log(`  ${String(c.priorityScore).padStart(2)}  ${c.id}  [${c.evidenceTier}]${c.subsetRestricted ? " (subset)" : ""}${c.weakRationale ? " (weak rationale)" : ""}`);
