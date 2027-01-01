# HBEGF curation notes

UniProt: Q99075 (HBEGF_HUMAN). HGNC:3059. 208 aa precursor. Batch 8 of LIGANDS_IN_SIGNALING.

## Summary of biology

HBEGF encodes proheparin-binding EGF-like growth factor (proHB-EGF), an EGF-family ligand.
It is a single-pass type I transmembrane precursor (signal 1-19; extracellular 20-160;
TM 161-184; cytoplasmic tail 185-208; EGF-like domain 104-144). Membrane-anchored proHB-EGF
is cleaved by metalloproteases (ADAM-family sheddases) to release the soluble ~20 kDa mature
growth factor (chain 63-148) into the extracellular space, while the C-terminal fragment is
internalised. Both the shed soluble ligand and the uncleaved membrane form (juxtacrine) are
biologically active.

Core activity: an activating ligand of the EGFR family. HB-EGF binds EGFR/HER1 with higher
affinity than EGF and also binds and activates ERBB4/HER4; signalling proceeds through EGFR
and ERBB4 homo/heterodimers (including ERBB2-containing heterodimers), driving receptor
dimerisation, autophosphorylation and downstream RAS-ERK and PI3K-AKT signalling. It is a
potent mitogen for fibroblasts, smooth muscle cells and keratinocytes (a far more potent SMC
mitogen than EGF) and a chemotactic factor; required for normal cardiac valve formation and
heart function; roles in wound healing, tumour growth and angiogenesis.

Distinctive non-ligand features:
- Strong **heparin binding** (the "HB" in HB-EGF): heparin/heparan-sulfate proteoglycans act as
  co-receptors and modulate activity; the heparin-binding region is an N-terminal Lys/Arg-rich
  stretch absent from EGF.
- The membrane-anchored pro-form is the **diphtheria toxin receptor (DT-R)**: DT binds the
  EGF-like domain of proHB-EGF; CD9 (a TM4/tetraspanin) associates with proHB-EGF and
  up-regulates both its mitogenic and DT-binding activities. This is a real host-pathogen role
  (non-core), captured in GOA by the Reactome DT-uptake / endocytic-vesicle rows.

## Key literature (cached publications)

