---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATF1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P18846
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 29
citation_count: 29
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATF1 (human)

## Current model (mechanistic narrative)

ATF1 is a bZIP transcription factor of the CREB/ATF family that binds CRE/ATF DNA elements as homodimers or as heterodimers with CREB and drives cAMP- and stress-responsive transcription [PMID:1655749]. Its activity is gated by phosphorylation at Ser63, which induces a conformational change, enhances DNA binding by both homo- and heterodimers, and stimulates transcription from ATF/CRE promoters [PMID:8414969, PMID:9016641]; this phosphorylation is executed by multiple kinases converging from distinct signaling inputs — MAPKAP kinase-2 downstream of p38 upon FGF/stress [PMID:8887554], MSK1/MSK2 in response to stress and mitogens [PMID:11909979], MSK1 downstream of ERK1/2 for EGF-induced c-jun activation [PMID:12414794], and RSK2, which couples ATF1 to Ras-mediated neoplastic transformation [PMID:21098035]. Through these inputs ATF1 controls a broad target program: it activates c-jun [PMID:12414794], NOX1 in vascular smooth muscle [PMID:15491278], hypoxia-induced UCP3 [PMID:18579531], and TGF-β2 via recruitment of p300/CBP coactivators [PMID:10567368], and it represses the ferritin H antioxidant-response element, an activity antagonized by PIAS3 [PMID:17565989]. ATF1 is integral to cellular stress and differentiation responses, partnering with HSF1 to recruit BRG1 and p300/CBP to the HSP70 promoter during heat shock [PMID:25312646], and acting with CREB as a required factor in cAMP-dependent neuronal differentiation [PMID:9489722] and adipogenesis [PMID:17071615]. ATF1 also interacts physically with BRCA1, which stimulates CRE-dependent transcription [PMID:10945975]. In cancer, the t(12;22) translocation fuses the EWS N-terminal activation domain to the ATF1 bZIP domain, producing EWS/ATF1, a constitutive transcriptional activator that causes clear cell sarcoma [PMID:8401579, PMID:7753552]; EWS/ATF1 DNA-binding is required for tumor cell viability [PMID:10574952], retargets ATF1 to novel distal enhancers and rewires 3D chromatin architecture to establish oncogenic gene programs [PMID:35477713, PMID:31488818], and induces FOS to drive proliferation [PMID:23281395].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding
- **localization:** GO:0005634 nucleus, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-162582 Signal Transduction, R-HSA-8953897 Cellular responses to stimuli, R-HSA-1643685 Disease, R-HSA-1266738 Developmental Biology
- **partners:** CREB1, EWSR1, BRCA1, PIAS3, HSF1, P300/CBP, BRG1, MSK1
- **complexes:** CREB/ATF1 dimer, HSF1 transcription complex (HSP70 promoter)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1991 | High | ATF-1 contains a consensus PKA phosphorylation site and is capable of dimerizing with CREB; both ATF-1 homodimers and ATF-1/CREB heterodimers bind to the CRE but not the phorbol ester response element. ATF-1 mediates transcriptional activation in response to cAMP-dependent protein kinase A, and is more responsive than CREB to cAMP due to its smaller effect on basal expression. | PMID:1655749 | The Journal of biological chemistry |
| 1993 | High | The t(12;22)(q13;q12) chromosomal translocation fuses the N-terminal domain of EWS to the bZIP domain of ATF-1, producing a chimeric EWS/ATF1 protein associated with malignant melanoma of soft parts (clear cell sarcoma). | PMID:8401579 | Nature genetics |
| 1993 | Medium | ATF1 contains key serine residues required for a phosphorylation-induced conformational change; phosphorylation is modulated by ATF1 homodimerization and by ATF1 binding to DNA. One critical serine is not conserved in CREB/CREM, suggesting a specialized function of ATF1. | PMID:8414969 | Nucleic acids research |
| 1995 | Medium | ATF-1 and CREB-1 bind constitutively to the HIF-1 DNA recognition site as homodimers or heterodimers, revealing a new binding specificity for ATF-1/CREB-1. PKA signaling (but not PKC) is involved in oxygen-sensing activity at this element. | PMID:8524640 | Nucleic acids research |
| 1995 | Medium | EWS/ATF1 fusion protein acts as a strong constitutive transcriptional activator of some ATF1-binding promoters and represses others; the pattern of promoter activation in transfected cells correlates with promoter activity in MMSP-derived cell lines, indicating endogenous EWS/ATF1 de-regulates transcription. | PMID:7753552 | Oncogene |
| 1996 | High | FGF and cellular stress activate CREB and ATF-1 via p38 MAP kinase → MAPKAP kinase-2 signaling. MAPKAP kinase-2 phosphorylates CREB at Ser133 in vitro, and FGF/stress-induced phosphorylation of both CREB and ATF-1 is blocked by the p38 inhibitor SB 203580 at similar concentrations. Transfection of RK/p38 (but not p44 MAP kinase) activates Gal4-CREB-dependent transcription via Ser133. | PMID:8887554 | The EMBO journal |
| 1997 | Medium | ATF-1 binds the ZII element of the EBV BZLF1 promoter (core motif TGACATCA) and transactivates it; deletion of ATF-1's DNA binding domain abolishes this transactivation. UV cross-linking identified ATF-1 as a 46/51 kDa protein within ZII-binding complexes. | PMID:9018131 | Virology |
| 1997 | Medium | Phosphorylation of ATF-1 at Ser63 enhances its DNA binding activity in both homodimeric and heterodimeric (ATF-1/CREB) forms, and stimulates in vitro transcription from the Na,K-ATPase α1 subunit gene promoter, which has an asymmetrical ATF/CRE site. | PMID:9016641 | Nucleic acids research |
| 1997 | Medium | ATF1 and CREB bind to two ATF/CRE motifs in the histone H4 promoter; ATF1 exists as two isoforms that partition differentially between nuclear matrix and non-matrix compartments, and both Site I and Site IV (nuclear matrix-associated) ATF/CRE motifs are required for ATF1- and CREB-induced transactivation of the H4 promoter. | PMID:9398163 | Biochemistry |
| 1998 | Medium | EWS/ATF1 transcriptional activation does not require dimerization with other ATF family members; the EWS activation domain (EAD) can act directly and determinants of transactivation are dispersed throughout the EAD and cooperate synergistically. | PMID:9569031 | Oncogene |
| 1998 | Medium | Dominant-negative ATF1 (point mutation in DNA binding domain) expressed stably in PC12D cells suppresses CRE reporter activity, reduces immediate early gene mRNA induction by forskolin, and blocks cAMP-induced neurite outgrowth, without affecting NGF-induced differentiation. This implicates the CREB/ATF1 heterodimer specifically in cAMP-dependent neuronal differentiation. | PMID:9489722 | Journal of neurochemistry |
| 1999 | Medium | Transcription of the TGF-β2 gene is dependent on CRE/ATF sites bound by CREB and ATF-1; the coactivators p300 and CBP up-regulate TGF-β2 promoter activity when CREB and ATF-1 are expressed together with kinases that phosphorylate CREB at Ser133 and ATF-1 at Ser63. Serine 133-phosphorylated CREB accumulates in nuclei of differentiated but not undifferentiated F9 cells. | PMID:10567368 | The Journal of biological chemistry |
| 2000 | High | BRCA1 physically interacts with ATF1 via the BRCA1 RING finger domain, as demonstrated in vitro, in yeast two-hybrid, and by co-immunoprecipitation in human cells. BRCA1 stimulates transcription from a CRE reporter and from the TNF-α promoter in a CRE-dependent manner. | PMID:10945975 | The Journal of biological chemistry |
| 2001 | Medium | Phosphorylation of serine 266 in the EWS IQ domain regulates the transcriptional activity of EWS/ATF1 (and EWS/FLI1). Elimination of phosphorylation significantly reduced DNA binding and reporter activation; phosphomimetic mutation partially restored wild-type activity. Phosphorylation also mediates cellular compartmentalization of EWS/ATF1. | PMID:11313922 | Oncogene |
| 2001 | Medium | Degenerate Hexapeptide Repeats (DHRs) in the EWS activation domain contain conserved tyrosines that are required for transcriptional activation by EWS/ATF1; small regions (~30 residues) of the EAD trans-cooperate to produce potent tyrosine-dependent transactivation. | PMID:11464282 | Oncogene |
| 2002 | High | MSK1 and MSK2 are required for stress-induced phosphorylation of both CREB and ATF1 in primary fibroblasts. Mitogen-induced phosphorylation of CREB and ATF1 is greatly reduced but not abolished in MSK1/MSK2 double-knockout cells. Loss of both MSK1 and MSK2 reduces c-fos and junB transcription by ~50% in response to anisomycin or UV-C. | PMID:11909979 | Molecular and cellular biology |
| 2002 | High | ATF1 phosphorylation at Ser63 by MSK1 (activated downstream of ERK1/2) is required for EGF-induced c-jun promoter activation. A Ser63→Ala ATF1 mutant blocks EGF induction of transfected c-jun; kinase-dead MSK1 also blocks EGF induction. The ERK pathway (blocked by MEK1 inhibitor U0126 or dominant-negative MEK1) is required for MSK1 activation and ATF1 phosphorylation. | PMID:12414794 | The Journal of biological chemistry |
| 1999 | Medium | Intracellular delivery of an anti-ATF1 single-chain antibody (scFv4) into the CCS cell line SU-CCS-1 reduces CRE-driven reporter activity by 90% and causes loss of viability and apoptosis, demonstrating that EWS/ATF1 DNA-binding activity is required for maintenance of CCS tumor cell viability. | PMID:10574952 | The Journal of biological chemistry |
| 2005 | Medium | ATF-1 is an essential transcriptional activator of NOX1 (NADPH oxidase 1) in vascular smooth muscle cells. PGF2α- or PDGF-induced NOX1 mRNA induction is suppressed by mitochondrial respiratory chain inhibitors acting upstream of ATF-1 phosphorylation; ATF-1 siRNA knockdown reduces NOX1 induction, and ATF-1 overexpression rescues NOX1 induction suppressed by oligomycin. | PMID:15491278 | The Biochemical journal |
| 2006 | Medium | Loss of CREB/ATF1 (by siRNA) blocks adipogenic conversion of 3T3-L1 cells even in the presence of ectopically expressed C/EBPα, C/EBPβ, or PPARγ2 individually, and prevents expression of PPARγ, C/EBPα, and adiponectin, indicating CREB/ATF1 acts downstream of or in parallel with master adipogenic regulators. | PMID:17071615 | The Journal of biological chemistry |
| 2007 | Medium | PIAS3 interacts with ATF1 (identified by yeast two-hybrid screening) and antagonizes ATF1's function as a transcriptional repressor of the ferritin H ARE by decreasing ATF1 binding to the ARE. ATF1 is sumoylated, but PIAS3 does not appear to play a major role in SUMO1-mediated ATF1 sumoylation. ATF1 knockdown increases ferritin H expression. | PMID:17565989 | The Journal of biological chemistry |
| 2008 | High | ATF-1, identified via a transcription factor array screen, binds a 10-bp region of the UCP3 promoter (identified by site-directed mutagenesis and ChIP) and is required for hypoxia-induced UCP3 upregulation. ATF-1 is phosphorylated during hypoxia via p38 MAP kinase; shRNA knockdown of ATF-1 prevents hypoxia-mediated UCP3 upregulation. | PMID:18579531 | The Journal of biological chemistry |
| 2010 | High | RSK2 phosphorylates ATF1 at Ser-63 and enhances ATF1 transcriptional activity. In vitro pulldown assays combined with crystal structure docking show eriodictyol binds the RSK2 N-terminal kinase domain, inhibiting RSK2 activity and ATF1 phosphorylation. Knockdown of RSK2 or ATF1 suppresses Ras-mediated focus formation, indicating RSK2-ATF1 signaling drives neoplastic transformation. | PMID:21098035 | The Journal of biological chemistry |
| 2012 | Medium | miR-34c directly binds the 3'UTR of ATF1 and reduces ATF1 protein (but not mRNA) levels; ATF1 knockdown decreases the Bcl-2/Bax ratio and induces apoptosis in GC-2 cells; miR-34c inhibition cannot rescue apoptosis in ATF1-knockdown cells, placing ATF1 downstream of miR-34c in the regulation of germ cell apoptosis. | PMID:22479460 | PloS one |
| 2013 | High | EWS/ATF1 expression in neural crest-derived cells in mice induces CCS-like sarcomas; EWS/ATF1 directly induces Fos expression in an ERK-independent manner, and FOS is required for EWS/ATF1-associated tumor cell proliferation (FOS siRNA attenuates growth). | PMID:23281395 | The Journal of clinical investigation |
| 2014 | High | ATF1 interacts with HSF1 and is recruited to the HSP70 promoter in response to heat shock. The HSF1 transcription complex requires ATF1 phosphorylation for incorporation of BRG1 and p300/CBP. ATF1-BRG1 promotes active chromatin and HSP70 expression during heat shock; ATF1-p300/CBP accelerates shutdown of HSF1 DNA-binding during recovery, possibly via HSF1 acetylation. ATF1 markedly affects heat shock resistance. | PMID:25312646 | Molecular and cellular biology |
| 2022 | High | EWSR1-ATF1 displays a distinct DNA binding pattern that requires the EWSR1 domain and promotes ATF1 retargeting to new distal enhancer sites, leading to chromatin activation and establishment of a 3D regulatory network controlling oncogenic and differentiation gene signatures. EWSR1-ATF1 depletion reconfigures 3D connectivity and activates neural crest developmental programs. | PMID:35477713 | Nature communications |
| 2019 | Medium | ATF1 facilitates cell proliferation and promotes CRC xenograft growth by affecting cell apoptosis. Two risk variants in the ATF1 promoter and first intron facilitate a promoter-enhancer interaction mediated by SP1 and GATA3, upregulating ATF1 expression. ChIP-seq shows ATF1 activates a subset of target genes including BRAF, NRAS, MYC, BIRC2, and MAML2 related to apoptosis, Wnt, TGF-β, and MAPK pathways. | PMID:31204011 | American journal of human genetics |
| 2019 | High | EWS/ATF1 binds cell type-specific enhancer regions in CCS cells; epigenetic silencing at these enhancers induces senescence and inhibits CCS cell growth through altered EWS/ATF1 binding. EWS/ATF1 expression induces oncogene-induced senescence in most cell types but prevents it in sarcoma-permissive cells, and Tppp3-expressing cells in peripheral nerves are identified as a cell-of-origin. | PMID:31488818 | Nature communications |

## Citations

- PMID:10567368
- PMID:10574952
- PMID:10945975
- PMID:11313922
- PMID:11464282
- PMID:11909979
- PMID:12414794
- PMID:15491278
- PMID:1655749
- PMID:17071615
- PMID:17565989
- PMID:18579531
- PMID:21098035
- PMID:22479460
- PMID:23281395
- PMID:25312646
- PMID:31204011
- PMID:31488818
- PMID:35477713
- PMID:7753552
- PMID:8401579
- PMID:8414969
- PMID:8524640
- PMID:8887554
- PMID:9016641
- PMID:9018131
- PMID:9398163
- PMID:9489722
- PMID:9569031
