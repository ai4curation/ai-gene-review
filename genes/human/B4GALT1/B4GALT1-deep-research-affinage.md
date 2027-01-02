---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B4GALT1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P15291
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 22
citation_count: 20
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for B4GALT1 (human)

## Current model (mechanistic narrative)

B4GALT1 is a Golgi-resident β-1,4-galactosyltransferase that adds galactose to N-glycans and whose activity is subject to assembly-level control: wild-type enzyme exists in monomer–homodimer equilibrium, with catalytic-residue surfaces mediating a silencing homomer, while interaction with ST6GAL1 through noncatalytic charged surfaces forms heteromers required for full sequential N-glycan modification [PMID:31395657, PMID:30352055]. Complex formation with the UDP-galactose transporter SLC35A2 is gated by nucleotide-sugar availability, coupling enzyme output to substrate supply [PMID:40230451]. A p.Asn352Ser variant lowers galactosyltransferase activity by ~50%, reducing galactosylation of ApoB100, fibrinogen, IgG, and transferrin and lowering LDL-C and fibrinogen in knock-in mice, establishing B4GALT1 as a regulator of lipoprotein and coagulation factor metabolism [PMID:34855475]; consistent with this, loss of B4GALT1-dependent galactosylation hypoglycosylates and inactivates CETP, altering HDL homeostasis [PMID:31800099]. Beyond bulk glycoprotein processing, B4GALT1 site-specifically glycosylates defined substrates to control their stability, ligand binding, or trafficking: it N-glycosylates and stabilizes PD-L1, TAZ, CDK11p110, and IL-1R1 (at N193), destabilizes PPARγ, modifies integrin α6/β1 to restrain laminin binding, and modifies the TGF-β receptor as required for galectin-8 recognition [PMID:37303063, PMID:33309857, PMID:42002123, PMID:41860570, PMID:37907465, PMID:39231945]. Independent of catalysis, B4GALT1 binds LRP5/6 in the Golgi and retains them intracellularly to attenuate WNT/β-catenin signaling, a retention antagonized by Wntless engagement [PMID:41182165]. Through these substrate-specific actions B4GALT1 influences immune escape, inflammatory and ferroptotic signaling, integrin-driven migration, and chemoresistance across multiple cancer and disease contexts [PMID:37303063, PMID:37907465, PMID:42002123, PMID:41860570].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005794 Golgi apparatus
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-162582 Signal Transduction, R-HSA-168256 Immune System
- **partners:** ST6GAL1, SLC35A2, LRP5, LRP6, IL1R1, CDK11, UBE2Q1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2019 | High | B4GALT1 and ST6GAL1 interact via highly charged noncatalytic surfaces (leaving active sites exposed), forming heteromers in the Golgi that are required for their full catalytic activity in sequential N-glycan modification. B4GALT1 uses its active-site surface for homomeric assembly, which silences its catalytic activity, whereas ST6GAL1 uses the same noncatalytic surface for both homomers and heteromers. | PMID:31395657 | The Journal of biological chemistry |
| 2018 | High | Wild-type human B4GALT1 exists as a homodimer in dynamic equilibrium with monomer; crystal structures revealed B4GALT1 in both open and closed conformations of the Trp loop and lid regions responsible for donor and acceptor substrate binding. Targeted mutagenesis of key catalytic amino acids impaired homomer formation in vivo, linking catalytic residues to dimer assembly. | PMID:30352055 | PloS one |
| 2021 | High | A missense variant p.Asn352Ser in the functional domain of B4GALT1 reduces galactosyltransferase activity by ~50% compared to wild-type. Carriers show decreased galactosylation and sialylation of ApoB100, fibrinogen, IgG, and transferrin in serum, and B4galt1 353Ser knock-in mice show decreases in LDL-C and fibrinogen, establishing B4GALT1 galactosyltransferase activity as a regulator of lipoprotein and coagulation factor metabolism. | PMID:34855475 | Science (New York, N.Y.) |
| 2023 | Medium | B4GALT1 directly mediates N-linked glycosylation of PD-L1 protein, preventing its proteasomal degradation (posttranscriptional stabilization). Additionally, B4GALT1 stabilizes TAZ protein via glycosylation, which in turn activates CD274 (PD-L1) transcription, thereby promoting immune escape in lung adenocarcinoma. | PMID:37303063 | Journal of experimental & clinical cancer research : CR |
| 2020 | Medium | B4GALT1 interacts with and stabilizes CDK11p110 via N-linked glycosylation, downstream of p65 transcriptional upregulation of B4GALT1, forming a p65-B4GALT1-CDK11p110 signaling axis that promotes chemoresistance in pancreatic ductal adenocarcinoma. | PMID:33309857 | Cancer letters |
| 2023 | High | B4GALT1 modifies the N-glycans of integrin α6 and integrin β1, and its loss increases laminin-binding activity of these integrins, promoting HCC cell migration and invasion. Integrins α6 and β1 were identified as main protein substrates of B4GALT1 by mass spectrometry and GSL-II lectin pull-down. | PMID:37907465 | Oncogenesis |
| 2019 | Medium | In B4GALT1-CDG patients, cholesteryl ester transfer protein (CETP) is hypoglycosylated (specifically hypogalactosylated) and exhibits reduced enzymatic activity, resulting in large HDL particles and altered lipoprotein homeostasis, directly linking B4GALT1-mediated galactosylation to CETP function. | PMID:31800099 | Journal of inherited metabolic disease |
| 2025 | Medium | B4GALT1 interacts with LRP5/6 in the Golgi, causing their retention and reducing LRP5/6 surface translocation, thereby attenuating WNT/β-catenin signaling. B4GALT1 also binds Wntless; Wnt secretion occupying Wntless antagonizes B4GALT1-mediated LRP5/6 retention. Pharmacological uncoupling of Wnt/Wntless with LGK974 enhances LRP5/6 Golgi retention. | PMID:41182165 | The Journal of cell biology |
| 2026 | High | B4GALT1 directly interacts with IL-1R1 and promotes its N-linked glycosylation specifically at the N193 site, thereby enhancing IL-1R1 protein stability and downstream inflammatory signaling in chondrocytes. AAV-mediated knockdown of B4GALT1 in vivo reduced IL-1R1 protein levels and attenuated cartilage degeneration. | PMID:42002123 | Cellular signalling |
| 2026 | Medium | B4GALT1-mediated N-glycosylation of PPARγ destabilizes PPARγ protein; B4GALT1 deficiency impairs PPARγ N-glycosylation, leading to PPARγ stabilization, which transcriptionally represses ACSL4, thereby reducing lipid peroxidation and ferroptosis in hepatocytes during MASLD progression. | PMID:41860570 | Hepatology communications |
| 2025 | Medium | Knockout of GALE (UDP-galactose 4'-epimerase), which reduces intracellular UDP-Gal levels, diminishes the ability of the UDP-Gal transporter SLC35A2 to form homomers and to interact with B4GALT1 in the Golgi, indicating that nucleotide sugar availability regulates B4GALT1-SLC35A2 complex formation. | PMID:40230451 | Frontiers in molecular biosciences |
| 2012 | Medium | B4GALT1 knockdown in K562/ADR leukemia cells downregulated the Hedgehog signaling pathway and reversed multidrug resistance in vitro and in vivo, identifying a functional link between B4GALT1-mediated galactosylation and Hedgehog pathway activity in chemoresistance. | PMID:23024026 | IUBMB life |
| 2016 | Medium | SOCS3 upregulates miR-124-3p, which targets B4GALT1 mRNA, forming a SOCS3/miR-124-3p/B4GALT1 axis that regulates growth and chemosensitivity of CML cells. Luciferase reporter assay confirmed B4GALT1 as a direct target of miR-124-3p. | PMID:27516205 | Journal of hematology & oncology |
| 2016 | Medium | ZFX transcription factor positively regulates B4GALT1 expression in leukemic cells; ZFX silencing decreases B4GALT1 expression and glycoprotein galactosylation. Overexpression of B4GALT1 restored growth and drug resistance in ZFX-silenced cells, placing B4GALT1 downstream of ZFX. | PMID:27797721 | Acta biochimica et biophysica Sinica |
| 2020 | Medium | AKR1C3 interacts with AR-V7 protein in CRPC cells, and this complex represses B4GALT1 expression; B4GALT1 is identified as a tumor suppressor gene in prostate cancer downstream of this complex. The AKR1C3/AR-V7 complex also reciprocally inhibits each other's protein degradation. | PMID:32902124 | Journal of cellular and molecular medicine |
| 2025 | Medium | NOLC1 acts as a transcription factor to activate B4GALT1 transcriptional expression; SPOP (E3 ubiquitin ligase adaptor) mediates ubiquitination and degradation of NOLC1. ECa-associated SPOP mutants abrogate NOLC1 ubiquitination, leading to NOLC1 accumulation and B4GALT1 upregulation, causing abnormal glycosylation and paclitaxel resistance. | PMID:40097806 | Oncogene |
| 2024 | Medium | Galectin-8 interacts with the type II TGF-β receptor and competes with TGF-β binding, suppressing TGF-β-driven EMT and CRC metastasis. The anti-migratory effect of galectin-8 depends on B4GALT1, which modifies N-glycans on TGF-β receptor, establishing B4GALT1 as required for galectin-8 ligand recognition at the TGF-β receptor. | PMID:39231945 | Cell death & disease |
| 2025 | Medium | B4GALT1 galactosylates TCR and CD8 co-receptor components on the CD8+ T-cell surface, and this galactosylation reduces the interaction between TCR and CD8 that is essential for TCR activation. B4GALT1 inactivation enhances TCR-T cell functions but has no effect on CAR-T cells. Substrates were systematically identified by affinity purification and mass spectrometry. | — | bioRxiv |
| 2025 | Medium | B4GALT1 catalyzes galactose elongation of O-glucose glycans specifically on NOTCH1 EGF10 (and NOTCH3 EGF9), forming a 3'-sialyllactose-like structure in cooperation with ST3GAL4. This site-specific elongation significantly impacts NOTCH1 ligand binding and signal transduction. Mutagenesis identified the amino acid at position -2 of the fourth cysteine as critical for galactose elongation. | — | bioRxiv |
| 2023 | Low | UBE2Q1 (an E2 ubiquitin-conjugating enzyme) can interact with B4GALT1 protein as demonstrated by co-immunoprecipitation in colorectal cancer cells overexpressing UBE2Q1, and molecular docking confirmed high-affinity interaction between the UBC domain of UBE2Q1 and B4GALT1. | PMID:37198983 | Protein and peptide letters |
| 2020 | Low | In bone marrow stromal cells, B4GALT1 expression is positively regulated by the upstream transcription factor c-Jun (via JNK/c-Jun pathway), validated by dual luciferase reporter assay. Overexpression of B4GALT1 in stromal cells promoted proliferation of co-cultured AML cells. | PMID:32027290 | Zhongguo shi yan xue ye xue za zhi |
| 2021 | Medium | In myeloproliferative neoplasm megakaryocytes, increased B4GALT1 expression leads to elevated LacNAc (β4-N-acetyllactosamine/Galβ1,4GlcNAc) expression on platelets, which promotes hepatic thrombopoietin (TPO) synthesis independently of platelet mass, linking B4GALT1-mediated galactosylation to TPO regulation. | PMID:33238000 | Blood |

## Citations

- PMID:23024026
- PMID:27516205
- PMID:27797721
- PMID:30352055
- PMID:31395657
- PMID:31800099
- PMID:32027290
- PMID:32902124
- PMID:33238000
- PMID:33309857
- PMID:34855475
- PMID:37198983
- PMID:37303063
- PMID:37907465
- PMID:39231945
- PMID:40097806
- PMID:40230451
- PMID:41182165
- PMID:41860570
- PMID:42002123
