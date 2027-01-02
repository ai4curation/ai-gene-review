---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FOXS1
affinage_run_date: 2026-06-09T23:54:44
uniprot_accession: O43638
self_evaluation_pairwise: win
n_discoveries: 16
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for FOXS1 (human)

## Current model (mechanistic narrative)

FOXS1 is a forkhead box transcription factor that functions as a context-dependent transcriptional and post-translational regulator, first defined in vivo through knockout mice as a regulator of motor function and energy homeostasis and as an early marker of sensory neuron commitment in neural-crest-derived dorsal root ganglia [PMID:15964817, PMID:17309606]. A recurring theme across its biology is potentiation of TGF-β-driven fibrogenic programs: FOXS1 is itself a transcriptional target of TGF-β1 and amplifies TGF-β1/Smad2/3 signaling to drive myofibroblast gene expression while suppressing adipogenic programs in adipocyte stem cells, hepatic stellate cells, and renal tubular cells [PMID:38280429, PMID:39709913, PMID:40774386, PMID:42246553]. In hepatic stellate cells this operates as a positive feedback loop maintained by FTO-mediated m6A control of the FOXS1-targeting miR-212-5p [PMID:42246553]. In cancer, FOXS1 acts through both transcriptional and protein-stability mechanisms: it drives CXCL8-dependent EMT and angiogenesis [PMID:35898871], stabilizes GLI1 by blocking its ubiquitination to activate Hedgehog signaling [PMID:37890593], and binds HILPDA to engage FAK/PI3K/AKT-driven EMT [PMID:38780613], while in other contexts it restrains Wnt/β-catenin signaling and suppresses tumor growth [PMID:30500980]. FOXS1 also operates post-translationally as a degradation adaptor, binding TGFBI and facilitating its LAMP2A-dependent chaperone-mediated autophagy [PMID:39864590]. In valvular interstitial cells, FOXS1 directly binds the BSCL2 promoter to repress it, lowering ABCA1/ABCG1 cholesterol transporters via the PPARγ/LXRα axis and triggering NLRP3 inflammasome-driven osteogenic calcification [PMID:40990096]. Its activity is constrained by upstream repressors including GLI1, miR-125a-5p, and NFKB1 [PMID:30918291].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0140096 catalytic activity, acting on a protein, GO:0060090 molecular adaptor activity
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-9612973 Autophagy, R-HSA-1643685 Disease
- **partners:** GLI1, HILPDA, TGFBI, LAMP2A
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2005 | Medium | Foxs1 knockout mice (Foxs1-beta-gal/beta-gal knock-in) show enhanced motor performance on a rotating rod and reduced body weight gain on high-fat diet, with increased uncoupling protein 1 mRNA, establishing Foxs1 as a regulator of motor function and energy homeostasis through dorsomedial hypothalamic neurons and sympathetic outflow. | PMID:15964817 | Molecular and cellular biology |
| 2007 | Medium | Foxs1 expression marks early sensory neuron precursors and is mutually exclusive with Sox10 (present in undifferentiated multipotent neural crest cells), establishing Foxs1 as an early marker of sensory neuron commitment during dorsal root ganglion formation. | PMID:17309606 | Differentiation; research in biological diversity |
| 2008 | Medium | Fkhl18 (FOXS1) suppresses transcriptional activity of FoxO3a and FoxO4; its loss in knockout mice leads to apoptosis of periendothelial cells in fetal testis via elevated FoxO activity, causing vascular gaps in testicular blood vessels. | PMID:18288644 | Molecular reproduction and development |
| 2017 | Medium | FOXS1 mediates interferon-tau (IFNT) signaling in bovine endometrial epithelial cells; FOXS1 knockdown after IFNT2 or IFNTc1 treatment down-regulates IRF3 and IRF9 and up-regulates STAT1, STAT2, and IRF8, demonstrating FOXS1 as a transcriptional intermediary in the IFNT signaling cascade. | PMID:28199372 | PloS one |
| 2018 | Medium | FOXS1 overexpression in gastric cancer cell lines suppresses proliferation, metastasis, and EMT and downregulates β-catenin, c-Myc, and cyclin-D1, placing FOXS1 as a negative regulator of the Wnt/β-catenin pathway; FOXS1 knockdown has the opposite effects. | PMID:30500980 | Journal of cellular biochemistry |
| 2019 | Medium | GLI1 directly binds the FOXS1 promoter and inhibits FOXS1 expression; miR-125a-5p represses FOXS1 at the translational level by binding the 3′UTR of FOXS1; NFKB1 indirectly inhibits FOXS1 via a motif on the promoter. The core FOXS1 promoter region was mapped to nucleotides -660 to +1. | PMID:30918291 | Scientific reports |
| 2021 | Medium | CD90low glioma-associated MSCs secrete IL-6, which increases FOXS1 expression in glioma cells; elevated FOXS1 activates EMT and promotes temozolomide resistance. | PMID:34256854 | Stem cell research & therapy |
| 2022 | Medium | FOXS1 upregulates CXCL8 transcription in colorectal cancer cells; CXCL8 knockdown blocks FOXS1-induced EMT and angiogenesis, establishing FOXS1→CXCL8 as a functional axis driving tumor progression. | PMID:35898871 | Frontiers in oncology |
| 2023 | Medium | FOXS1 binds GLI1 protein and inhibits its ubiquitination, thereby stabilizing GLI1 and activating Hedgehog signaling to promote prostate cancer cell growth and metastasis. | PMID:37890593 | Biochemical pharmacology |
| 2024 | Medium | FOXS1 in hepatic stellate cells (LX2) controls TGFβ responsiveness, protein translation, and proliferation pathways; CRISPR KO of FOXS1 attenuates over 400 TGFβ-regulated gene responses, shown by RNA-seq and PamGene kinase activity profiling. | PMID:38280429 | The Journal of biological chemistry |
| 2024 | Medium | FOXS1 directly interacts with HILPDA protein; this interaction activates the FAK/PI3K/AKT pathway and promotes EMT in prostate cancer cells. | PMID:38780613 | FASEB journal |
| 2024 | Medium | ADSC-derived extracellular vesicles reduce FOXS1 expression in TGF-β1-treated renal tubular cells; FOXS1 overexpression promotes fibrosis and EMT via Wnt/β-catenin pathway activation, while FOXS1 knockdown reduces fibrosis. | PMID:39709913 | International immunopharmacology |
| 2025 | Medium | FOXS1 is a transcriptional target of TGF-β1 in adipocyte stem cells; FOXS1 potentiates TGF-β1-induced myofibroblast gene expression (Acta2, Col1a1, Fn1, Il11) and suppresses adipogenic gene programs (Pparg, Stat5a, Fabp4, Adipoq); loss of FOXS1 improves adipogenic permissiveness even under TGF-β1 stimulation. | PMID:40774386 | The Journal of biological chemistry |
| 2025 | High | FOXS1 interacts with TGFBI protein (Co-IP) and promotes its degradation via the autophagy-lysosome pathway (not ubiquitin-proteasome); FOXS1 facilitates TGFBI interaction with LAMP2A, enabling chaperone-mediated autophagy-like translocation into lysosomes. FOXS1 also regulates AKT phosphorylation and FOXO3a nuclear translocation to promote transcription of autophagy-related genes, suppressing colorectal cancer cell growth. | PMID:39864590 | Journal of advanced research |
| 2025 | High | FOXS1 directly binds the BSCL2 promoter (ChIP-seq) and inhibits BSCL2 expression, which in turn suppresses ABCA1 and ABCG1 via the PPARγ/LXRα axis, causing intracellular cholesterol accumulation in valvular interstitial cells; accumulated cholesterol activates the NLRP3 inflammasome and promotes osteogenic differentiation. Foxs1 knockout in Apoe−/− HFD-fed mice markedly reduces aortic valve calcification. | PMID:40990096 | Cardiovascular research |
| 2026 | Medium | FOXS1 promotes hepatic stellate cell activation by enhancing TGF-β1/Smad2/3 signaling in a positive feedback loop; miR-212-5p directly targets FOXS1 mRNA and suppresses fibrogenesis, but FTO-mediated m6A demethylation of pri-miR-212 inhibits miR-212-5p maturation, thereby maintaining elevated FOXS1 expression. FTO knockdown promotes miR-212-5p processing, downregulates FOXS1, and disrupts the TGF-β1/Smad loop. | PMID:42246553 | Hepatology research |

## Citations

- PMID:15964817
- PMID:17309606
- PMID:18288644
- PMID:28199372
- PMID:30500980
- PMID:30918291
- PMID:34256854
- PMID:35898871
- PMID:37890593
- PMID:38280429
- PMID:38780613
- PMID:39709913
- PMID:39864590
- PMID:40774386
- PMID:40990096
- PMID:42246553
