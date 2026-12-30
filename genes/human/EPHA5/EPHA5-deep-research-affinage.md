---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/EPHA5
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: P54756
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 24
citation_count: 24
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for EPHA5 (human)

## Current model (mechanistic narrative)

EPHA5 is a receptor tyrosine kinase of the ephrin-A signaling system that translates contact-mediated ligand engagement into forward signals governing axon guidance, synapse formation, and a broad range of cell-adhesion and proliferative responses [PMID:7876076, PMID:20824214]. Its ligand-binding domain adopts a pre-organized open ephrin-binding pocket with fast loop dynamics but no slow conformational exchange, a feature that restricts the receptor to ephrin-A ligands and distinguishes it from EphA4 [PMID:24086308]. Ligand binding (ELF-1/ephrin-A, ephrin-A5) induces receptor autophosphorylation and forward signaling [PMID:7876076]. In the nervous system, EPHA5 and its ephrin-A ligands are arranged in complementary gradients that drive topographic axon guidance through selective repulsion of inappropriate neurites [PMID:9321686, PMID:10660883], while ephrin-A5 engagement during hippocampal development triggers a Ca²⁺/PKA/CaMKII/PI3K/CREB cascade that builds NMDA receptor–PSD-95 complexes and matures spines [PMID:20824214], and EPHA5 activation is recruited during hippocampal LTP [PMID:9698392]. Downstream effectors are context-dependent: CREB and RhoA in neurite outgrowth [PMID:33912567], Rac1/WAVE1 in hematopoietic progenitor adhesion and migration [PMID:27988259], and Erk1/2 in striatal cocaine responses [PMID:21628570]. In the ventromedial hypothalamus, EPHA5 activation amplifies counterregulatory hormone release during hypoglycemia in conjunction with glutamate/glutamine cycling [PMID:23274893, PMID:24222347]. EPHA5 also acts in the nucleus, where after irradiation it translocates and associates with activated ATM to support the G1/S checkpoint and DNA damage resolution [PMID:25623065]. In innate immunity, EPHA5 phosphorylates EPHB2 and Dectin-1 to drive Syk-dependent antifungal signaling, and its loss increases susceptibility to Candida albicans [PMID:40489568]. Its expression is controlled transcriptionally by KLF16 and c-Fos binding to its promoter and silenced by promoter CpG methylation [PMID:27402841, PMID:29330744], and post-translationally stabilized through PIAS2-mediated SUMOylation that opposes ubiquitin-driven degradation [PMID:37481078].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-112316 Neuronal System, R-HSA-73894 DNA Repair, R-HSA-168256 Immune System
- **partners:** EFNA5, EFNA1, ATM, EPHB2, CLEC7A, PIAS2, ELAVL1, TRAF2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1995 | High | The Cek7 (EphA5) ligand (ELF-1/ephrin-A) was cloned and shown to be functionally active, inducing autophosphorylation of the Cek7/EphA5 receptor protein tyrosine kinase. | PMID:7876076 | The Journal of biological chemistry |
| 1997 | Medium | EphA5 (Bsk) and its ligands (Elf-1, LERK3/Ehk1-L, AL-1/RAGS/LERK7) are expressed in complementary gradients in hippocampal neurons and their septal targets; the ligands selectively inhibit growth of topographically inappropriate medial hippocampal neurites while sustaining appropriate lateral neurite growth, placing EphA5 as a guidance receptor specifying hippocamposeptal topographic projection. | PMID:9321686 | Cell and tissue research |
| 1998 | High | Soluble EphA5-IgG (antagonist) impairs induction of LTP in hippocampal slices without affecting basal synaptic transmission; conversely, ephrin-A5-IgG (EphA5 agonist) induces a sustained potentiation of synaptic transmission that occludes subsequent LTP, demonstrating EphA5 activation is recruited during LTP. | PMID:9698392 | Molecular and cellular neurosciences |
| 1999 | Medium | Activation of EphA5 receptor using ephrin-A1 recombinant fusion protein results in time-dependent tyrosine phosphorylation of EphA5 in glioblastoma U-118 MG cells, but does not promote cell proliferation. | PMID:10064801 | Brain research |
| 2000 | Medium | EphA5 expressed on mitral cells and its ligands on olfactory neurons; blocking EphA5-ligand interactions with anti-EphA5 antibodies or recombinant EphA5 protein in explant cultures reduced neurite outgrowth, suggesting intrafascicular axon repulsion limits adhesion and promotes axon growth. | PMID:10660883 | The Journal of comparative neurology |
| 2010 | High | Ephrin-A5 interaction with EphA5 during early hippocampal development induces synaptogenesis: specifically, it drives expression of NMDA receptor-PSD-95 complexes and spine morphological maturation via voltage-sensitive calcium channel Ca2+ fluxes that activate PKA, CaMKII, and PI3 kinase, leading to CREB phosphorylation and a synaptogenic gene expression program. EphA5 functional knockout mice at P6 showed no NMDA receptor currents upon stimulation. | PMID:20824214 | PloS one |
| 2013 | High | The crystal structure of the EphA5 ligand-binding domain (LBD) was determined by X-ray crystallography and validated by NMR and MD simulations; the unbound EphA5 LBD adopts an open ephrin-binding pocket with helical conformation over the J-K loop resembling ephrin-bound states of other Eph receptors. NMR H/D exchange and MD simulations revealed rapid picosecond-nanosecond conformational dynamics over loops but no global microsecond-millisecond exchanges, contrasting with EphA4 LBD dynamics and explaining EphA5's restriction to ephrin-A binding. | PMID:24086308 | PloS one |
| 2012 | High | EphA5 receptors in the ventromedial hypothalamus (VMH) regulate counterregulatory hormone release during hypoglycemia: VMH microinjection of ephrin-A5-Fc (EphA5 agonist) or AAV-mediated ephrin-A5 overexpression increased counterregulatory responses and transiently elevated local glutamate, while ephrin-A5 knockdown reduced responses and suppressed VMH glutamine concentrations. | PMID:23274893 | Diabetes |
| 2013 | Medium | Recurrent hypoglycemia reduces ephrin-A5 (but not EphA5 receptor) expression in the VMH, increases synaptic connections, and reduces astroglial synaptic coverage; targeted VMH activation of EphA5 receptors by ephrin-A5-Fc restored counterregulatory responses and increased glucagon release by 150% in rats with recurrent hypoglycemia. | PMID:24222347 | Diabetes |
| 2015 | High | EphA5 is specifically overexpressed in lung cancer and upon irradiation is transported into the nucleus where it interacts with activated ATM at sites of DNA repair; EphA5-deficient lung cancer cells display defective G1/S checkpoint, inability to resolve DNA damage, and increased radiosensitivity. | PMID:25623065 | The Journal of biological chemistry |
| 2011 | Medium | EphA5 was identified as a direct target of miR-34a during chondrogenesis; miR-34a downregulates EphA5 expression, and upregulation of EphA5 overcomes miR-34a inhibition of chondroblast migration and precartilage condensation. | PMID:22079638 | Biochemical and biophysical research communications |
| 2016 | Medium | EphA5 forward signaling in human hematopoietic stem and progenitor cells (HSPCs), stimulated by soluble ephrin-A5-Fc, promotes colony formation, adhesion, and migration via activation of Rac1 and its downstream target WAVE1; functional blocking peptides against EphA5 inhibit HSPC adhesion and migration. | PMID:27988259 | Experimental hematology |
| 2016 | High | KLF16 transcription factor binds directly to a KLF site near the EphA5 transcription start site (confirmed by ChIP and EMSA) and transactivates EphA5 expression; methylation of only 6 of 98 CpG dinucleotides within the EphA5 promoter blocks KLF16-mediated transactivation while enabling transactivation by KLF2 and KLF15. KLF16 overexpression inhibits RGC neurite outgrowth and enhances growth cone collapse in response to ephrin-A5. | PMID:27402841 | The Journal of biological chemistry |
| 2011 | High | The ephrin-A5–EphA4/EphA5 system in the substantia nigra pars reticulata (SNr) is upregulated specifically in the direct pathway during cocaine responses; immunoadhesin-mediated activation of EphA4 and EphA5 in the SNr suppressed the adaptive response to repeated cocaine; cocaine stimulated phosphorylation of Erk1/2 in ephrin-A5-expressing SNr cells in a direct pathway-dependent manner. | PMID:21628570 | Proceedings of the National Academy of Sciences of the United States of America |
| 2013 | Medium | EphA5 expressed on bone marrow stromal cells (BMSCs) is upregulated with repeated passaging and acts as an inhibitory factor for osteogenesis; siRNA knockdown of EphA5 in long-term passaged BMSCs increased ALP mRNA expression, and co-culture assays showed inhibitory signals require cell-cell contact. | PMID:24029132 | Bone |
| 2016 | Medium | Forced expression of EphA5 in human BMSCs diminishes osteoblast phenotypic marker expression; dexamethasone treatment downregulates EphA5 and promotes osteoblast marker expression; EphA5 promoter is largely unmethylated in hBMSCs but histone deacetylation partially suppresses EphA5 in early-passage cultures. | PMID:27057165 | Stem cells international |
| 2019 | Medium | EPHA5 deficiency (CRISPR knockout) in HER2-positive breast cancer cells increases cancer stem cell-like properties (elevated NANOG, CD133+, CD44+/CD24-/low phenotype, mammosphere formation) and activates Notch1 and PTEN/AKT signaling, leading to trastuzumab resistance in xenografts. | PMID:30620624 | FASEB journal |
| 2020 | Medium | EphA5 knockdown in esophageal squamous cell carcinoma cells enhances invasion and migration via epithelial-mesenchymal transition, associated with elevated β-catenin and p-GSK-3βSer9 protein levels, indicating activation of the Wnt/β-catenin pathway. | PMID:31956298 | Cancer cell international |
| 2020 | Low | EphA5 silencing in ESCC cells increases radiosensitivity through impaired ATM-dependent pathway: EphA5 knockdown after ionizing radiation results in defective G1/S checkpoint, impaired γ-H2AX foci formation, reduced ATM activation, and downstream reduction in p-Chk2, p-p53, and p21. | PMID:33061640 | Cancer management and research |
| 2021 | Medium | EphA5 signaling is required for neurite outgrowth; RF-EMF exposure inhibits EPHA5 expression and impairs neurite outgrowth, which is rescued by enhancing EPHA5 signaling; CREB and RhoA were identified as critical downstream factors of EPHA5 signaling mediating neurite outgrowth. | PMID:33912567 | Frontiers in cell and developmental biology |
| 2023 | Medium | IL-17 signaling through TRAF2 as a scaffold recruits PIAS2 (SUMO E3 ligase) and ELAVL1 (RNA-binding protein) to induce EPHA5 expression in melanoma: ELAVL1 binds AU-rich elements in the 3'-UTR of EPHA5 mRNA to enhance its stability, and PIAS2 induces EPHA5 SUMOylation which suppresses its ubiquitination and degradation; EPHA5 knockdown suppresses IL-17A-induced melanoma proliferation and invasion. | PMID:37481078 | Biochimica et biophysica acta. Molecular cell research |
| 2025 | High | EPHA5 phosphorylates EPHB2 and Dectin-1 after fungal infection, facilitating recruitment and activation of Syk and subsequent activation of downstream antifungal signaling pathways; EphA5-deficient mice show increased susceptibility to Candida albicans infection with increased fungal burdens and impaired immune cell recruitment. | PMID:40489568 | PLoS pathogens |
| 2025 | Medium | EPHA5 promotes proliferation and inhibits apoptosis in follicular thyroid carcinoma via activation of the STAT3 signaling pathway; STAT3 inhibitor (SH-4-54) reduces the effects of EPHA5 on proliferation and apoptosis. | PMID:40263257 | Oncogenesis |
| 2018 | Medium | c-Fos transcription factor directly binds to the EphA5 promoter at three binding sites (confirmed by ChIP and luciferase assay) and positively regulates EphA5 expression; c-Fos overexpression upregulates EphA5 in hippocampal neurons of congenital hypothyroid rats. | PMID:29330744 | Journal of molecular histology |

## Citations

- PMID:10064801
- PMID:10660883
- PMID:20824214
- PMID:21628570
- PMID:22079638
- PMID:23274893
- PMID:24029132
- PMID:24086308
- PMID:24222347
- PMID:25623065
- PMID:27057165
- PMID:27402841
- PMID:27988259
- PMID:29330744
- PMID:30620624
- PMID:31956298
- PMID:33061640
- PMID:33912567
- PMID:37481078
- PMID:40263257
- PMID:40489568
- PMID:7876076
- PMID:9321686
- PMID:9698392
