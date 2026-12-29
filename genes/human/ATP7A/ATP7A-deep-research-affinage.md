---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP7A
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q04656
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 24
citation_count: 23
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP7A (human)

## Current model (mechanistic narrative)

ATP7A is a P1B-type copper-transporting ATPase that controls cellular copper homeostasis by both metalating cuproenzymes in the secretory pathway and effluxing excess copper across membranes [PMID:8589689, PMID:17009961]. Reconstituted full-length protein exhibits Cu(I)-dependent ATPase activity with strong positive cooperativity, forms a vanadate-sensitive phosphoenzyme intermediate, and mediates active ATP-dependent vectorial copper transport [PMID:17009961]. Under basal copper conditions ATP7A resides predominantly in the trans-Golgi network and constitutively cycles via the plasma membrane; elevated copper stimulates exocytic redistribution to the cell surface, and a C-terminal di-leucine motif (L1487/L1488) drives internalization through a Rac1-regulated, clathrin- and caveolae-independent endocytic route [PMID:9668172, PMID:10484781, PMID:12812980]. In polarized epithelia copper triggers relocation to the basolateral membrane via di-leucine and PDZ-type targeting signals, and in melanocytes ATP7A is delivered to melanosomes in a BLOC-1-dependent manner to supply copper to tyrosinase for melanin synthesis [PMID:15269005, PMID:18650808]. Its trafficking and stability are set by multiple partners: AP-1A confers TGN retention and sorting polarity, WW-PLEKHA/PDZD11 complexes drive anterograde targeting to the cell periphery for copper extrusion, and Akt2-mediated phosphorylation stabilizes the protein and promotes plasma-membrane translocation, whereas clusterin and COMMD1 independently route it to lysosomal and proteasomal degradation [PMID:22130675, PMID:29301787, PMID:34613798, PMID:38032054]. Beyond copper export, ATP7A supplies copper to secreted enzymes including SOD3 and lysyl oxidase family members (LOX/LOXL), supporting extracellular antioxidant defense and tumor-promoting LOX activity, and at the plasma membrane it binds VEGFR2 to limit autophagy-mediated VEGFR2 degradation and sustain angiogenesis [PMID:29301787, PMID:30890638, PMID:34035268]. Loss-of-function and mislocalizing mutations underlie disease: reduced functional ATP7A causes occipital horn syndrome and Menkes-spectrum defects, while the missense mutations T994I and P1386S shift ATP7A to the plasma membrane through impaired endocytic retrieval and aberrant p97/VCP interaction, causing ATP7A-related distal motor neuropathy [PMID:11431706, PMID:22210628].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005794 Golgi apparatus, GO:0005886 plasma membrane, GO:0031410 cytoplasmic vesicle, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-5653656 Vesicle-mediated transport, R-HSA-1643685 Disease, R-HSA-9612973 Autophagy, R-HSA-162582 Signal Transduction
- **partners:** COMMD1, CLU, AKT2, PDZD11, PLEKHA5, PLEKHA7, VEGFR2, VCP
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1995 | High | Gene amplification of ATP7A (MNK) in copper-resistant CHO cell variants is associated with increased MNK mRNA and protein (~178 kDa on SDS gels) and enhanced copper efflux, providing direct experimental evidence that ATP7A mediates transmembrane copper efflux. | PMID:8589689 | Human molecular genetics |
| 1998 | High | ATP7A (MNK) protein localizes primarily to the trans-Golgi network (TGN) under basal copper conditions and redistributes to the cytoplasm and plasma membrane upon elevated extracellular copper, returning to the TGN when copper is reduced; stable cDNA expression in CHO-K1 cells conferred copper resistance proportional to protein levels. | PMID:9668172 | Human molecular genetics |
| 1999 | High | ATP7A constitutively cycles via the plasma membrane even under basal copper conditions; elevated copper stimulates exocytic movement of ATP7A to the plasma membrane rather than reducing retrieval; a C-terminal di-leucine motif (L1487/L1488) functions as an endocytic signal required for internalization from the plasma membrane. | PMID:10484781 | Human molecular genetics |
| 1999 | Medium | In cells from brindled (Mo-br) and blotchy (Mo-blo) mouse mutants (models for Menkes disease and occipital horn syndrome), the Mnk protein shows altered intracellular localization and loss of copper-regulated redistribution; the severity of copper transport defect correlates with the amount of Mnk protein, its intracellular location, and its ability to redistribute in elevated copper. | PMID:10332039 | Human molecular genetics |
| 2001 | Medium | A frameshift mutation in ATP7A exon 23 producing a truncated protein lacking the di-leucine endocytic motif (L1487/L1488) results in occipital horn syndrome rather than classic Menkes disease, supporting that OHS results from lower levels of functional ATP7A and that ATP7A does not require the di-leucine motif for copper efflux per se. | PMID:11431706 | American journal of human genetics |
| 2003 | High | ATP7A internalization from the plasma membrane is independent of clathrin-mediated endocytosis (dominant-negative dynamin-I, dynamin-II, and Eps15 do not inhibit it) and caveolae-mediated uptake; internalization is inhibited by constitutively active Rac1 GTPase, defining a novel Rac1-regulated endocytic pathway for ATP7A. | PMID:12812980 | Human molecular genetics |
| 2004 | High | In polarized MDCK epithelial cells, ATP7A relocalizes from the Golgi to the basolateral membrane under elevated copper; N-terminal metal-binding sites are required for copper-regulated Golgi-to-plasma-membrane trafficking; a C-terminal di-leucine motif is critical for basolateral targeting; a putative PDZ target motif is required for basolateral membrane localization in elevated copper. | PMID:15269005 | American journal of physiology. Cell physiology |
| 2004 | Medium | ATP7A endocytosis in HeLa cells is not inhibited by dominant-negative dynamin or Eps15, but is inhibited by hypertonic sucrose, suggesting that MNK can utilize both clathrin-dependent and clathrin-independent endocytosis. | PMID:14977365 | Biometals |
| 2007 | High | Purified full-length human ATP7A (MNK) reconstituted into liposomes exhibits Cu(I)-dependent ATPase activity (K0.5 = 0.6 µM, Hill coefficient ~5.0), forms a vanadate-sensitive phosphoenzyme intermediate activated by Cu(I) (EC50 = 0.7 µM), and mediates active ATP-dependent vectorial 64Cu transport, demonstrating cooperative Cu(I) interaction in the sub-micromolar range. | PMID:17009961 | The Biochemical journal |
| 2007 | Medium | ATP7A has a role in axonal targeting and synaptogenesis: in the mottled brindled mouse model of Menkes disease, loss of ATP7A disrupts olfactory sensory neuron axonal projections, mitral/tufted cell dendritic growth, synapse integrity, and glomerular organization in the olfactory bulb, demonstrating a developmental requirement for ATP7A (and/or copper) in axon outgrowth. | PMID:17215139 | Molecular and cellular neurosciences |
| 2008 | High | ATP7A localizes to melanosomes in a BLOC-1-dependent manner in melanocytes, where it supplies copper to tyrosinase within melanosomes (not merely the TGN), enabling sustained tyrosinase activity and melanin synthesis; BLOC-1 subunit mutations disrupt this ATP7A localization and cause hypopigmentation. | PMID:18650808 | Nature |
| 2011 | High | Clusterin and COMMD1 independently interact with ATP7A and regulate its degradation: clusterin promotes ATP7A degradation via the lysosomal pathway, while COMMD1 promotes degradation via the proteasomal pathway; overexpression of either protein decreases endogenous ATP7A, and knockdown increases it. | PMID:22130675 | The Journal of biological chemistry |
| 2011 | High | Two ATP7A missense mutations causing distal motor neuropathy (T994I and P1386S) shift the steady-state distribution of ATP7A to the plasma membrane (exaggerated PM localization) due to impaired endocytic retrieval from the PM to the TGN; ATP7A(T994I) shows abnormal interaction with p97/VCP, and siRNA knockdown of p97/VCP corrects the mislocalization; ATP7A(P1386S) has destabilized insertion of the eighth transmembrane helix. | PMID:22210628 | Human molecular genetics |
| 2009 | Medium | ATP7A is a target gene of retinoic acid receptor beta2 (RARβ2) in neuroblastoma cells: RARβ2 overexpression upregulates ATP7A expression; RARβ2 siRNA blocks retinoid-induced ATP7A induction; forced downregulation of ATP7A reduces copper efflux and increases cell viability during retinoid treatment. | PMID:19127267 | British journal of cancer |
| 2017 | High | Akt2 (protein kinase B beta) binds ATP7A and phosphorylates it at Ser1424/Ser1463/Ser1466, promoting ATP7A protein stabilization (preventing ubiquitination/degradation) and translocation to the plasma membrane in vascular smooth muscle cells; this stabilization is required for full activation of extracellular SOD3 and protection against endothelial dysfunction in type 2 diabetes. | PMID:29301787 | Arteriosclerosis, thrombosis, and vascular biology |
| 2019 | High | ATP7A is required for the activity of LOX and LOXL (lysyl oxidase family) copper-dependent enzymes: siRNA silencing of ATP7A inhibits LOX activity in mammary carcinoma cells, resulting in loss of LOX-dependent focal adhesion kinase phosphorylation and reduced myeloid cell lung recruitment; ATP7A silencing also attenuates LOX activity and metastasis of Lewis lung carcinoma cells. | PMID:30890638 | Proceedings of the National Academy of Sciences of the United States of America |
| 2020 | Medium | Metallothioneins (MT-I and MT-II) regulate ATP7A trafficking: loss of MTs causes copper-dependent trafficking of ATP7A from the trans-Golgi complex; combined absence of ATP7A and MTs causes synthetic lethality due to extreme copper sensitivity; MTs and ATP7A compete with essential copper-dependent pathways under copper deficiency. | PMID:32398691 | Scientific reports |
| 2021 | High | Upon VEGF stimulation, ATP7A translocates from the TGN to the plasma membrane where it binds VEGFR2, preventing autophagy-mediated lysosomal VEGFR2 degradation by inhibiting the autophagic cargo adapter p62/SQSTM1 from binding ubiquitinated VEGFR2; loss of ATP7A in endothelial cells promotes VEGFR2 degradation and impairs angiogenesis. | PMID:34035268 | Nature communications |
| 2021 | High | PLEKHA5, PLEKHA6, and PLEKHA7 (WW-PLEKHAs) bind to PDZD11 through their WW domains; PDZD11 interacts with the C-terminus of ATP7A; WW-PLEKHAs recruit PDZD11 to distinct plasma membrane localizations and are required for efficient anterograde targeting of ATP7A to the cell periphery under elevated copper; loss of WW-PLEKHAs or PDZD11 impairs copper extrusion but does not affect ATP7A Golgi localization or copper-induced exit from Golgi. | PMID:34613798 | Molecular biology of the cell |
| 2023 | High | The adaptor protein-1 (AP-1) complex regulates ATP7A sorting polarity: upon pan-AP-1 knockout, ATP7A loses its trafficking polarity and localizes to both apical and basolateral surfaces under high copper; AP-1A specifically provides directionality and TGN retention for ATP7A; mass spectrometry identified AP-1 as a regulatory partner of ATP7A. | PMID:38032054 | Journal of cell science |
| 2022 | Medium | Protein kinase D (PKD) phosphorylates ATP7A/ATP7B, and PKD inhibition reduces PKD-mediated phosphorylation of ATP7A, leading to enhanced proteasome-mediated degradation of ATP7A; proteasome inhibitor (MG132) reverses the PKD inhibitor effect, indicating phosphorylation by PKD is required for ATP7A stability. | PMID:35908410 | Cancer treatment and research communications |
| 2017 | Medium | ATP7A is required for influenza A virus replication: knockdown of ATP7A significantly reduced polymerase activity in a minigenome assay and impaired authentic viral RNA synthesis and nucleoprotein/matrix protein accumulation in infected cells. | PMID:28115001 | Virology journal |
| 2009 | Medium | ATP7A downregulation in macrophages by siRNA attenuates cell-mediated LDL oxidation and decreases expression and enzymatic activity of cytosolic phospholipase A2 alpha (cPLA2α); ATP7A transcriptionally regulates cPLA2α promoter activity; cPLA2α overexpression increases LDL oxidation, which is blocked by co-administration of ATP7A siRNA. | PMID:19965596 | Journal of lipid research |
| 2017 | High | ATP7A protein is markedly downregulated in vessels from type 2 diabetes mellitus patients and mouse models; in VSMCs, Akt2 promotes ATP7A stabilization by preventing ubiquitination/degradation and promotes its translocation to the plasma membrane; ATP7A overexpression rescues reduced SOD3 activity in Akt2-/- VSMCs. | PMID:29301787 | Arteriosclerosis, thrombosis, and vascular biology |

## Citations

- PMID:10332039
- PMID:10484781
- PMID:11431706
- PMID:12812980
- PMID:14977365
- PMID:15269005
- PMID:17009961
- PMID:17215139
- PMID:18650808
- PMID:19127267
- PMID:19965596
- PMID:22130675
- PMID:22210628
- PMID:28115001
- PMID:29301787
- PMID:30890638
- PMID:32398691
- PMID:34035268
- PMID:34613798
- PMID:35908410
- PMID:38032054
- PMID:8589689
- PMID:9668172
