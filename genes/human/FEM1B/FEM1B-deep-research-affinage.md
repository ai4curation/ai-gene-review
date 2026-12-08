---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FEM1B
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q9UK73
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 17
citation_count: 17
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for FEM1B (human)

## Current model (mechanistic narrative)

FEM1B is the substrate-recognition subunit of a CRL2 (Cullin 2-RING) E3 ubiquitin ligase that selects substrates by binding C-terminal degrons and targets them for polyubiquitination and proteasomal degradation [PMID:38670995, PMID:34994556]. It recognizes C-degrons terminating in proline through a bipartite mechanism that engages both the C-terminal proline and an upstream aromatic residue, and cryo-EM structures show that the ligase assembles as a dimer whose neddylation state controls activation and substrate turnover [PMID:38670995]. Substrate recognition can be conditional: FEM1B reads a heme-formed degron on the transcription factor BACH1, coupling redox state to BACH1 degradation and thereby tuning expression of ferroptosis-protective genes such as SLC7A11 [PMID:42086045], and it engages the reductive-stress factor FNIP1 through a binding surface that includes Cys186 [PMID:34994556]. Through its VHL-box, FEM1B binds and ubiquitylates the transcription factor Gli1 to suppress an oncogenic Gli1 autoregulatory loop [PMID:24076122], an axis exploited in colorectal chemoresistance and in skeletal stem cell quiescence where reduced FEM1B stabilizes Gli1 [PMID:38187042, PMID:40016417]. Additional characterized substrates include the autophagy regulator SMCR8 [PMID:33892462], the histone mRNA factor SLBP [PMID:39140134], and Ankrd37 [PMID:21723927]. Beyond its ligase activity, FEM1B associates with chromatin and is required for Rad9 loading and CHK1 (Ser345) activation during replication stress [PMID:19330022], and it promotes TRAIL-induced extrinsic apoptosis by downregulating TRAF2 and upregulating TRAIL-R2 [PMID:40392678]. FEM1B abundance is itself controlled by RACK1-stimulated ubiquitination [PMID:19855191], by METTL3/m6A-dependent mRNA destabilization [PMID:40016417], and by a programmed stop-codon-readthrough event that produces an unstable extended isoform [PMID:39140134]. A de novo gain-of-function variant, p.Arg126Gln, causes aberrant FEM1B activation and a syndromic neurodevelopmental disorder, with delayed neuronal migration and patient-cell oxidative stress and type I interferon induction [PMID:38465576].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016874 ligase activity, GO:0060090 molecular adaptor activity, GO:0140299 molecular sensor activity
- **localization:** GO:0005783 endoplasmic reticulum, GO:0005694 chromosome, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-5357801 Programmed Cell Death, R-HSA-73894 DNA Repair, R-HSA-74160 Gene expression (Transcription), R-HSA-8953897 Cellular responses to stimuli
- **partners:** FNIP1, BACH1, GLI1, SMCR8, SLBP, ANKRD37, RACK1, TRAF2
- **complexes:** CRL2 (Cullin 2-RING) E3 ubiquitin ligase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2024 | High | CRL2FEM1B recognizes C-degrons containing a C-terminal proline via a bipartite mechanism that engages both the C-terminal proline and an upstream aromatic residue. Cryo-EM structures revealed the dimeric assembly of the complex and distinct dimerization states of unmodified vs. neddylated CRL2FEM1B, uncovering NEDD8-mediated activation. In vitro ubiquitination and cell-based assays confirmed that polyubiquitination and protein turnover depend on both FEM1B-degron interactions and the dimerization state. | PMID:38670995 | Nature communications |
| 2022 | High | A covalent ligand EN106 targets C186 of FEM1B and disrupts recognition of the reductive-stress substrate FNIP1. EN106 can be used as a FEM1B recruiter in PROTAC degraders (e.g., EN106-JQ1 degrades BRD4; EN106-dasatinib degrades BCR-ABL), establishing C186 as part of the natural E3 ligase–substrate binding site. | PMID:34994556 | Journal of the American Chemical Society |
| 2021 | Medium | CRL2FEM1B recognizes the C-degron of the SMCR8 isoform (an autophagy regulator). Crystal/structural data of FEM1B bound to the SMCR8 C-degron provided mechanistic insight into substrate recognition and regulation of SMCR8 lifetime. | PMID:33892462 | Biochemical and biophysical research communications |
| 2026 | High | CRL2FEM1B recruits the transcription factor BACH1 for ubiquitin-mediated degradation by recognizing a degron directly formed by the redox-sensing molecule heme. By degrading BACH1 in response to heme, CRL2FEM1B modulates transcription of ferroptosis-protective genes (e.g., SLC7A11). Loss of CRL2FEM1B stabilizes BACH1 and sensitizes lung tumor cells to ferroptosis inducers. | PMID:42086045 | Molecular cell |
| 2009 | Medium | FEM1B interacts with CHK1 (identified by yeast two-hybrid) and is required for chromatin loading of Rad9 and activation of CHK1 (Ser345 phosphorylation) in response to replication stress. FEM1B associates with chromatin (shown by fractionation), and FEM1B depletion by siRNA impairs ATR activity and sensitizes cells to replication block, phenocopying CHK1 loss. | PMID:19330022 | Oncogene |
| 2009 | Medium | RACK1 co-immunoprecipitates with endogenous FEM1B in metastatic colon cancer cells, stimulates FEM1B ubiquitination, and downregulates FEM1B protein levels. The N-terminal region of FEM1B is sufficient for RACK1 association. RACK1 knockdown elevates FEM1B and induces apoptosis, which is suppressed by blocking FEM1B upregulation. | PMID:19855191 | Cancer biology & therapy |
| 2013 | Medium | Fem1b directly binds Gli1 (mammalian homolog of nematode TRA-1) via its VHL-box, promotes Gli1 ubiquitylation, suppresses Gli1 transcriptional activity, and attenuates an oncogenic Gli1 autoregulatory loop in cancer cells. These effects are dependent on the VHL-box motif of Fem1b. | PMID:24076122 | Biochemical and biophysical research communications |
| 2011 | Medium | Mouse Fem1b binds Ankrd37 (identified by yeast two-hybrid and co-IP), facilitates nuclear translocation of Fem1b in co-transfected cells, and targets Ankrd37 for ubiquitin-mediated degradation in a Fem1b dose-dependent manner. | PMID:21723927 | Gene |
| 2010 | Medium | Fem1b protein is downregulated by the proteasome in malignant colon cancer cells; proteasome inhibitor treatment upregulates Fem1b protein, and antisense morpholino blockade of Fem1b upregulation suppresses the resulting apoptosis, demonstrating that Fem1b mediates proteasome inhibitor-induced apoptosis. | PMID:19908242 | Molecular carcinogenesis |
| 2004 | Medium | FEM1B interacts with PHTF1 via the ANK domain of FEM1B (N-terminus of PHTF1 is the binding region), shown by yeast two-hybrid, co-immunoprecipitation, and co-expression. PHTF1 recruits FEM1B to the endoplasmic reticulum membrane. | PMID:15601915 | Biology of reproduction |
| 2008 | Medium | Mouse Fem1b interacts with the homeodomain protein Nkx3.1 in GST pull-down and co-immunoprecipitation assays; both proteins are co-expressed in neonatal prostate and testis. Fem1b null mice (gene targeting) display defects in prostate ductal morphogenesis and secretory protein expression, similar to Nkx3.1 mutant phenotypes. | PMID:18816836 | Developmental dynamics |
| 2023 | Medium | miR-29a-3p downregulates FEM1B expression, leading to stabilization of Gli1 (a FEM1B ubiquitination target); reduced FEM1B levels are sufficient to confer oxaliplatin resistance in colorectal cancer cells, and GLI1 knockdown reverses this resistance, placing FEM1B upstream of Gli1 in a chemoresistance pathway. | PMID:38187042 | American journal of cancer research |
| 2025 | Medium | FEM1B enhances TRAIL-induced apoptosis through the extrinsic caspase-dependent pathway (activating caspase-3 and caspase-8, but not caspase-9). In T lymphocyte lines, FEM1B co-immunoprecipitates with TRAF2 and downregulates TRAF2, diminishing TRAF2's inhibitory effect on caspase-8. In monocyte lines, FEM1B upregulates TRAIL-R2 to promote TRAIL-induced apoptosis. | PMID:40392678 | FEBS open bio |
| 2025 | Medium | METTL3-mediated m6A modification reduces Fem1b mRNA stability in skeletal stem cells, causing lower FEM1B protein levels; reduced FEM1B in turn stabilizes Gli1, maintaining SSC quiescence. Genetic deletion of Mettl3 in murine SSCs elevates Fem1b and destabilizes Gli1, causing quiescence exit. | PMID:40016417 | The EMBO journal |
| 2024 | Medium | Stop codon readthrough (SCR) of FEM1B generates a C-terminally extended, highly unstable isoform. The 81-nt proximal 3'UTR serves as the cis-signal for SCR and encodes the degron responsible for instability of the SCR product. CRISPR deletion of this region increases FEM1B expression, reduces SLBP (a FEM1B-mediated degradation target), reduces replication-dependent histones, and causes cell cycle delay. | PMID:39140134 | Journal of cell science |
| 2005 | Medium | Mice with targeted inactivation of Fem1b (Fem1b-KO) display abnormal glucose tolerance due predominantly to defective glucose-stimulated and arginine-stimulated insulin secretion. Fem1b is expressed in pancreatic islet beta cells and non-beta cells and in INS-1E cells, implicating it in islet function. | PMID:16024793 | Molecular and cellular biology |
| 2024 | Medium | A de novo gain-of-function missense variant FEM1B p.Arg126Gln causes aberrant FEM1B activation. Overexpression of the Arg126Gln variant (but not wild-type) during mouse brain development (in utero electroporation) results in delayed neuronal migration. Patient cells exhibit oxidative stress and induction of type I interferon signaling. | PMID:38465576 | Genetics in medicine |

## Citations

- PMID:15601915
- PMID:16024793
- PMID:18816836
- PMID:19330022
- PMID:19855191
- PMID:19908242
- PMID:21723927
- PMID:24076122
- PMID:33892462
- PMID:34994556
- PMID:38187042
- PMID:38465576
- PMID:38670995
- PMID:39140134
- PMID:40016417
- PMID:40392678
- PMID:42086045
