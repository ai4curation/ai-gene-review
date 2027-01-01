---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/UNC13D
affinage_run_date: 2026-06-10T10:51:56
uniprot_accession: Q70J99
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 35
citation_count: 35
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for UNC13D (human)

## Current model (mechanistic narrative)

Munc13-4 (UNC13D) is a Ca2+-dependent vesicle tethering and priming factor that drives SNARE-mediated membrane fusion in regulated secretory and endolysosomal pathways across hematopoietic and non-hematopoietic cells [PMID:14622600, PMID:22508512]. It is essential for the priming step of cytolytic granule secretion in cytotoxic lymphocytes that precedes membrane fusion, and loss-of-function mutations in UNC13D cause familial hemophagocytic lymphohistiocytosis type 3 (FHL3) [PMID:14622600]. Munc13-4 senses Ca2+ through its tandem C2A and C2B domains: C2A supports Ca2+-stimulated SNARE binding while C2B drives Ca2+-dependent membrane binding, and together these domains enable Munc13-4 to promote Ca2+-triggered SNARE complex formation and SNARE-dependent liposome fusion [PMID:22508512, PMID:29884704]. As a monomeric prolate ellipsoid able to bridge two membranes, it acts as a Ca2+-dependent tether that corrals motile secretory vesicles beneath the plasma membrane and clusters acidic-phospholipid membranes [PMID:26637270, PMID:21693760]. Recruitment to target organelles occurs through direct binding to GTP-loaded Rab27a/Rab27b via a non-canonical N-terminal Rab27-binding motif, and through Rab11, linking Munc13-4 to dense-core granules, secretory lysosomes, and recycling endosomes [PMID:14699162, PMID:21693760, PMID:26637356]. Beyond exocytosis, Munc13-4 binds the endosomal SNARE syntaxin 7 (and VAMP8) to govern late endosomal maturation and endosomal TLR signaling, a function pharmacologically validated as required for endosomal TLR3/7/9 responses [PMID:26680738, PMID:41942734]. This broad fusion-machinery role underlies its requirement in cytotoxic lymphocyte killing, platelet dense/alpha-granule release and hemostasis, neutrophil granule exocytosis and phagosomal maturation, mast cell degranulation, Weibel-Palade body exocytosis, and tumor-associated exosomal PD-L1 secretion [PMID:20435885, PMID:23115246, PMID:28450451, PMID:41083534].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140299 molecular sensor activity, GO:0008289 lipid binding, GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005829 cytosol, GO:0005886 plasma membrane, GO:0005768 endosome, GO:0005764 lysosome, GO:0031410 cytoplasmic vesicle, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-168256 Immune System, R-HSA-109582 Hemostasis, R-HSA-9612973 Autophagy, R-HSA-9609507 Protein localization
- **partners:** RAB27A, RAB27B, RAB11A, STX7, VAMP8, DOC2A, STING1, PTK2
- **complexes:** Munc13-4-Rab27a complex, Rab27-Munc13-4-Rab37 ternary complex, Munc13-4-PD-L1-HRS complex, RAB11-UNC13D-FAK complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | High | Munc13-4 (hMunc13-4) is essential for the priming step of cytolytic granule secretion preceding vesicle membrane fusion in cytotoxic T lymphocytes. Mutations in UNC13D cause FHL3. Deficiency results in defective cytolytic granule exocytosis despite normal polarization and docking of granules to the plasma membrane. Expressed tagged hMunc13-4 localizes with cytotoxic granules at the immunological synapse. | PMID:14622600 | Cell |
| 2003 | High | Munc13-4 is a GTP-Rab27A- and Rab27B-binding protein in platelets. Recombinant Munc13-4 directly binds GTP-Rab27A and Rab27B in vitro but not other GTPases, and enhances dense core granule secretion in a permeabilized platelet assay. Inhibition of secretion by unprenylated Rab27A was rescued by addition of Munc13-4, demonstrating that Munc13-4 mediates the effector function of GTP-Rab27. | PMID:14699162 | The Journal of biological chemistry |
| 2006 | Medium | Missense mutation Leu403Pro in hMunc13-4 prevents formation of a stable hMunc13-4/Rab27a complex in vitro, demonstrating that specific residues in Munc13-4 are required for Rab27a interaction. | PMID:16278825 | Human mutation |
| 2008 | Medium | In human neutrophils, Munc13-4 is mainly cytosolic at rest and is rapidly recruited to membranes following fMLF stimulation in a Ca2+-dependent manner. A pool of Munc13-4 associated with secondary and tertiary granules is relocalized to the plasma membrane after fMLF stimulation. C2 domains of Munc13-4 bind phospholipid vesicles in a Ca2+-independent manner. Knockdown of Munc13-4 decreases tertiary granule exocytosis; overexpression enhances MMP-9 secretion. | PMID:18453599 | Journal of immunology |
| 2008 | High | Doc2alpha co-localizes with Munc13-4 on secretory lysosomes in mast cells and interacts with Munc13-4 through two regions: the N-terminus (containing the Munc13-1-interacting domain) and the C-terminus (C2B domain). This Doc2alpha–Munc13-4 complex regulates Ca2+-dependent secretory lysosome exocytosis; mutations in either binding region or Doc2alpha knockdown impair exocytosis, rescued by Munc13-4 coexpression. | PMID:18354201 | Journal of immunology |
| 2008 | High | Munc13-4 regulates exocytosis of multiple neutrophil granule subsets (gelatinase/tertiary granules). Munc13-4 localizes at secretory organelles in neutrophils. Using Munc13-4-deficient (Jinx) mouse neutrophils, Munc13-4 was shown to be required for exocytosis of various secretory organelles, though CD11b mobilization was not affected. | PMID:18939952 | Traffic |
| 2009 | Medium | Munc13-4 and Rab27a are recruited to lytic granules in a stimulus-dependent manner in NK cells, but different receptor signals preferentially recruit Rab27a vs. Munc13-4: NKG2D and LFA-1 engagement induced Rab27a but not Munc13-4 colocalization with perforin, while CD16 (ADCC receptor) engagement induced Munc13-4 but not Rab27a colocalization. Colocalization of Munc13-4 with perforin was Rab27a-dependent. | PMID:19704116 | Blood |
| 2010 | High | Munc13-4 is a limiting factor in platelet secretion and hemostasis. Unc13d(Jinx) platelets lack Munc13-4 and show complete ablation of dense granule release and severe impairment of alpha-granule and lysosome secretion, reduced aggregation, and prolonged tail-bleeding times. The secretion defect is not due to altered SNARE expression or granule biogenesis. Recombinant Munc13-4 added to permeabilized Unc13d(Jinx) platelets rescues secretion. Munc13-4 levels directly correlate with extent of granule release. | PMID:20435885 | Blood |
| 2011 | High | The Munc13-4–Rab27a complex is specifically required for tethering secretory lysosomes at the plasma membrane during degranulation. A non-canonical Rab27a-binding motif in the N-terminus of Munc13-4 was identified; point mutants impairing Rab27a binding fail to rescue degranulation in FHL3 patient CTLs and mast cells silenced for Munc13-4. TIRF microscopy revealed that the complex corrals motile secretory lysosomes beneath the plasma membrane; loss of Rab27a binding abolishes this tethering/docking function while not affecting secretory lysosome maturation. | PMID:21693760 | Blood |
| 2012 | High | Munc13-4 binds Ca2+ through its C2A and C2B domains and reconstitutes Ca2+-dependent granule exocytosis in permeable cells (platelets, mast, and neuroendocrine cells) dependent on putative Ca2+-binding residues in both C2A and C2B. Munc13-4 exhibits Ca2+-stimulated SNARE interactions dependent on C2A, and Ca2+-dependent membrane binding dependent on C2B. Munc13-4 stimulates SNARE-dependent liposome fusion in a Ca2+- and C2 domain-dependent manner. Munc13-4 is the first priming factor shown to promote Ca2+-dependent SNARE complex formation and SNARE-mediated liposome fusion. | PMID:22508512 | The Journal of cell biology |
| 2012 | High | MUNC13-4 is essential for phagosomal maturation and bacterial killing in neutrophils. MUNC13-4-deficient (KO) mouse neutrophils show impaired p22phox-expressing granule trafficking to the plasma membrane, defective extracellular and intracellular ROS production, impaired delivery of azurophilic granules and multivesicular bodies to the phagosome, and markedly impaired intracellular killing of P. aeruginosa. This phagosomal maturation function is RAB27A-independent. | PMID:23115246 | The Journal of biological chemistry |
| 2012 | Medium | PIP2 regulates Munc13-4 compartmentalization in NK cells. Granule secretion triggering induces transient Munc13-4 raft recruitment followed by AP-2/clathrin-dependent internalization. PIP5K-gamma silencing impairs granule secretion with increased raft-associated Munc13-4 due to defective AP-2 recruitment, impairing Munc13-4 reinternalization. This Munc13-4 endocytic recycling is required to maintain an intracellular pool necessary for serial NK cell killing. | PMID:22271450 | Blood |
| 2013 | Medium | In mast cells, Rab27b (not Rab27a) acts as a positive regulator of degranulation through its effector Munc13-4. Munc13-4-deficient (Jinx) BMMCs phenocopy Rab27b KO and Rab27a/b double-KO secretory impairment, consistent with Munc13-4 acting downstream of Rab27b in granule exocytosis. | PMID:23281710 | The FEBS journal |
| 2014 | High | Transcription of UNC13D in cytotoxic lymphocytes is regulated by an intronic enhancer/alternative promoter in intron 1. The FHL3-associated mutation c.118-308C>T disrupts binding of the ETS family transcription factor ELF1 to this conserved intronic sequence, impairing STAT4 and BRG1 (chromatin remodeling complex) recruitment, reducing active histone modifications and diminishing Munc13-4 expression. TCR engagement facilitates STAT4-dependent Munc13-4 expression in naive CD8+ T cells. | PMID:24842371 | The Journal of experimental medicine |
| 2014 | Medium | Rab27a mutations at residues R141, Y159, and S163 selectively disrupt Rab27a interaction with Munc13-4 without impairing Rab27a–melanophilin interaction, identifying a critical binding site for Munc13-4 on Rab27a. | PMID:25312756 | The Journal of allergy and clinical immunology |
| 2015 | High | Munc13-4 binds Rab11a (but not dominant-negative Rab11a) and regulates trafficking and docking of Rab11-positive vesicles at the plasma membrane in neutrophils. A Ca2+-binding-deficient Munc13-4 mutant significantly impairs Rab11 trafficking. Munc13-4-deficient neutrophils show normal endocytosis but impaired Rab11-vesicle trafficking, up-regulation, and retention at the plasma membrane, correlating with deficient NADPH oxidase activation. | PMID:26637356 | The Journal of biological chemistry |
| 2015 | High | Munc13-4 acts as a Ca2+-dependent tether during platelet secretion. Ca2+-dependent enhancement of SNARE-dependent proteoliposome fusion requires both C2 domains of Munc13-4 and the Ca2+-coordinating aspartate residues of C2B specifically. Munc13-4 clusters PS-containing liposomes in response to Ca2+. Analytical ultracentrifugation shows Munc13-4 is a monomeric prolate ellipsoid with dimensions compatible with bridging two fusing membranes. Dense granules are highly mobile in Munc13-4-null platelets at rest and during stimulation with no stimulation-dependent release, indicating Munc13-4 plays a vesicle-stabilizing/tethering role. | PMID:26637270 | The Biochemical journal |
| 2015 | High | Munc13-4 interacts with syntaxin 7 (STX7) and VAMP8, with Ca2+ significantly increasing Munc13-4–STX7 binding. A STX7-binding-deficient Munc13-4 mutant fails to rescue late endosomal maturation defects in Munc13-4-deficient cells. Munc13-4 regulates late endosomal maturation: its deficiency causes enlarged late endosomes and decreased degradative capacity. Munc13-4-KO neutrophils show impaired TLR9-dependent signaling and CD11b up-regulation. | PMID:26680738 | Molecular biology of the cell |
| 2016 | Medium | Rab37, a small GTPase present on mast cell secretory granules, binds Munc13-4 in a GTP-independent manner and forms a Rab27–Munc13-4–Rab37 ternary complex. Rab37 negatively regulates mast cell degranulation; Rab37 knockdown causes hypersecretion that is suppressed by co-knockdown of Rab27a/b or Munc13-4, indicating Rab37 acts through the Rab27–Munc13-4 system. | PMID:26931073 | Scientific reports |
| 2017 | High | Munc13-4 functions as a tethering/priming factor and Ca2+ sensor for both heterotypic secretory granule (SG)–plasma membrane and homotypic SG–SG fusion in mast cells. Ca2+ stimulation generates large Munc13-4+/Rab7+/Rab11+ endosomal vacuoles through homotypic SG fusion, dependent on Ca2+ binding to Munc13-4. Munc13-4 promotes Ca2+-stimulated fusion of VAMP8-containing liposomes with both exocytic and endosomal Q-SNARE liposomes, and directly interacts with late endosomal SNARE complexes. Vacuoles are exocytic and mediate secretion. | PMID:28100639 | Molecular biology of the cell |
| 2017 | Medium | Munc13-4 is a Weibel-Palade body (WPB) tethering factor in endothelial cells. Munc13-4 is present on WPBs and its secretagogue-evoked recruitment to WPBs is increased at sites of WPB–plasma membrane contact. Munc13-4 promotes histamine-evoked WPB exocytosis. The S100A10 subunit of the annexin A2–S100A10 complex is a novel Munc13-4 interactor that participates in recruiting Munc13-4 to WPB fusion sites. | PMID:28450451 | Molecular biology of the cell |
| 2018 | High | Munc13-4 regulates a Ca2+-stimulated exosome release pathway in cancer cells. Munc13-4 knockdown eliminates Ca2+-triggered CD63+/CD9+/ALIX+ exosome release; Ca2+-binding-deficient Munc13-4 mutants fail to restore this release. Munc13-4 depletion reduces the size of CD63+ multivesicular bodies (MVBs) in breast carcinoma cells. Munc13-4 uses a Rab11-dependent trafficking pathway to generate MVBs competent for exosome release. Munc13-4 depletion reduces MT1-MMP trafficking to MVBs and extracellular matrix degradation. | PMID:29930202 | The Journal of cell biology |
| 2018 | High | Both C2 domains of Munc13-4 are critical Ca2+ sensors for NK cell degranulation and cytotoxicity. Point mutations in aspartate residues in either C2A or C2B diminish exocytosis, alter Ca2+ sensitivity of fusion pore opening, and impair NK cell cytotoxicity against malignant cells. TIRF microscopy showed these mutations alter Ca2+ dependence and frequency of single-granule fusion events. | PMID:29884704 | Journal of immunology |
| 2018 | High | Platelet-specific deletion of Munc13-4 ablates dense granule release and indirectly impairs alpha-granule exocytosis (Munc13-2 has no exocytic role in platelets even in absence of Munc13-4). Munc13-4 acts as a rate-limiting factor in thrombus formation in vitro and in vivo. Munc13-4 expression in platelets dose-dependently regulates venous bleeding time and arterial thrombosis. Platelet-specific Munc13-4 KO reduces airway hyper-responsiveness and eosinophilic inflammation in allergic model. | PMID:29674495 | Haematologica |
| 2018 | Medium | An intronic UNC13D variant (c.117+143A>G) disrupts NF-κB binding to a functional transcriptional enhancer in intron 1, reducing UNC13D transcript levels in patient PBMCs and impairing NK cell degranulation. This was demonstrated by EMSA showing disrupted NF-κB binding and in vitro transcriptional enhancer assay showing reduced activity. | PMID:29409136 | Arthritis & rheumatology |
| 2019 | Medium | UNC13D-deficient cells show impaired endosomal trafficking, defective endocytic flux, and increased autophagic flux. The defective endosomal phenotype is rescued by UNC13D but not by its STX7-binding-deficient mutant. The increased autophagy in UNC13D-deficient cells is driven at least in part by TFEB-mediated upregulation of autophagic and lysosomal genes including Atg9b; TFEB knockdown reduces Atg9b and autophagy. UNC13D upregulation corrects endolysosomal trafficking and reduces autophagosome accumulation in a cystinosis cell model. | PMID:30892133 | Autophagy |
| 2020 | Medium | UNC13D encodes two isoforms with distinct N-termini driven by an alternative promoter/TSS in intron 1. The alternative (lymphocyte/platelet-predominant) isoform has a unique N-terminus but does not differ from the conventional isoform in Munc13-4 localization, trafficking to the immunological synapse, or ability to restore exocytosis in FHL3 patient T cells. Both isoforms equivalently rescue degranulation. | PMID:32582217 | Frontiers in immunology |
| 2022 | Medium | UNC13D co-localizes with STING on the endoplasmic reticulum and inhibits STING oligomerization. Knockdown or knockout of UNC13D promotes IFN-β production in response to DNA viruses (but not RNA viruses) and increases basal proinflammatory cytokine levels, effects abolished by a STING inhibitor. The domains on both UNC13D and STING mediating their interaction were mapped. | PMID:36125406 | EMBO reports |
| 2024 | Medium | UNC13D regulates pancreatic cancer cell migration by coupling exocytosis of recycling endosomes with focal adhesion turnover through the RAB11–UNC13D–FAK axis. UNC13D directly interacts with the FERM domain of FAK and regulates FAK phosphorylation in a calcium-dependent manner. Immunoprecipitation confirmed the RAB11–UNC13D–FAK complex in endosomes during integrin recycling. | PMID:39210440 | Journal of translational medicine |
| 2025 | High | Munc13-4 collaborates with HRS, Rab27, and SNAREs to facilitate PD-L1 sorting and secretion via exosomes in tumor cells, mediating immune evasion. PD-L1 sorting relies on a ternary Munc13-4–PD-L1–HRS complex regulated by IFNγ signaling. Cryo-EM analysis of the Munc13-4–Rab27a complex provided structural insights into exosome secretion. A designed peptide disrupting the Munc13-4–PD-L1 interaction inhibits PD-L1 exosomal sorting and enhances anti-tumor immunity. | PMID:41083534 | Nature communications |
| 2025 | Medium | Munc13-4 is a central regulator of crinophagy (secretory granule–lysosome fusion) in mammalian endocrine cells. siRNA screening identified Munc13-4 as required for SG-lysosome merge along with Rab27A, VAMP2, PLEKHM1, HOPS subunits, and SNAREs STX7, STX8, VTI1B. SG-lysosome fusion is regulated by local or global calcium through binding and activation of Munc13-4. | PMID:40951263 | Research square (preprint) |
| 2026 | High | Small-molecule ENDOtollins (ENDOs) that inhibit the Munc13-4–STX7 interaction reduce endolysosomal flux, impair endosomal TLR3/7/9 signaling in dendritic cells and ERK signaling in neutrophils in response to endosomal (but not plasma membrane) TLR ligands, and reduce CpG-induced systemic inflammation in vivo. This establishes the Munc13-4–STX7 interaction as mechanistically required for endosomal TLR signaling. | PMID:41942734 | Nature chemical biology |
| 2011 | Medium | A C-terminal C2B domain truncation mutation in Munc13-4 (p.Arg899X; Munc13-4(1-899)) correctly targets to CD63+ secretory lysosomes but shows reduced stability, uncoupled dynamic turnover on granule membrane, and fails to rescue degranulation in cells with silenced endogenous Munc13-4. This demonstrates that the C-terminal C2B domain is essential for Munc13-4 function. | PMID:21755595 | Pediatric blood & cancer |
| 2018 | Low | In airway epithelial cells, Munc13-4 (but not Munc13-2) is specifically recruited to the plasma membrane and increases its interaction with syntaxin 2 in response to human neutrophil elastase (hNE) stimulation. Munc13-4 siRNA knockdown reduces hNE-stimulated MUC5AC secretion while increasing intracellular MUC5AC retention, indicating Munc13-4 mediates hNE-stimulated airway mucin hypersecretion via syntaxin 2. | PMID:29767240 | Molecular medicine reports |
| 2020 | Medium | Munc13-4 is required for TNF production (not just secretion) in activated RBL-2H3 mast cells. Munc13-4 KO cells show absent antigen/IgE-induced TNF production, restored by Munc13-4 re-expression. A TNF receptor antagonist blocks TNF production without inhibiting release, revealing a TNF autocrine feed-back loop that requires Munc13-4. | PMID:31897916 | Inflammation |

## Citations

- PMID:14622600
- PMID:14699162
- PMID:16278825
- PMID:18354201
- PMID:18453599
- PMID:18939952
- PMID:19704116
- PMID:20435885
- PMID:21693760
- PMID:21755595
- PMID:22271450
- PMID:22508512
- PMID:23115246
- PMID:23281710
- PMID:24842371
- PMID:25312756
- PMID:26637270
- PMID:26637356
- PMID:26680738
- PMID:26931073
- PMID:28100639
- PMID:28450451
- PMID:29409136
- PMID:29674495
- PMID:29767240
- PMID:29884704
- PMID:29930202
- PMID:30892133
- PMID:31897916
- PMID:32582217
- PMID:36125406
- PMID:39210440
- PMID:40951263
- PMID:41083534
- PMID:41942734
