---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/RET
affinage_run_date: 2026-06-10T06:43:36
uniprot_accession: P07949
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 27
citation_count: 30
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for RET (human)

## Current model (mechanistic narrative)

RET is a single-pass transmembrane receptor tyrosine kinase that transduces signals from GDNF-family ligands to control kidney organogenesis and peripheral nervous system development [PMID:3037315, PMID:8657282]. Ligand recognition is indirect: RET partners with GPI-anchored GFRα co-receptors, and the specific GFRα paralog assembled into the complex dictates ligand selectivity (GFRα1-RET responds to GDNF and neurturin equivalently, while GFRα2-RET is biased toward neurturin) [PMID:9182803]. Upon ligand engagement RET trans-autophosphorylates intracellular tyrosines that serve as docking sites for adaptor and effector proteins, most prominently Y1062, which couples RET to PI3K/AKT and to the ERK5/BMK1-MEF2C axis [PMID:10652352, PMID:11237712]; additional sites recruit STAT3 (Y752/Y928), the bifunctional Dok1 scaffold that oppositely tunes Ras/ERK versus JNK output, and FKBP52 (Y905), while RET activation also engages c-Src kinase as a required mediator of mitogenesis [PMID:10070972, PMID:11536047, PMID:12087092, PMID:20442138]. In renal development this signaling drives a branching-morphogenesis gene network through the ETS transcription factors Etv4/Etv5 and is held in check by the atypical cadherin FAT4, a juxtacrine negative regulator that perturbs RET-GFRα1-GDNF complex assembly [PMID:19898483, PMID:30853441]; RET transcription itself is directly activated by TTF-1 [PMID:15548547]. RET is alternatively spliced into RET9 and RET51 isoforms with distinct trafficking — RET9 accumulates in the Golgi whereas RET51 matures efficiently to the plasma membrane, is more rapidly recruited to clathrin/AP2-coated pits and recycled, producing faster and longer ERK/MAPK signaling, and is the functionally dominant isoform in thyroid carcinoma [PMID:22875993, PMID:26304132, PMID:27872141]. Oncogenic activation occurs through extracellular cysteine mutations (MEN2A) that force constitutive disulfide-bonded dimerization, kinase-domain mutations (MEN2B M918T) that constitutively activate and alter catalytic specificity without covalent dimerization, and chromosomal fusions (KIF5B-RET, CCDC6-RET, NCOA4-RET) that confer ligand-independent kinase activation and drive transformation, migration and EMT [PMID:7824936, PMID:8570194, PMID:22327624, PMID:22327623, PMID:27626672]. RET is essential for tumor maintenance in these contexts, and inhibition reverses oncogenic signaling and tumor growth [PMID:15316058]. Acquired resistance to selective RET inhibitors arises from G810 solvent-front mutations that sterically block drug binding and from bypass MAPK reactivation via MET amplification or EGFR signaling, motivating next-generation inhibitors that retain activity against resistance mutants [PMID:28615362, PMID:31988000, PMID:35304457, PMID:27873490, PMID:37743366]. Beyond canonical signaling, caspase cleavage generates a RET ectodomain that acts as a cadherin accessory protein promoting cell aggregation, a ligand-independent adhesion role [PMID:21357690].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0060089 molecular transducer activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005886 plasma membrane, GO:0005794 Golgi apparatus, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease, R-HSA-5653656 Vesicle-mediated transport
- **partners:** GFRA1, GFRA2, GDNF, SRC, DOK1, FKBP52, AP2M1, FAT4
- **complexes:** RET-GFRα1-GDNF signaling complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1987 | High | The RET transforming gene encodes a fusion protein with a carboxy-terminal domain homologous to tyrosine kinases (40-50% homology), preceded by a hydrophobic transmembrane domain sequence, establishing RET as a transmembrane receptor tyrosine kinase. | PMID:3037315 | Molecular and cellular biology |
| 1995 | High | MEN2A mutations in extracellular cysteine residues of RET result in constitutive RET dimerization and ligand-independent kinase activation, while the MEN2B mutation (M918T in the kinase domain) activates RET kinase constitutively without covalent dimerization but alters catalytic properties both quantitatively and qualitatively. Both convert RET into a dominant transforming gene in NIH 3T3 cells. | PMID:7824936, PMID:8570194 | Science |
| 1996 | High | GDNF signals through the Ret receptor tyrosine kinase: a Xenopus embryo bioassay demonstrated GDNF activates Ret, and explant cultures from Ret-deficient mouse embryos showed that normal Ret function is necessary for GDNF signaling in the peripheral nervous system, establishing Ret as a functional receptor for GDNF essential for kidney organogenesis and peripheral nervous system development. | PMID:8657282 | Nature |
| 1997 | High | TrnR2 (GFRα2) is a GPI-anchored co-receptor that mediates both neurturin and GDNF signaling through Ret. Fibroblasts expressing TrnR2 and Ret are ~30-fold more sensitive to neurturin than to GDNF, whereas TrnR1 (GFRα1)-Ret complexes respond equivalently to both, establishing that distinct GFRα-Ret complexes confer differential ligand selectivity. | PMID:9182803 | Neuron |
| 1997 | High | FMTC mutations E768D and V804L in the RET kinase domain are gain-of-function mutations that confer autophosphorylation and transforming activity selectively to the RET51 long isoform (1114 aa) but not to the RET9 short isoform, demonstrating isoform-specific oncogenic activation and providing a biochemical basis for phenotype restriction to thyroid C-cells. | PMID:9242375 | Oncogene |
| 1999 | High | Ret stimulation activates c-Src kinase, and Ret associates with the SH2 domain of Src in a phosphotyrosine-dependent manner. Microinjection of a kinase-inactive c-Src mutant blocks Ret-mediated mitogenic effect, establishing that Src kinase activity is required for Ret-mediated mitogenesis. | PMID:10070972 | Cancer research |
| 2000 | High | MEN2A-RET (Cys634) activates PI3K and its downstream effector AKT/PKB. Mutation of Tyr-1062 (docking site for Shc and p85 regulatory subunit of PI3K) abrogates PI3K/AKT activation and abolishes transforming activity. A dominant-interfering PI3K suppresses RET-MEN2A transformation, while AKT overexpression enhances it, establishing PI3K/AKT as essential for RET-mediated transformation. | PMID:10652352 | The Journal of biological chemistry |
| 2001 | Medium | MEN2A-RET activates STAT3 via two YxxV/Q STAT3 docking sites at Tyr752 and Tyr928, inducing both Tyr705 and Ser727 phosphorylation of STAT3. STAT3α (but not STAT3β) mediates enhanced proliferation and cyclin-D1 promoter activity downstream of MEN2A-RET, establishing STAT3 as a component of MEN2A-RET oncogenic signaling. | PMID:11536047 | Oncogene |
| 2001 | Medium | GDNF activates BMK1 (ERK5) through RET tyrosine kinase via phosphorylation of tyrosine 1062. BMK1 activation is not significantly impaired by MEK1 or PI3K inhibitors, indicating a distinct signaling pathway from Y1062. RET-MEN2A activates MEF2C transcription factor in a Y1062-dependent manner via MEK5. | PMID:11237712 | Biochemical and biophysical research communications |
| 2002 | High | Dok1 is a docking protein for RET tyrosine kinase (identified by yeast two-hybrid). Dok1 binds RET-MEN2B more strongly than RET-MEN2A. Dok1 (via Ras-GAP binding at multiple tyrosines) suppresses Ras/Erk activation by GDNF/RET-MEN2B, while Dok1 (via Nck binding at Y361) is required for JNK/c-Jun activation, establishing Dok1 as a bifunctional scaffold with opposing effects on RET downstream pathways. | PMID:12087092 | The Journal of biological chemistry |
| 2004 | High | Dominant-negative RET(ΔTK) disrupts oncogenic RET autophosphorylation in MTC cells, abolishing downstream Akt and ERK phosphorylation, decreasing cyclin D1 expression, increasing p21 and p27, stimulating apoptosis with decreased BCL-2, reducing cell cycle progression, and suppressing tumor growth in transgenic mice with orthotopic MTC. | PMID:15316058 | Journal of the National Cancer Institute |
| 2009 | High | ETS transcription factors Etv4 and Etv5 are positively regulated downstream of GDNF-Ret signaling in ureteric bud tips. Double knockout mice lacking both Etv4 alleles and one Etv5 allele show renal agenesis or severe hypodysplasia; complete double homozygous knockout causes total kidney development failure. Downstream Etv4/Etv5 targets include Cxcr4, Myb, Met, and Mmp14, establishing Etv4/Etv5 as key effectors in the Ret-dependent gene network for renal branching morphogenesis. | PMID:19898483 | Nature genetics |
| 2010 | Medium | RET51 activation by GDNF or NGF triggers formation of a RET51/FKBP52 complex. Substitution of tyrosine 905 of RET51 (phosphorylated by both GDNF and NGF) disrupts this complex, establishing Y905 phosphorylation as required for RET51-FKBP52 interaction. | PMID:20442138 | Human molecular genetics |
| 2011 | Medium | Caspase cleavage of RET generates two fragments: an intracellular domain capable of triggering apoptosis, and a membrane-anchored N-terminal ectodomain (containing cadherin domains) that functions as a cadherin accessory protein, enhancing cadherin-mediated cell aggregation in sympathetic neurons. This establishes a non-canonical ligand-independent role for RET in cell adhesion regulation. | PMID:21357690 | The Journal of biological chemistry |
| 2012 | High | RET is alternatively spliced to encode isoforms (primarily RET9 and RET51) with distinct trafficking properties: RET9 accumulates in the Golgi intracellularly while RET51 is efficiently matured and present at higher levels on the plasma membrane. RET51 is internalized faster after ligand binding and undergoes recycling back to the plasma membrane. This differential trafficking produces more rapid and longer ERK/MAPK signaling from RET51 versus RET9. | PMID:22875993 | Molecular biology of the cell |
| 2012 | High | KIF5B-RET fusion leads to aberrant constitutive activation of RET kinase and functions as an oncogenic driver in lung adenocarcinoma, as demonstrated by anchorage-independent growth of NIH3T3 cells that is suppressible by the RET tyrosine kinase inhibitor vandetanib. | PMID:22327624, PMID:22327623 | Nature medicine |
| 2014 | Medium | GM1 ganglioside enhances Ret kinase activity in striatal tissue via GFRα1, increasing binding of endogenous GDNF to GFRα1. GM1-induced Ret activation leads to Tyr1062 phosphorylation and PI3K/Akt and Erk and Src signaling recruitment. Src kinase (PP1/PP2 sensitive) is required for GM1-induced Ret activation. Neutralization of released GDNF does not inhibit the Ret response, indicating GM1 acts upstream at the GFRα1 level. | PMID:24821093 | Journal of neurochemistry |
| 2015 | High | RET internalization occurs primarily through clathrin-coated pits (not caveolin). The AP2 μ subunit interacts directly with both RET isoforms and is required for RET internalization via clathrin-mediated endocytosis. RET51 is rapidly and robustly recruited to clathrin-coated pits upon GDNF stimulation, while RET9 recruitment is slower and less pronounced, contributing to their distinct signaling durations. | PMID:26304132 | Traffic |
| 2016 | Medium | RET51 isoform depletion has significantly greater effects than RET9 depletion on medullary thyroid carcinoma (MTC) cell survival, proliferation, anoikis resistance, and on papillary thyroid carcinoma (PTC) cell migration, mesenchymal marker expression, matrix metalloproteinase expression, and invasive potential, establishing RET51 as the functionally dominant isoform in thyroid carcinoma contexts. | PMID:27872141 | Endocrine-related cancer |
| 2016 | Medium | Drosophila models of CCDC6-RET and NCOA4-RET fusions show that both drive cell migration, delamination, and EMT, but NCOA4-RET produces more severe phenotypes than CCDC6-RET mirroring clinical behavior. A kinome/drug screen revealed CCDC6-RET and NCOA4-RET act through different signaling networks with distinct drug sensitivities, and WEE1 inhibitor plus sorafenib is synergistically specific for NCOA4-RET. | PMID:27626672 | Cell reports |
| 2017 | High | Potent RET inhibitors (AD80, ponatinib) that bind RET in the DFG-out (catalytically inactive) conformation selectively kill RET-rearranged tumor cells. Chemical genomics and phosphoproteomics identified the CCDC6-RET I788N mutation and MAPK pathway reactivation as resistance mechanisms to RET inhibitors. | PMID:28615362 | Science translational medicine |
| 2019 | High | FAT4 (atypical cadherin) interacts with RET through extracellular cadherin repeats and perturbs assembly of the RET-GFRα1-GDNF signaling complex, reducing RET signaling. Loss of Fat4 in mice causes excessive RET signaling and abnormal ureteric budding; removing one copy of Gdnf rescues the Fat4-knockout kidney phenotype, establishing FAT4 as a juxtacrine negative regulator of RET signaling during kidney development. | PMID:30853441 | Developmental cell |
| 2020 | High | Acquired resistance to selpercatinib (selective RET inhibitor) is driven by RET G810 solvent front mutations (G810R, G810S, G810C) that sterically hinder selpercatinib binding, as predicted by structural modeling and confirmed by in vitro kinase and cell-based assays. In addition, MET amplification and rare RET-wildtype tumor cell populations driven by alternative mitogenic drivers represent off-target resistance routes. | PMID:31988000, PMID:35304457 | Journal of thoracic oncology |
| 2023 | Medium | Vepafestinib (TAS0953/HM06) has a unique binding mode to RET with best-in-class selectivity, retains activity against RETL730, RETV804, and RETG810 on-target resistance mutations, and shows superior CNS pharmacokinetics compared to approved RET inhibitors, translating to improved tumor control in an intracranial RET-driven cancer model. | PMID:37743366 | Nature cancer |
| 2017 | Medium | EGF/EGFR activation triggers resistance to RET inhibitors (sunitinib, E7080, vandetanib, sorafenib) in CCDC6-RET lung cancer cells by transducing bypass survival signaling through ERK and AKT. EGFR-TKI treatment resensitizes cells to RET inhibitors, establishing EGFR bypass as a mechanism of RET inhibitor resistance. | PMID:27873490 | Yonsei medical journal |
| 2004 | Medium | TTF-1 (thyroid transcription factor-1) directly binds the RET promoter and activates RET transcription. HSCR-associated RET promoter SNPs overlap TTF-1 binding sites and decrease RET transcription in functional reporter assays. A TTF-1 missense mutation (Gly322Ser) in an HSCR patient compromises activation from HSCR-associated RET promoter haplotypes, establishing TTF-1 as a direct transcriptional regulator of RET. | PMID:15548547 | Human molecular genetics |
| 2017 | Medium | GDNF plus GFRα1 (but not GDNF alone) promotes RET-dependent perineural invasion, proliferation, and soft agar colony formation in prostate cancer cells. Conditioned medium from dorsal root ganglia (containing secreted GFRα1) promotes these transformed phenotypes, blocked by anti-GFRα1 antibody. RET signaling activates ERK or AKT depending on context, but p70S6 kinase phosphorylation is markedly increased in all cases; p70S6K knockdown markedly decreases RET-induced transformed phenotypes. | PMID:28490466 | Clinical cancer research |

## Citations

- PMID:10070972
- PMID:10652352
- PMID:11237712
- PMID:11536047
- PMID:12087092
- PMID:15316058
- PMID:15548547
- PMID:19898483
- PMID:20442138
- PMID:21357690
- PMID:22327623
- PMID:22327624
- PMID:22875993
- PMID:24821093
- PMID:26304132
- PMID:27626672
- PMID:27872141
- PMID:27873490
- PMID:28490466
- PMID:28615362
- PMID:3037315
- PMID:30853441
- PMID:31988000
- PMID:35304457
- PMID:37743366
- PMID:7824936
- PMID:8570194
- PMID:8657282
- PMID:9182803
- PMID:9242375
