---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TRRAP
affinage_run_date: 2026-06-10T10:51:56
uniprot_accession: Q9Y4A5
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 41
citation_count: 41
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TRRAP (human)

## Current model (mechanistic narrative)

TRRAP is a catalytically inactive PIKK-family pseudokinase that serves as the largest structural scaffold subunit of multiple histone acetyltransferase complexes—including SAGA/STAGA, TIP60/NuA4, and PCAF—where its ATM-related domain is required for assembly of a functional HAT complex rather than for any kinase activity [PMID:11445536, PMID:31769470]. Acting as a transcriptional adaptor, TRRAP couples sequence-specific transcription factors to chromatin acetylation: it was discovered as a direct partner of the c-Myc N-terminus and E2F-1 transactivation domain whose loss blocks oncogenic transformation [PMID:9708738], and it recruits HAT activity (catalyzed by GCN5) to Myc and E2F to drive promoter histone acetylation and gene activation [PMID:10611234, PMID:11418595, PMID:12660246]. Through this adaptor logic TRRAP services a broad network of activators—c-Myc/N-Myc, E2F, p53, BRCA1, NPAT, HSF1, SP1, and nuclear receptors LXR/FXR—delivering TIP60- or GCN5-dependent acetylation to their target genes including TERT, mdm2, histone genes, Pol III tRNA/5S genes, and HSP72 [PMID:12077335, PMID:12138177, PMID:16260778, PMID:17848523, PMID:17967892, PMID:35906200, PMID:15649435]. The MYC interaction is mediated by the MB2/acidic-patch region within the intrinsically disordered MYC transactivation domain [PMID:24705139, PMID:31790487]. TRRAP is genetically essential: null mice die at peri-implantation from blocked blastocyst proliferation, and TRRAP loss causes mitotic checkpoint failure, chromosome missegregation, and aberrant mitotic exit, in part through defective TRRAP-dependent transcription of Mad1 and Mad2 [PMID:11544477, PMID:15549134]. Beyond transcription, TRRAP and TIP60 are recruited to DNA double-strand breaks to drive histone H4 hyperacetylation and chromatin relaxation required for homologous recombination, and TRRAP stably associates with the MRN complex to support non-homologous end joining [PMID:16341205, PMID:16382133]. TRRAP also controls stem cell and progenitor fate—maintaining ESC pluripotency, restraining premature differentiation of neural progenitors via E2F target genes, and supporting neuronal survival through SP1-driven programs [PMID:23362228, PMID:24792116, PMID:33594975]. Its abundance is itself regulated, being targeted for APC/C (Cdc20/Cdh1)-mediated degradation before mitosis and stabilized by the deubiquitinases USP7/HAUSP and USP9X [PMID:23318449, PMID:25205925, PMID:39073416].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0140110 transcription regulator activity, GO:0042393 histone binding
- **localization:** GO:0005634 nucleus, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-4839726 Chromatin organization, R-HSA-1640170 Cell Cycle, R-HSA-73894 DNA Repair, R-HSA-1266738 Developmental Biology
- **partners:** MYC, GCN5, KAT5, E2F1, TP53, NPAT, USP7
- **complexes:** SAGA/STAGA, TIP60/NuA4 HAT complex, PCAF complex, MRN (MRE11-RAD50-NBS1) complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | TRRAP (434 kDa) was identified as a novel protein with homology to the ATM/PI3-kinase family that directly interacts with the c-Myc N-terminus and the E2F-1 transactivation domain; expression of transdominant TRRAP mutants or antisense RNA blocks c-Myc- and E1A-mediated oncogenic transformation. | PMID:9708738 | Cell |
| 2000 | High | TRRAP recruits histone acetyltransferase activity (catalyzed by hGCN5) to c-Myc, providing a mechanism for Myc-dependent chromatin acetylation and transcriptional activation; this opposes Mad-family recruitment of histone deacetylases. | PMID:10611234 | Molecular and cellular biology |
| 2001 | High | The ATM-related domain of TRRAP (not its Myc-binding domain, which maps to a separable region) is required for assembly of a functional HAT complex; mutation of this domain inhibits Myc-mediated oncogenic transformation and the Myc-binding region independently inhibits cell growth when overexpressed. | PMID:11445536 | Genes & development |
| 2001 | High | Homozygous null mutation of Trrap in mice causes peri-implantation lethality due to blocked blastocyst proliferation; conditional loss causes aberrant mitotic exit, cytokinesis failure, endoreduplication, chromosome missegregation, disrupted spindles, and compromised Cdk1 activity, establishing TRRAP as essential for the mitotic checkpoint and normal cell cycle progression. | PMID:11544477 | Nature genetics |
| 2001 | High | E2F-1 and E2F-4 transactivation domains bind GCN5 and TRRAP in vivo; TRRAP/GCN5 co-expression stimulates E2F-mediated transactivation; E2F-4 with mutations in the transactivation domain shows correlated loss of TRRAP/GCN5 binding, HAT activity recruitment, and transcriptional activation. | PMID:11418595 | The Journal of biological chemistry |
| 2001 | High | Adenovirus E1A requires interaction with TRRAP for cellular transformation and immortalization; a domain of E1A (residues 12–54) mediates TRRAP binding, and overexpression of a competing TRRAP fragment blocks both E1A–TRRAP interaction and transformation; E1A(Δ26–35) that fails to bind TRRAP is defective in transformation. | PMID:11781841 | Oncogene |
| 2002 | High | TRRAP binding and recruitment of histone H3/H4 acetyltransferase activities by c-Myc or N-Myc are required for transactivation of the silent TERT gene and for oncogenic transformation, but are dispensable for partial induction of basally expressed genes and for rescuing growth of myc-null fibroblasts. | PMID:12077335 | Molecular and cellular biology |
| 2002 | High | p53 directly binds a TRRAP domain (previously shown as an activator docking site) in vitro; p53 recruits TRRAP to the mdm2 promoter in a p53-dependent manner (ChIP); TRRAP functionally cooperates with p53 to activate mdm2 transcription and this is followed by increased histone acetylation at the mdm2 promoter. | PMID:12138177 | Molecular and cellular biology |
| 2003 | High | c-Myc co-recruits TRRAP and GCN5 via direct physical interactions of its N-terminal activation/transformation domain with the human STAGA complex; TRRAP and GCN5 cooperate to enhance Myc-dependent transcription and this synergy requires both the SPT3/GCN5 interaction domain of TRRAP and the HAT activity of GCN5, establishing TRRAP as an adaptor within STAGA. | PMID:12660246 | The Journal of biological chemistry |
| 2003 | High | TRRAP is a component of the mammalian TRRAP/TIP60 HAT complex; MRGBP, TRCp120, DMAP1, MRG15, and MRGX were identified as previously unrecognized subunits of this complex by purification and mass spectrometry from HeLa nuclear extracts. | PMID:12963728 | The Journal of biological chemistry |
| 2003 | Medium | E1A binds GCN5 and TRRAP in vivo early during adenovirus infection and associates with significant HAT activity (partly attributable to GCN5); E1A distinctly binds TRRAP/GCN5, p300/CBP, and PCAF HAT complexes; E1A represses c-Myc- and E2F-1-directed transcription by sequestering GCN5 and/or TRRAP. | PMID:12743606 | Oncogene |
| 2004 | High | Loss of Trrap causes chromosome missegregation and mitotic checkpoint defects due to defective transcription of Mad1 and Mad2; Trrap-mediated H3 and H4 acetylation at Mad1/Mad2 gene promoters is required; Trrap associates with TIP60 and PCAF at these promoters in a cell cycle-dependent manner; ectopic Mad1/Mad2 expression fully restores the mitotic checkpoint in Trrap-deficient cells. | PMID:15549134 | The EMBO journal |
| 2005 | Medium | YL1 protein is a subunit of the mammalian TRRAP/TIP60 HAT complex, as well as a component of the SRCAP chromatin-remodeling complex, establishing a molecular link between TRRAP/TIP60 and SWR1-type chromatin remodeling. | PMID:15647280 | The Journal of biological chemistry |
| 2005 | High | Trrap and Tip60 bind to chromatin surrounding DNA double-strand break (DSB) sites in vivo; Trrap depletion impairs DNA-damage-induced histone H4 hyperacetylation and accumulation of repair molecules at DSBs, resulting in defective homologous recombination (HR) repair; chromatin relaxation counteracts the repair defect, indicating TRRAP acts by regulating chromatin accessibility at break sites. | PMID:16341205 | Nature cell biology |
| 2005 | Medium | BRCA1 C-terminal transactivation domain mutations found in breast cancer patients abolish physical interaction between BRCA1 and TRRAP and reduce hGCN5/TRRAP co-activation of BRCA1 transactivation; hGCN5 HAT activity is required for this co-regulatory complex function in both BRCA1-mediated gene regulation and DNA repair. | PMID:16260778 | The Journal of biological chemistry |
| 2005 | Medium | TRRAP contains two LXRα-interacting domains (C-terminal and central domains) identified by GST pulldown; antisense TRRAP expression abolishes ligand-induced LXRα and FXR transactivation and target gene expression in hepatic cells, establishing TRRAP as a coactivator of LXR and FXR nuclear receptor function. | PMID:15649435 | Biochemical and biophysical research communications |
| 2006 | High | TRRAP stably associates with the MRN (MRE11-RAD50-NBS1) complex, as determined by double immunopurification, mass spectrometry, and gel filtration; the TRRAP-MRN complex has no detectable HAT activity; TRRAP-depleted extracts show reduced NHEJ activity in vitro; siRNA knockdown of TRRAP in HeLa cells or TRRAP knockout in mouse ES cells impair DSB end-joining efficiency. | PMID:16382133 | Molecular and cellular biology |
| 2006 | Medium | Drosophila Nipped-A (TRRAP ortholog) is required for Notch and mastermind activity during wing development; Nipped-A and mastermind co-localize on polytene chromosomes; reducing Nipped-A decreases mastermind chromatin binding; SAGA component Ada2b and Tip60 subunit Domino are also required, placing Nipped-A in SAGA and Tip60 complexes for Notch target gene transcription. | PMID:16508010 | Molecular and cellular biology |
| 2007 | High | c-Myc activates RNA polymerase III transcription of tRNA and 5S rRNA genes by recruiting TRRAP and GCN5 to these genes, causing selective histone H3 (but not H4) hyperacetylation and increased TFIIIB occupancy, followed by Pol III recruitment. | PMID:17848523 | Proceedings of the National Academy of Sciences of the United States of America |
| 2007 | High | NPAT recruits the TRRAP-Tip60 complex to histone gene promoters at the G1/S-phase boundary via a novel amino acid motif conserved in E2F and E1A; this recruitment correlates with increased histone H4 acetylation; RNAi suppression of TRRAP or Tip60 inhibits histone gene activation. | PMID:17967892 | Molecular and cellular biology |
| 2008 | Medium | TRRAP mediates beta-catenin ubiquitination in the context of chromatin by interacting with Skp1/SCF ubiquitin ligase complex and recruiting it to beta-catenin target promoters; TRRAP deletion leads to reduced beta-catenin ubiquitination, lower degradation, protein accumulation, and hyperactivation of canonical Wnt pathway. | PMID:19066453 | Cell cycle |
| 2010 | Medium | In fission yeast, tra1 (TRRAP ortholog) mutation causes cells to be semi-wee and accumulate inactive Wee1 protein even when chk1 is overexpressed; this effect requires the Cdr1/Cdr2 kinases (negative regulators of Wee1) and is reverted by HDAC inhibition, placing Tra1 in the pathway controlling mitotic entry via Cdc2 activation through Wee1. | PMID:20194963 | Genetics |
| 2013 | Medium | APC/C ubiquitin ligase activators Cdc20 and Cdh1 mediate pre-mitotic degradation of TRRAP; ectopic expression of Cdh1 and Cdc20 reduces TRRAP levels and induces its ubiquitination; TRRAP overexpression or stabilization induces mitotic defects (lagging chromosomes, bridges, multipolar spindles, loss of sister chromatid cohesion, impaired condensation) associated with global histone H4 hyperacetylation. | PMID:23318449 | Oncogene |
| 2013 | High | Conditional deletion of Trrap in mouse embryonic stem cells triggers unscheduled differentiation with loss of histone acetylation, chromatin heterochromatization, uncoupling of H3K4me2 and H3K27me3, downregulation of Nanog/Oct4/Sox2, and upregulation of germ layer differentiation markers; ChIP-seq shows significant overlap between Oct4 and Trrap binding in ESCs; failure to downregulate Trrap prevents ESC differentiation. | PMID:23362228 | Stem cells |
| 2014 | High | MYC TAD interacts with both TRRAP and GCN5 within native STAGA by protein crosslinking; purified GCN5 binds MYC TAD residues 21–108 via M2 (MBI) and M3 (residues 100–106) motifs; mutations in M2/M3 reduce MYC-STAGA interaction, strongly inhibit MYC acetylation by GCN5, and reduce MYC binding to the GCN5-dependent TERT promoter in vivo. | PMID:24705139 | Biochimica et biophysica acta |
| 2014 | High | Trrap specifically regulates transcription of E2F cell-cycle target genes in cortical apical neural progenitors by recruiting HATs and transcriptional machinery to their promoters; Trrap deletion impairs E2F target gene transcription, lengthens the cell cycle specifically in apical progenitors, and causes microcephaly due to premature differentiation; overexpression of cell-cycle regulators in vivo rescues the premature differentiation. | PMID:24792116 | Cell stem cell |
| 2015 | Medium | HAUSP (USP7) deubiquitinase physically interacts and co-localizes with TRRAP; HAUSP overexpression stabilizes TRRAP via in vivo deubiquitination, leading to increased c-MYC protein, mRNA, and transactivation from a c-MYC-responsive promoter; TRRAP knockdown abrogates the increase in c-MYC promoter activity induced by HAUSP overexpression. | PMID:25205925 | Cellular oncology |
| 2018 | High | TRRAP is a critical positive regulator of both mutant and wild-type p53 protein levels in lymphoma; TRRAP silencing attenuates p53 accumulation; a 109-aa N-terminal HEAT repeat region of TRRAP is required for mutp53 stabilization (CRISPR screen); TRRAP protects mutp53 from MDM2-proteasome-mediated degradation as shown by mass spectrometric analysis of mutp53 interactome after TRRAP silencing; HDAC1/2/3 inhibition phenocopies TRRAP silencing for p53 level reduction. | PMID:29653964 | Blood |
| 2018 | Medium | TRRAP is required downstream of Notch2-mediated basal progenitor cell fate decisions and upstream of Multicilin for multiciliated cell (MCC) differentiation; TRRAP binds promoters and regulates expression of genes involved in MCC differentiation, including ciliopathy genes. | PMID:29588376 | The Journal of cell biology |
| 2019 | High | TRRAP depletion or its co-factor KAT5 (TIP60) depletion inhibits hepatocellular carcinoma cell growth by inducing p53-independent, p21-independent senescence with G2/M arrest; mitotic genes (including TOP2A) are key TRRAP/KAT5 transcriptional targets; depletion of TOP2A alone recapitulates the senescent phenotype. | PMID:31188495 | Hepatology |
| 2019 | Medium | Tra1/TRRAP is a pseudokinase that lacks all catalytic residues characteristic of the PIKK family and serves as the largest structural scaffold subunit of SAGA and NuA4/TIP60 complexes, recruited to promoters upon transcription factor binding; molecular chaperones (TTT/HSP90 co-chaperone complex) are required for its folding and stability. | PMID:31769470 | Biochemical Society transactions |
| 2019 | Low | The MYC:TRRAP interaction occurs at the MYC Homology Box 2 (MB2) within the intrinsically disordered MYC transactivation domain; MB2 may acquire a defined structure when complexed with TRRAP, as assessed by biophysical methods. | PMID:31790487 | PloS one |
| 2021 | High | TRRAP is required for SP1 binding at the promoter proximity of target genes controlling microtubule dynamics (including Stathmin3/4); Trrap deletion in Purkinje neurons impairs this SP1-mediated transcriptional program; ectopic expression of Stathmin3/4 rescues neurodegeneration defects of TRRAP-deficient neurons, establishing TRRAP→SP1→microtubule dynamics as a neuroprotective pathway. | PMID:33594975 | eLife |
| 2021 | Low | TRRAP knockdown reduces triglyceride accumulation in HuH-7 hepatocytes in part by reducing C/EBPα-mediated de novo synthesis of triglycerides, identifying TRRAP as a regulator of hepatic triglyceride metabolism. | PMID:34156146 | Clinical and translational science |
| 2022 | High | HSF1 phosphorylation at S419 (by PLK1) is required for recruitment of the TRRAP-TIP60 acetyltransferase complex to the HSP72 promoter during heat shock; TRRAP-TIP60 recruitment leads to TIP60-mediated acetylation marks that recruit TRIM33 (bromodomain ubiquitin ligase), which cooperates with TRIM24 to mono-ubiquitinate histone H2B on K120, stabilizing the HSF1 transcription complex. | PMID:35906200 | Nature communications |
| 2022 | High | TTT complex subunit TELO2 promotes TRRAP assembly into SAGA and TIP60 complexes; TELO2 and TRRAP depletion induces expression of type I interferon genes; TRRAP directly represses transcription of IRF9 (a master regulator of interferon-stimulated genes), establishing an unexpected transcriptional repressor role for TRRAP. | PMID:35244540 | eLife |
| 2022 | Medium | TRRAP acts as a scaffold for SP1 stability; acetylation of SP1 at K639 by HATs antagonizes TRRAP binding and elevates SP1 transcriptional activity; deacetylated K639 is refractory to TRRAP deficiency and rescues differentiation defects of Trrap-deleted adult neural stem cells, establishing that TRRAP-mediated acetylation at K639 controls SP1 activity and adult neurogenesis. | PMID:36618986 | Computational and structural biotechnology journal |
| 2023 | Medium | TRRAP overexpression increases NANOG protein stability by interfering with FBXW8-mediated NANOG ubiquitination; a TRRAP domain (amino acids 1898–2400) is responsible for NANOG binding and blocks FBXW8-mediated ubiquitination when overexpressed; TRRAP knockdown decreases CD44, increases p53, and attenuates spheroid formation and cisplatin resistance, rescuable by NANOG overexpression. | PMID:37047234 | International journal of molecular sciences |
| 2024 | Medium | USP9X deubiquitinase physically interacts with TRRAP (Co-IP) and stabilizes TRRAP through deubiquitination; USP9X depletion reduces TRRAP protein levels; TRRAP overexpression rescues the suppression of GBM cell proliferation, migration, and M2 macrophage polarization caused by USP9X silencing. | PMID:39073416 | Naunyn-Schmiedeberg's archives of pharmacology |
| 2025 | Medium | CHD8 physically interacts with the TRRAP complex in human neural stem cells; CHD8 co-localizes genome-wide with TRRAP at MYC and E2F target gene promoters; depletion of either CHD8 or TRRAP causes downregulation of MYC and E2F target genes and reduced S-phase entry, placing CHD8 and TRRAP in a common axis for MYC/E2F target gene regulation. | PMID:40104050 | iScience |
| 2025 | Medium | Evolutionarily conserved acidic patches within the intrinsically disordered MYC N-terminus are required for the protein-protein interaction with TRRAP; two N-terminal negative clusters located outside MYC-Box-II (MBII) predominantly drive the MYC:TRRAP interaction and are required for MYC-dependent oncogenesis. | PMID:bio_10.1101_2025.06.16.659507 | bioRxiv |

## Citations

- PMID:10611234
- PMID:11418595
- PMID:11445536
- PMID:11544477
- PMID:11781841
- PMID:12077335
- PMID:12138177
- PMID:12660246
- PMID:12743606
- PMID:12963728
- PMID:15549134
- PMID:15647280
- PMID:15649435
- PMID:16260778
- PMID:16341205
- PMID:16382133
- PMID:16508010
- PMID:17848523
- PMID:17967892
- PMID:19066453
- PMID:20194963
- PMID:23318449
- PMID:23362228
- PMID:24705139
- PMID:24792116
- PMID:25205925
- PMID:29588376
- PMID:29653964
- PMID:31188495
- PMID:31769470
- PMID:31790487
- PMID:33594975
- PMID:34156146
- PMID:35244540
- PMID:35906200
- PMID:36618986
- PMID:37047234
- PMID:39073416
- PMID:40104050
- PMID:9708738
- PMID:bio_10.1101_2025.06.16.659507
