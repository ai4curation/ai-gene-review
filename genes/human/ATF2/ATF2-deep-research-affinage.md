---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATF2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P15336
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

# Affinage mechanistic annotation for ATF2 (human)

## Current model (mechanistic narrative)

ATF2 is a basic-leucine-zipper transcription factor that binds CRE/ATF DNA elements as homodimers or as heterodimers with Jun-family partners, integrating stress signaling into transcriptional programs governing differentiation, apoptosis, metabolism, and tumor suppression [PMID:2529117, PMID:2139203]. Its transactivation domain is the convergence point of stress-activated kinases: JNK phosphorylates Thr69, Thr71, and Ser90, with p38 partially substituting at Thr69/71 and JNK uniquely targeting Ser90 [PMID:7824938, PMID:15304344], while ERK1/2 and MSK1 additionally phosphorylate Thr71 [PMID:15192015]; structural analysis shows JNK and p38 dock at distinct sites on the TAD arranged to maximize co-regulation, with a JNK-specific site diminishing p38 binding [PMID:33188182]. VRK1 phosphorylates Thr73/Ser62 to stabilize and accumulate nuclear ATF2 [PMID:15105425]. DNA binding specificity and activity are tuned by partner choice: Jun heterodimerization confers cooperative CRE binding and nuclear retention required for transactivation [PMID:2139203, PMID:16511568], and ATF2 cooperates with cell-type-specific factors such as MafA/Pdx1/Beta2 at the insulin promoter and c-Jun at the C/EBPβ promoter [PMID:21278380, PMID:12215258]. ATF2 also functions independently of transcription: following ionizing radiation, ATM phosphorylates Ser490/498 to recruit ATF2 to DNA-damage foci where it promotes MRN assembly and S-phase checkpoint signaling [PMID:15916964], and it controls TIP60 stability and ATM activation via Cul3 [PMID:18397884]. Subcellular localization, governed by PKCε phosphorylation, dictates opposing outcomes—nuclear ATF2 drives transcriptional repression of targets including FUK, IFNβ1, and MITF (via SOX10), whereas mitochondrial/cytosolic ATF2 perturbs the HK1-VDAC1 complex to trigger apoptosis [PMID:22685333, PMID:26645581, PMID:21203491, PMID:25852302]. In vivo, ATF2 acts as a tumor suppressor in keratinocytes and liver [PMID:18227516, PMID:25456131] and supports thermogenic gene expression in brown adipose tissue through the scaffold p62 [PMID:32385399]. Protein abundance is set by ubiquitin-proteasome degradation involving hUBC9 and the SPOP-CUL3-RBX1 E3 ligase complex [PMID:9488727, PMID:29996942].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0005739 mitochondrion, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-74160 Gene expression (Transcription), R-HSA-73894 DNA Repair, R-HSA-5357801 Programmed Cell Death, R-HSA-392499 Metabolism of proteins
- **partners:** JUN, RB1, VRK1, MAPK8, SQSTM1, SPOP, TIP60, PKM2
- **complexes:** SPOP-CUL3-RBX1 E3 ubiquitin ligase complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1995 | High | ATF2 is phosphorylated by JNK on two closely spaced threonine residues (Thr69 and Thr71) within its NH2-terminal activation domain; replacement of these sites with alanine inhibited ATF2 transcriptional activity, and dominant-negative JNK inhibited ATF2 transcriptional activity. | PMID:7824938 | Science |
| 1989 | High | CRE-BP1 (ATF2) contains a leucine zipper dimerization motif at its carboxy terminus and binds as a protein to cAMP response elements (CRE) of the somatostatin, fibronectin, and adenovirus E4 genes. | PMID:2529117 | The EMBO journal |
| 1990 | High | ATF2 (CRE-BP1) forms homodimers that bind CRE and also forms heterodimers with Jun (but not Fos) via its leucine zipper; Jun binds cooperatively to CRE in association with CRE-BP1, demonstrating that the DNA-binding specificity of Jun is modulated by its dimerization partner. | PMID:2139203 | Oncogene |
| 1992 | High | ATF2 binds the ATF site in the TGF-β2 promoter with high affinity; a GAL4-ATF2 fusion protein supports pRb-mediated transcriptional activation, and ATF2 in nuclear extracts physically interacts with the retinoblastoma protein (pRb), mediating pRb-dependent transcriptional activation of TGF-β2. | PMID:1641004 | Nature |
| 1991 | Medium | ATF2 (CRE-BP1) mediates E1A-induced transactivation; the N-terminal portion of CRE-BP1 containing the putative metal finger structure is essential (but not sufficient) for this activation, demonstrated using a c-Myb-CRE-BP1 fusion protein. | PMID:1827668 | Oncogene |
| 2005 | High | ATM phosphorylates ATF2 on serines 490 and 498 following ionizing radiation (IR); this phosphorylation causes ATF2 to rapidly colocalize with γ-H2AX and MRN components into IR-induced foci (IRIF). Inhibition of ATF2 expression decreased Mre11 recruitment to IRIF, abrogated S-phase checkpoint, and reduced ATM, Chk1, and Chk2 activation. ATF2 requires neither JNK/p38 nor its DNA-binding domain for IRIF recruitment. | PMID:15916964 | Molecular cell |
| 2008 | Medium | ATF2 promotes degradation of the histone acetyltransferase TIP60 in cooperation with Cul3 ubiquitin ligase under non-stressed conditions; ATF2 association with TIP60 on chromatin decreases after ionizing radiation, stabilizing TIP60 and increasing ATM activation. Inhibition of ATF2 expression restored TIP60 levels and both basal and IR-induced ATM activity. | PMID:18397884 | The Journal of biological chemistry |
| 2004 | High | VRK1 (vaccinia-related kinase 1) phosphorylates ATF2 primarily on Thr-73 (and Ser-62) in the nucleus, stabilizing ATF2 protein and increasing its intracellular level. VRK1 and JNK have additive effects on ATF2-dependent transcription. Loss of VRK1 kinase activity (K179E mutant) or T73A substitution in ATF2 prevents ATF2 accumulation and transcriptional activation. | PMID:15105425 | The Journal of biological chemistry |
| 2004 | High | JNK is the primary kinase phosphorylating ATF2 at Thr69, Thr71, and Ser90 in cells. In JNK-deficient fibroblasts, p38 MAPK can partially substitute for JNK at Thr69 and Thr71, but JNK is the only MAP kinase that phosphorylates Ser90 under conditions examined. | PMID:15304344 | FEBS letters |
| 2006 | High | ATF2 contains a nuclear export signal (NES) in its leucine zipper region and two nuclear localization signals (NLS) in its basic region, enabling continuous nucleocytoplasmic shuttling. Dimerization with c-Jun in the nucleus prevents ATF2 export and is essential for transcriptional activation of the c-jun promoter; c-Jun-dependent nuclear retention of ATF2 occurs during retinoic acid-induced differentiation and UV-induced cell death. | PMID:16511568 | The EMBO journal |
| 2012 | Medium | ATF2 subcellular localization controls its opposing functions: in the nucleus it contributes to transcription and DNA damage response, while translocation to the cytosol following severe genotoxic stress impairs mitochondrial membrane potential and promotes mitochondrial-based cell death. PKCε phosphorylation of ATF2 is the master switch controlling its subcellular localization. | PMID:22685333 | Journal of cell science |
| 1998 | Medium | ATF2 is ubiquitinated in vivo and in vitro; ubiquitination in vitro is facilitated by the ubiquitin-conjugating enzyme hUBC9. ATF2 undergoes proteasome-dependent proteolysis, regulated upon T cell activation concomitant with induction of ATF2 phosphorylation. | PMID:9488727 | The Journal of biological chemistry |
| 2018 | Medium | SPOP recognizes multiple Ser/Thr-rich degrons in ATF2 and promotes ATF2 ubiquitination and degradation via the SPOP-CUL3-RBX1 E3 ubiquitin ligase complex. Prostate cancer-associated SPOP mutants are defective in promoting ATF2 degradation. | PMID:29996942 | Journal of experimental & clinical cancer research |
| 2003 | Medium | Amino acid starvation-induced transcription of CHOP requires both ATF4 expression and ATF2 phosphorylation. ATF2 binds the amino acid response element (AARE) of the CHOP gene; inhibition of ATF2 expression impairs CHOP transcriptional activation by leucine starvation. ATF4 and ATF2 act in two distinct pathways converging on the AARE. | PMID:14630918 | The Journal of biological chemistry |
| 2004 | Medium | Syndecan-4 regulates ATF2 transcriptional activity in a Rac1-dependent manner: syndecan-4-null fibroblasts show elevated Rac1 activity leading to increased p38 MAPK and JNK activation and consequently higher ATF2 phosphorylation and transcriptional activity; re-expression of syndecan-4 or dominant-negative Rac1 (RacN17) abolishes these effects. | PMID:15371457 | The Journal of biological chemistry |
| 2009 | High | c-Jun predominantly heterodimerizes with ATF2 in neurons, and the c-Jun/ATF2 complex promotes apoptosis by triggering ATF activity. Inhibition of c-Jun/ATF2 heterodimerization using dominant negative mutants, shRNAs, or decoy oligonucleotides rescues neurons from apoptosis. c-Fos downregulation facilitates c-Jun/ATF2 heterodimerization, and c-Fos expression prevents c-Jun/ATF2 binding to ATF sites and suppresses their target gene expression. | PMID:19255142 | Molecular and cellular biology |
| 2010 | Medium | ATF2 directly binds to the Hes-1 promoter (downstream of FGF2 signaling via JNK) in neural progenitors, maintaining Hes-1 expression independently of canonical Notch/CBF1 signaling, thereby maintaining a pool of proliferating neural progenitors. | PMID:20067572 | Journal of neurochemistry |
| 2011 | Medium | ATF2 forms a complex with beta-cell-enriched transcription factors MafA, Pdx1, and Beta2; ATF2 alone cannot bind the C1/RIPE3b insulin promoter element but acquires binding capacity upon complex formation with MafA. Co-expression of ATF2, MafA, Pdx1, and Beta2 synergistically activates the insulin promoter; RNAi knockdown of ATF2 in MIN6 cells decreases endogenous insulin mRNA levels. | PMID:21278380 | The Journal of biological chemistry |
| 2011 | Medium | Neuron-specific inactivation of ATF2 in mouse embryos leads to caspase-dependent and -independent death of motoneurons in the brainstem (hypoglossal, abducens, and facial nuclei), correlating with increased levels of stress-activated MAP kinases JNK and p38 and aberrant accumulation of phosphorylated neurofilament proteins. | PMID:21533046 | PloS one |
| 2008 | High | ATF2 selectively deleted in mouse keratinocytes (K14.ATF2f/f) results in increased papilloma formation after DMBA/TPA carcinogenesis, with reduced presenilin1 expression, enhanced β-catenin and cyclin D1, and reduced Notch1, establishing a tumor suppressor role for nuclear ATF2 in skin. | PMID:18227516 | Proceedings of the National Academy of Sciences of the United States of America |
| 2010 | Medium | ATF2 transcriptional activity suppresses MITF expression through ATF2-JunB-dependent repression of SOX10 transcription in melanocytes. Reduction of MITF by ATF2 was confirmed in Atf2-/- mice skin and in primary human melanocytes. | PMID:21203491 | PLoS genetics |
| 2015 | High | PKCε-dependent phosphorylation of ATF2 promotes transcriptional repression of the fucokinase (FUK) gene, suppressing global cellular protein fucosylation and promoting melanoma cell migration and invasion. In advanced-stage melanomas, increased PKCε expression leads to phosphorylated ATF2, decreased FUK expression and fucosylation, and increased metastasis. | PMID:26645581 | Science signaling |
| 2015 | Medium | PKCε-mediated ATF2 activation transcriptionally represses IFNβ1 expression in melanoma; this repression mechanism confers resistance to chemotherapy. Cytosolic ATF2 (associated with low PKCε) is correlated with IFNβ1 induction and therapeutic responsiveness, while nuclear ATF2 (high PKCε) suppresses IFNβ1 and correlates with chemotherapy resistance. | PMID:25728676 | Oncogene |
| 2014 | Medium | JNK-mediated phosphorylation of ATF2 activates a transcriptional program that suppresses tumor formation; ATF2 is required for JNK-mediated suppression of tumorigenesis in an orthotopic liver cancer model. ATF2-dependent gene expression is frequently downregulated in human cancers. | PMID:25456131 | Cell reports |
| 2020 | High | The ATF2 transactivation domain (TAD) is co-regulated by JNK and p38 through structurally distinct MAPK binding sites. JNK-mediated phosphorylation at an evolutionarily more recent site diminishes p38 binding, making the ATF2 phosphoswitch differentially sensitive to JNK vs. p38 in vertebrates. MAPK-TAD complex structures were determined and mechanistic modeling confirmed that kinase binding motifs and phosphorylation sites are arranged to maximize co-regulation. | PMID:33188182 | Nature communications |
| 2020 | High | The scaffold protein p62 (SQSTM1) binds to ATF2 and is required for ATF2 genomic binding at the Ucp1 enhancer and Pgc-1α promoter in brown adipose tissue (BAT) during β-adrenergic stimulation. p62-deficient mice show reduced ATF2-dependent Ucp1 and Pgc-1α expression, BAT dysfunction, and subsequent obesity despite normal food intake. | PMID:32385399 | Nature communications |
| 2021 | Medium | PKM2 directly interacts with ATF2 in microglia (identified by mass spectrometry and co-immunoprecipitation). Nuclear translocation of PKM2 promotes ATF2 phosphorylation and activation, linking glycolysis (Warburg effect) to ATF2-mediated pyroptosis in neuroinflammation. Silencing ATF2 reduces LPS-induced pyroptosis. | PMID:34798593 | Molecular immunology |
| 2004 | Medium | UVC-stimulated phosphorylation of ATF2 at Thr71 is mediated by ERK1, ERK2, and MSK1 (in addition to p38 and JNK2), as shown by in vitro kinase assays with purified kinases and dominant-negative kinase mutants. Co-immunoprecipitation revealed an intracellular signaling complex containing ATF2, ERKs, and/or MSK1. | PMID:15192015 | Carcinogenesis |
| 2002 | Medium | ATF2 and c-Jun activate the C/EBPβ gene cooperatively through binding to URE2 and URE4 elements in the C/EBPβ promoter. Recombinant ATF2 and c-Jun proteins directly bind URE2 and URE4 in vitro; cotransfection shows cooperative transcriptional activation that is enhanced by anisomycin-induced phosphorylation. | PMID:12215258 | DNA and cell biology |
| 2015 | Medium | ATF2 mitochondrial accumulation following genotoxic stress perturbs the HK1-VDAC1 complex, increases mitochondrial permeability, and promotes apoptosis. ATF2 acts upstream of Bim in this pathway: ATF2 inhibition reduces Bim conformational activation, and Bim knockdown abolishes VDAC1 activation but does not affect ATF2 activation. | PMID:25852302 | Cancer cell international |
| 2020 | Medium | ATF2 inhibits BET inhibitor-induced ferroptosis by transcriptionally upregulating NRF2 expression; in NRF2-depleted cells, ATF2 cannot attenuate BETi-stimulated ferroptosis, placing NRF2 downstream of ATF2 in this pathway. BET inhibitors activate ATF2 through the JNK1/2 pathway. | PMID:33008584 | Biochemical and biophysical research communications |
| 2022 | Medium | ATF2 directly represses TROP2 gene transcription in colorectal cancer cells, as confirmed by NanoString gene expression and ChIP analysis. Loss of ATF2 (CRISPR/Cas9 KO) leads to high TROP2 expression, increased cell de-adhesion and migration, and enhanced tumor invasiveness in vivo (mouse and chicken xenograft models), without triggering EMT. | PMID:35838828 | Cellular and molecular life sciences |
| 2007 | Medium | Drosophila ATF-2 (dATF-2) positively regulates PEPCK gene transcription via CRE half-sites in the PEPCK promoter in the fat body; dATF-2 knockdown reduces triglyceride stores and decreases glyceroneogenesis activity without major effect on blood sugar levels. | PMID:17314398 | Molecular biology of the cell |
| 2007 | Medium | ATF2 impairs glucocorticoid receptor-mediated transactivation in human CD8+ T cells. ATF2 expression is significantly lower in CD8+ than in CD4+ cells; siRNA-mediated inhibition of ATF2 in CD4+ cells inhibits dexamethasone-induced transactivation, identifying ATF2 as a histone acetyltransferase required for steroid-induced gene expression. | PMID:17525285 | Blood |
| 2008 | Low | IRF2-BP1 (Interferon regulatory factor-2-binding protein-1) was isolated as a JDP2-binding protein; as anticipated from its RING-finger domain, IRF2-BP1 promotes polyubiquitination of JDP2 (an ATF2 dimerization partner) and represses ATF2-mediated transcriptional activation from a CRE-containing promoter. | PMID:18671972 | FEBS letters |

## Citations

- PMID:12215258
- PMID:14630918
- PMID:15105425
- PMID:15192015
- PMID:15304344
- PMID:15371457
- PMID:15916964
- PMID:1641004
- PMID:16511568
- PMID:17314398
- PMID:17525285
- PMID:18227516
- PMID:1827668
- PMID:18397884
- PMID:18671972
- PMID:19255142
- PMID:20067572
- PMID:21203491
- PMID:21278380
- PMID:2139203
- PMID:21533046
- PMID:22685333
- PMID:2529117
- PMID:25456131
- PMID:25728676
- PMID:25852302
- PMID:26645581
- PMID:29996942
- PMID:32385399
- PMID:33008584
- PMID:33188182
- PMID:34798593
- PMID:35838828
- PMID:7824938
- PMID:9488727