- [source: PMID:1840698 "This heparin-binding EGF-like growth factor (HB-EGF) binds to EGF receptors on A-431 epidermoid carcinoma cells and smooth muscle cells, but is a far more potent mitogen for smooth muscle cells than is EGF"] — discovery; macrophage-secreted, mitogen for fibroblasts and SMC; "macrophage-mediated cellular proliferation".
- [source: PMID:8702723 "EGF, TGF-alpha, AR, and HB-EGF all stimulated qualitatively similar patterns of erbB family receptor tyrosine phosphorylation and coupling to physiologic responses"] — HB-EGF activates erbB-family RTKs (receptor ligand activity, RTK activator, EGFR signalling). full_text_available: false.
- [source: PMID:9135143 "HB-EGF is not only a ligand for HER1, as previously reported, but for HER4 as well"] and [source: PMID:9135143 "it is a potent chemotactic factor for cells overexpressing HER4"] — ERBB4/HER4 binding and activation; chemotaxis via PI3K; HB-EGF binds HER1 or HER4 but not HER2/HER3 alone. Abstract only.
- [source: PMID:28988771 "The high-affinity ligands are EGF, transforming growth factor-α (TGFα), betacellulin (BTC), and heparin binding EGF-like growth factor (HB-EGF), which bind cell surface EGFR"] — HB-EGF is a high-affinity EGFR ligand; dimer-stabilisation study. full_text_available: true.
- [source: PMID:10749879 "proHB-EGF has the property of binding to diphtheria toxin (DT), serving as the specific receptor for DT"] and [source: PMID:10749879 "CD9 ... is physically associated with proHB-EGF at the cell surface and up-regulates both mitogenic and DT binding activities of proHB-EGF"]; the EGF-like domain of proHB-EGF is essential for CD9 up-regulation and DT binding. Abstract only.
- [source: PMID:8300582 "the sequences within HB-EGF mediating its interaction with heparin are located primarily in a stretch of 21 amino acids characterized by a high content of lysine and arginine residues"] — heparin-binding domain mapping (IMP heparin binding).
- [source: PMID:12070119 "no effects were observed on the binding of (125)I-PDGF-AA or (125)I-heparin-binding epidermal growth factor (EGF)-like growth factor (HB-EGF) to HASMCs"] and [source: PMID:12070119 "Adiponectin also reduced PDGF-AA-stimulated or HB-EGF-stimulated ERK phosphorylation"] — HB-EGF binds and signals (ERK) in human aortic SMC (growth factor activity IDA).
- [source: PMID:12743035 "stimulation with TPA resulted in ectodomain cleavage of both EGF-like growth factor precursors"] (proTGF-α and proHB-EGF) and [source: PMID:12743035 "the expression and cell surface localization of these ligands were confirmed by flow cytometry using ectodomain-specific antibodies"] — proHB-EGF cell-surface localisation and shedding to extracellular space (full text; note the paper's main finding is a specific role for AR, not HB-EGF, in GPCR-EGFR transactivation).
- [source: PMID:15289334 "a significant amount of pro-HB-EGF remains uncleaved on the cell surface"] — cell-surface pro-form; s-HB-EGF drives tumour growth and angiogenesis.
- [source: PMID:15389565 "The proHB-EGF is shed by specific metalloproteases, releasing the N-terminal fragment into the extracellular space as a soluble growth factor (HB-EGF) and the C-terminal fragment (HB-EGF-C)"] — type I TM protein; shedding; C-terminal fragment internalised to centrosome/nucleus.
- [source: PMID:17655843 "This effect is abolished by heparin-binding-EGF neutralization"] — HB-EGF shedding mediates α2A-adrenoceptor→EGFR transactivation, ERK/PI3K, wound healing/migration in intestinal epithelium (IMP for pos. reg. migration, PI3K/AKT, wound healing, EGFR signalling).
- [source: PMID:8347598 "HB-EGF is a recently identified, potent smooth muscle cell mitogen of macrophage origin. It is expressed in a highly regulated fashion in vascular endothelial and smooth muscle cells"] — gene structure/chr5; also notes proHB-EGF is the DT receptor. TAS source for muscle organ development (weakly supported; smooth-muscle context).
- [PMID:24008408] — CAP37/PKC-driven corneal epithelial chemotaxis; abstract does not foreground HB-EGF (IMP cell chemotaxis; full text not cached). Chemotaxis is an established HB-EGF function (PMID:9135143), so claim is correct even though this ref not fully verifiable here.
- [PMID:32814053] — large Y2H/interactome mapping of neurodegenerative-disease proteins; source of the GSN and FGFR3 bare protein-binding IPI rows (non-receptor / non-ligand partners, uninformative).

## PubMed queries run (2026-12-18, PubMed MCP)
- "HB-EGF cardiac valve heart development knockout" → PMID:17010937, 12621152, 15936750 (Hbegf-null heart valve/cardiac phenotype; background for cardiac role, not newly cited).
- "HB-EGF diphtheria toxin receptor EGF-like domain binding" → PMID:7836353 (DT binds EGF-like domain; in UniProt), 9659904 (DT-receptor fragment crystal; in UniProt), others.

## Annotation decisions (LIGANDS_IN_SIGNALING decision 4)

- EGFR-binding MF (GO:0005154) and protein-binding IPI rows whose partner is the signalling
  receptor (EGFR/P00533, ERBB4/Q15303) → MODIFY to GO:0048018 receptor ligand activity. Core MF
  child is GO:0008083 growth factor activity. IBA row gets propagation_review
  (TERM_SCOPING_PROBLEM, SUPPORTS_TRANSFER): node PTN000077690 correctly places EGFR engagement
  on EGF-family ligands; only the term is too narrow.
- Bare protein binding (GO:0005515) with uninformative partners GSN (P06396, intracellular) and
  FGFR3 (P22607, not an HB-EGF receptor; Y2H interactome hit) → REMOVE per protein-binding policy.
- GO:0030297 transmembrane receptor protein tyrosine kinase activator activity (IDA) is an
  activity (not a binding term) and describes HB-EGF activating EGFR/ERBB4 → ACCEPT.
- Heparin binding (GO:0008201) is a genuine, experimentally defined MF → ACCEPT; second core function.
- Extracellular region (GO:0005576) and plasma membrane (GO:0005886) rows → ACCEPT (soluble mature
  chain is secreted; pro-form is a type I membrane protein). cell surface (GO:0009986) → ACCEPT.
- Endocytic / clathrin-coated endocytic vesicle membrane (GO:0030666, GO:0030669) Reactome DT-uptake
  rows → KEEP_AS_NON_CORE (real DT internalisation route, non-core).
- EGFR / ERBB2-EGFR / ERBB2-ERBB4 signalling pathway (GO:0007173, GO:0038134, GO:0038135) and
  receptor ligand activity (GO:0048018) → ACCEPT (core). signal transduction (GO:0007165 TAS) →
  MODIFY to GO:0007173.
- Proliferation/migration/wound-healing/chemotaxis BP (GO:0008284 core; GO:0048661, GO:0051549,
  GO:0030335, GO:0051897, GO:0090303, GO:0060326, GO:0016477, GO:0030307, GO:0035313, GO:0007517) →
  ACCEPT GO:0008284 and GO:0048661 (curated SMC-mitogen function); the rest KEEP_AS_NON_CORE
  (true but peripheral/pleiotropic or broad electronic transfers).
- GO:0010561 negative regulation of glycoprotein biosynthetic process (IEA, single rat ortholog) →
  MARK_AS_OVER_ANNOTATED (obscure, uncharacterised electronic transfer).
- No phylo overrule performed: the only IBA actions are MODIFY (term scoping, node SUPPORTS_TRANSFER)
  and ACCEPT/KEEP_AS_NON_CORE, none of which require a REMOVE/over-annotated tree argument.
</content>
</invoke>
