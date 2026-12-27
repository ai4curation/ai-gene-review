---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASPH
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q12797
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 14
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASPH (human)

## Current model (mechanistic narrative)

ASPH is the catalytic aspartyl/asparaginyl β-hydroxylase encoded together with the calsequestrin-binding isoform junctin and the noncatalytic isoform humbug from a single ~200 kb locus that uses separate promoters and alternative splicing [PMID:10956665]. As a 2-oxoglutarate-dependent dioxygenase, ASPH performs stereoselective (3R)-hydroxylation of aspartyl/asparaginyl residues through dioxygen activation, hydrogen-atom transfer, and a rate-limiting rebound step, employing an atypical Fe(II) coordination in which a water molecule stabilized by the second-sphere residue Asp721 substitutes for the usual His-His-Asp/Glu triad, with the TPR domain shaping substrate binding [PMID:38455014]. This catalytic activity, not mere expression, drives cancer cell migration, EMT, and metastasis, as a hydroxylase-dead mutant fails to promote migration and ASPH physically engages the EMT regulator vimentin [PMID:29764768]. Mechanistically, ASPH operates as a hub for oncogenic signaling: it interacts with Notch receptors, JAG ligands, and ADAM10/17 to activate Notch and license pro-metastatic exosome release [PMID:31694640], cooperates with INPP5F to amplify Notch-driven c-MYC/cyclin E1 expression and proliferation [PMID:34996491], and partners with RUVBL2 to enhance MAPK and Notch signaling in lung adenocarcinoma [PMID:41454078]. ASPH additionally upregulates SQSTM1/p62 and the SLC7A11-GPX4 axis to promote autophagy while suppressing ferroptosis, and its loss sensitizes hepatocellular carcinoma to sorafenib [PMID:39706251], and it regulates osteogenic differentiation and senescence of mesenchymal stem cells through GSK3β/Wnt signaling [PMID:33015050]. Genetically, homozygous loss-of-function mutations that impair hydroxylase activity cause Traboulsi syndrome (facial dysmorphism, lens dislocation, anterior-segment abnormalities), recapitulated by Asph-knockout mice [PMID:24768550], while rare heterozygous variants acting through the junctin isoform cause exertional heat illness and malignant hyperthermia susceptibility [PMID:35697689].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016491 oxidoreductase activity, GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease
- **partners:** VIM, NOTCH, JAG1, ADAM10, ADAM17, INPP5F, RUVBL2, HRASLS2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | High | The mouse ASPH (BAH) gene encodes aspartyl β-hydroxylase, a catalytic enzyme, and shares exons with junctin (a calsequestrin-binding protein) and a noncatalytic isoform called humbug (lacking the catalytic domain); all three genes use separate promoters and alternative splicing from the same genomic locus of ~200 kb with 24 exons. | PMID:10956665 | The Journal of biological chemistry |
| 2014 | High | Homozygous loss-of-function mutations in ASPH (truncating and missense) cause Traboulsi syndrome (facial dysmorphism, lens dislocation, anterior-segment abnormalities, spontaneous filtering blebs); the mutations are predicted to severely impair the enzymatic hydroxylase function of ASPH, and Asph-knockout mice show foreshortened snout phenotype consistent with the human syndrome. | PMID:24768550 | American journal of human genetics |
| 2018 | Medium | The hydroxylase catalytic activity of ASPH (not merely its expression) is required for promoting hepatocellular carcinoma (HCC) cell migration and EMT in vitro and intrahepatic/distant metastasis in vivo; a hydroxylase-dead ASPH mutant fails to promote migration. ASPH physically interacts with vimentin, an EMT regulator, and this interaction mediates its pro-migratory effect. | PMID:29764768 | EBioMedicine |
| 2019 | Medium | ASPH physically interacts with Notch receptors, Notch ligands (JAGs), and Notch regulators (ADAM10/17) to activate the Notch signaling cascade; this activation provides substrates (especially MMPs/ADAMs) for synthesis and release of pro-metastatic exosomes. Small molecule inhibitors (SMIs) of ASPH's β-hydroxylase activity abrogate these effects. | PMID:31694640 | Molecular cancer |
| 2022 | High | Rare heterozygous pathogenic variants in ASPH, which encodes junctin (a regulator of excitation-contraction coupling), cause exertional heat illness and malignant hyperthermia susceptibility; pathogenicity was validated in CRISPR-edited C2C12 myotubes and transgenic zebrafish. | PMID:35697689 | Nature communications |
| 2019 | Low | Bioinformatic analysis identified 105 putative ASPH hydroxylation substrates in the human proteome; among these, fibrillin-1 (FBN1) and LTBP2—both associated with inherited ectopia lentis—contain the ASPH hydroxylation motif and are essential for microfibril and ciliary zonule development, implicating ASPH-mediated hydroxylation in zonule formation and lens stability. | PMID:30600741 | Ophthalmic genetics |
| 2024 | Medium | AspH (ASPH) catalyzes stereoselective (3R)-hydroxylation of aspartyl- and asparaginyl-residues via a dioxygen activation–HAT–rebound hydroxylation mechanism. Unusually for 2OG hydroxylases, AspH lacks the standard Asp/Glu of the His-His-Asp/Glu Fe-binding triad; instead, a water molecule stabilized by second-coordination-sphere residue Asp721 coordinates Fe(II). The rebound hydroxylation step (not HAT) is rate-limiting. The TPR domain influences substrate binding and undergoes dynamic motions during catalysis. | PMID:38455014 | Chemical science |
| 2024 | Low | Clinical mutations in second-coordination-sphere (R735W, R735Q, R688Q) and long-range (G434V) residues of AspH alter binding interactions with co-substrate 2-oxoglutarate and substrate in ferryl complexes, and change activation energies for the HAT step, compared to wild-type. These mutations are linked to Traboulsi syndrome and chronic kidney disease. | PMID:38839574 | Chemphyschem |
| 2022 | Medium | INPP5F interacts physically with ASPH (co-immunoprecipitation) and activates the Notch signaling pathway via this interaction to upregulate c-MYC and cyclin E1, promoting HCC cell proliferation; cytoplasmic translocation of INPP5F (regulated by NES/NLS signals) is required for this ASPH-mediated Notch activation. | PMID:34996491 | Journal of experimental & clinical cancer research |
| 2024 | Medium | ASPH upregulates SQSTM1/P62 and the SLC7A11-GPX4 axis, thereby promoting autophagy but blocking ferroptosis in HCC cells; ASPH knockout sensitizes HCC cells to sorafenib by attenuating autophagy and enabling senescence, apoptosis, and ferroptosis. ASPH promotes tumor growth and metastasis in vivo. | PMID:39706251 | Cancer letters |
| 2020 | Medium | ASPH regulates osteogenic differentiation and cellular senescence of bone marrow mesenchymal stem cells (BMSCs) through Wnt signaling mediated by GSK3β; depletion of Asph suppressed osteogenic differentiation and accelerated senescence, while overexpression had the opposite effect. | PMID:33015050 | Frontiers in cell and developmental biology |
| 2023 | Low | ASPH overexpression promotes epithelial-to-mesenchymal transition (EMT) and metastasis in intrahepatic cholangiocarcinoma cells via a GSK3β/SHH/GLI2 axis: ASPH overexpression decreases phospho-GSK3β and upregulates SHH signaling elements GLI2 and SUFU. Knockdown of ASPH inhibits migration and invasion. | PMID:37132101 | Current protein & peptide science |
| 2025 | Medium | ASPH interacts physically with RUVBL2 (identified by immunoprecipitation combined with mass spectrometry) and enhances activation of MAPK and Notch signaling pathways through this interaction to promote lung adenocarcinoma cell migration and metastasis. | PMID:41454078 | Frontiers of medicine |
| 2025 | Medium | HRASLS2 interacts with ASPH protein (co-immunoprecipitation) and increases ASPH protein stability; ASPH overexpression reverses the inhibitory effects of HRASLS2 knockdown on pancreatic cancer cell growth and glycolysis, placing ASPH downstream of HRASLS2 in a stability-dependent pathway. | PMID:40833600 | Naunyn-Schmiedeberg's archives of pharmacology |

## Citations

- PMID:10956665
- PMID:24768550
- PMID:29764768
- PMID:30600741
- PMID:31694640
- PMID:33015050
- PMID:34996491
- PMID:35697689
- PMID:37132101
- PMID:38455014
- PMID:38839574
- PMID:39706251
- PMID:40833600
- PMID:41454078
