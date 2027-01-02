---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CHSY1
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: Q86X52
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 15
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CHSY1 (human)

## Current model (mechanistic narrative)

CHSY1 is a secreted bifunctional glycosyltransferase that polymerizes chondroitin sulfate chains on proteoglycans, thereby governing extracellular matrix composition and several developmental signaling pathways [PMID:21129727, PMID:23811343]. It carries two distinct catalytic activities—glucuronic acid (GlcUA) transferase and N-acetylgalactosamine (GalNAc) transferase—that add disaccharide units during chain elongation, acting cooperatively with CSGALNACT1 to control chain number and length [PMID:23811343]. CHSY1 functions within heterodimeric complexes with the stabilizing subunits CHPF or CHPF2 and elongates chains by a non-processive, disruptive mechanism [PMID:bio_10.1101_2025.03.21.644485]. Through its enzymatic output, CHSY1 acts as a FRINGE enzyme that restrains NOTCH signaling: its loss drives excess JAG1 production and NOTCH activation, a phenotype rescued by catalytically active but not catalytic-dead enzyme [PMID:21129727]. The chondroitin sulfate it produces additionally negatively regulates BMP signaling in chondrocytes [PMID:35390446], facilitates cell-surface sonic hedgehog binding [PMID:28652022], and stabilizes the matrix proteoglycan versican [PMID:37175152]. In vivo, CHSY1 is required for skeletal development, controlling joint patterning, bone density, and chondroitin sulfation balance [PMID:22280990], and its activity sustains intervertebral disc matrix homeostasis downstream of sensory CGRP/RAMP1/CREB signaling [PMID:36047655]. CHSY1 expression is induced transcriptionally by TGF-β via MAPK/c-Jun/Sp1 [PMID:26356269] and by CANT1/β-catenin/TCF4 signaling [PMID:41928906], while its translation is controlled post-transcriptionally by polyamine-mediated unfolding of a 5'-UTR RNA G-quadruplex [PMID:30401686]. CHSY1 also promotes tumor progression in hepatocellular and colorectal carcinoma through Hedgehog and PI3K/AKT/HIF1A-coupled metabolic mechanisms [PMID:28652022, PMID:37749638].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005576 extracellular region, GO:0031012 extracellular matrix
- **pathway (Reactome):** R-HSA-1474244 Extracellular matrix organization, R-HSA-1266738 Developmental Biology, R-HSA-162582 Signal Transduction, R-HSA-1430728 Metabolism
- **partners:** CHPF, CHPF2, CSGALNACT1
- **complexes:** CHSY1-CHPF heterodimer, CHSY1-CHPF2 heterodimer

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | CHSY1 is a secreted FRINGE enzyme required for chondroitin sulfate biosynthesis and for modulation of NOTCH signaling; loss of CHSY1 triggers massive production of JAG1 and subsequent NOTCH activation, which is reversed by wild-type but not catalytically dead CHSY1, demonstrating that its Fringe enzymatic activity is required for NOTCH regulation. | PMID:21129727 | American journal of human genetics |
| 2012 | High | Chsy1 is required for joint patterning and bone density in mice; Chsy1 knockout causes chondrodysplasia, decreased bone density, and ectopic joint formation in distal digits associated with a shift in cell orientation and imbalance in chondroitin sulfation. | PMID:22280990 | Developmental biology |
| 2013 | High | CHSY1 has two glycosyltransferase activities (GlcUA transferase and GalNAc transferase) responsible for adding disaccharide units to chondroitin sulfate chains; the F362S missense mutation reduces both activities by ~50% and abrogates the cooperative elongation of chains initiated by chondroitin N-acetylgalactosaminyltransferase-1 (CSGALNACT1), demonstrating that CHSY1 regulates chain number/length cooperatively with CSGALNACT1. | PMID:23811343 | Biochimica et biophysica acta |
| 2015 | Medium | TGF-β induces CHSY1 expression in nucleus pulposus cells via MAPK signaling and activation of transcription factors c-Jun and Sp1; knockdown of c-Jun or Sp1 reduces TGF-β-mediated CHSY1 promoter activity and sulfated GAG accumulation; silencing CHSY1 reduces TGF-β-induced sulfated GAG accumulation. | PMID:26356269 | Cellular physiology and biochemistry |
| 2017 | Medium | CHSY1 promotes hepatocellular carcinoma cell migration, invasion, and EMT by increasing cell-surface chondroitin sulfate that facilitates sonic hedgehog binding and Hedgehog pathway signaling; pharmacological Hedgehog inhibition reverses CHSY1-induced migration, invasion, and lung metastasis. | PMID:28652022 | Cancer letters |
| 2018 | Medium | TGF-β1-mediated upregulation of CHSY1 mRNA in vascular smooth muscle cells occurs via a ROS/NADPH oxidase (Nox)-dependent pathway involving Smad2 linker region phosphorylation and MAPK activation; Nox inhibitors (DPI, apocynin) block both Smad2 linker phosphorylation and CHSY1 mRNA induction. | PMID:30417274 | Journal of cell communication and signaling |
| 2018 | High | Polyamines stimulate CHSY1 protein synthesis by destabilizing an RNA G-quadruplex (G4) structure in the 5'-UTR of CHSY1 mRNA (positions -202 to -117 relative to initiation codon); site-directed mutagenesis that prevents G4 formation abolishes the polyamine-stimulated increase in CHSY1 synthesis. | PMID:30401686 | The Biochemical journal |
| 2019 | Medium | Endothelin-1 increases CHSY-1 protein levels in bovine aortic endothelial cells via ETB receptor signaling through Rho kinase and actin cytoskeletal rearrangement, leading to TGF-β type I receptor transactivation and Smad2C phosphorylation; this pathway does not involve MMPs. | PMID:30809816 | The Journal of pharmacy and pharmacology |
| 2021 | Medium | ET-1 increases CHSY1 expression in human VSMCs through transactivation of both EGF receptor and TGF-β receptor; EGF receptor transactivation by ET-1 is dependent on NADPH oxidase (NOX) and ERK1/2 phosphorylation. | PMID:34837677 | Cell journal |
| 2022 | High | CGRP from sensory nerves maintains intervertebral disc chondroitin sulfate homeostasis by regulating nucleus pulposus cell CHSY1 expression via the CGRP receptor component RAMP1 and CREB signaling; CHSY1 knockout mice phenocopy sensory denervation-induced ECM disorder, placing CHSY1 downstream of the CGRP/RAMP1/CREB axis. | PMID:36047655 | Advanced science |
| 2022 | Medium | Chsy1 deficiency in chondrocytes reduces extracellular matrix production and promotes endochondral osteogenesis by upregulating BMP signaling; BMP inhibitor LDN193189 rescues the ECM and osteogenesis defects caused by Chsy1 knockdown, placing Chsy1 as a negative regulator of BMP signaling in cartilage. | PMID:35390446 | Gene |
| 2023 | Medium | Chsy1 knockdown at peripheral nerve lesion sites decreases versican core protein accumulation in perineurium, associated with functional recovery of compound muscle action potential after end-to-side neurorrhaphy, indicating that CHSY1-synthesized chondroitin sulfate chains stabilize versican in the extracellular matrix. | PMID:37175152 | Molecules |
| 2023 | Medium | CHSY1 promotes CD8+ T cell exhaustion and PD-L1 upregulation through activation of the succinate metabolism pathway and the PI3K/AKT/HIF1A pathway, facilitating colorectal cancer liver metastasis; artemisinin inhibits CHSY1 activity and synergizes with anti-PD1. | PMID:37749638 | Journal of experimental & clinical cancer research |
| 2025 | High | CHSY1 forms four heterodimeric complexes (CHSY1-CHPF, CHSY1-CHPF2, CHSY3-CHPF, CHSY3-CHPF2) that polymerize chondroitin sulfate chains; cryo-EM structure and mutational analysis confirm that CHSY1 (and CHSY3) are the catalytically active bifunctional glycosyltransferases, while CHPF and CHPF2 play a stabilizing role; chain polymerization follows a non-processive, disruptive mechanism. | PMID:bio_10.1101_2025.03.21.644485 | bioRxiv |
| 2026 | Medium | CANT1 binds and stabilizes β-catenin, which translocates to the nucleus to activate CHSY1 transcription via TCF4; loss of CANT1/β-catenin signaling reduces CHSY1 expression and consequently reduces GAG and proteoglycan (ACAN) and COL2α1 production, causing skeletal ECM defects. | PMID:41928906 | Research (Washington, D.C.) |

## Citations

- PMID:21129727
- PMID:22280990
- PMID:23811343
- PMID:26356269
- PMID:28652022
- PMID:30401686
- PMID:30417274
- PMID:30809816
- PMID:34837677
- PMID:35390446
- PMID:36047655
- PMID:37175152
- PMID:37749638
- PMID:41928906
- PMID:bio_10.1101_2025.03.21.644485
