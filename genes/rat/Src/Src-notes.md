# Src (rat) review notes

## Session 1 (initial review)

- Fetched with `just fetch-gene rat Src`; UniProt Q9WUD9 (SRC_RAT, RGD:620795, GeneID 83805)
  confirmed. 272 GOA rows. Literature synthesis in `Src-deep-research-manual.md` (no
  deep-research API available).
- Most cached papers are abstract-only; full text available for PMID:10884433, 19230846,
  19736311, 19948503, 20167931, 20356829, 20380727, 26026271, 28220894 and 19193640.
- Core picture: myristoylated SH3-SH2-kinase non-receptor tyrosine kinase
  [source: file:rat/Src/Src-uniprot.txt "Non-receptor protein tyrosine kinase which is activated following engagement of many different classes of cellular receptors"]; at the plasma membrane and
  focal adhesions it relays integrin, RTK and GPCR (angiotensin II) signals; in neurons it is
  anchored to the NMDA receptor complex and up-regulates NMDA channel activity
  [source: PMID:9005855 "the endogenous tyrosine kinase Src was shown to regulate the activity of NMDA channels"].
- Decisions:
  - Kinase MF rows (protein kinase / kinase / protein tyrosine kinase activity) MODIFY to
    GO:0004715 non-membrane spanning protein tyrosine kinase activity, the core MF.
  - Bare protein binding rows REMOVE, except PMID:8849729 (SH2 binds Pyk2 pTyr402) ->
    phosphotyrosine residue binding and PMID:16352297 (SH3 binds Cav1.2 alpha1c) ->
    transmembrane transporter binding.
  - Generic CC (membrane, cell junction, anchoring junction, actin-based cell projection)
    MODIFY to plasma membrane / focal adhesion / cell-cell junction / podosome.
  - IEP rows on CC terms (glutamatergic synapse, postsynaptic specialization from
    PMID:14529711) get WRONG_EVIDENCE_CODE source defects (CHECK); the location itself is
    supported by the IDA rows from the same paper.
  - Several IEP "response to X" / proliferation rows rest on expression or activation
    correlation only: MARK_AS_OVER_ANNOTATED.
  - PMID:2462872 (PC12 growth cones) curated to dendritic growth cone / dendritic filopodium;
    PC12 neurites are not dendrites -> MODIFY to growth cone with source defect, filopodium
    row UNDECIDED.
  - PMID:10698670 (testicular Src) curated to mitochondrion-derived vesicle: not supported
    by abstract -> UNDECIDED with CHECK defect.
  - PMID:9227431 DNA biosynthetic process -> MODIFY to positive regulation of DNA
    biosynthetic process (Src is a signalling kinase, not a DNA synthesis enzyme).
  - GO:0030331 carries an "obsolete" prefix in the GOA label, but OLS and the local GO build
    still list "nuclear estrogen receptor binding" as live; kept as non-core.
- NEW: GO:2000310 regulation of NMDA receptor activity (IDA, PMID:9005855). Src catalyses the
  regulatory phosphorylation itself, so it passes the participation test. Comparator check
  (QuickGO, GO:2000310 exact, 42 rows): the regulator kinase DAPK1 (IMP, mouse) and the
  scaffold Dlg4 (IMP, rat) carry the term, so regulatory kinases of the receptor are within
  GO convention; Fyn does not carry it, which is an absence rather than a contrary convention.
- PMID:19193640 (annexin 2 and v-Src) read in full; concerns viral Src in Rat-1 cells; used
  only as context.

## PACAP38 and laminin signaling

- PACAP38 supplies a named receptor pathway [source: PMID:18541665 "Pituitary adenylate cyclase-activating polypeptide 38 (PACAP38) is a potent neuropeptide that acts through G-protein-coupled receptors."] (abstract). Figure 5A establishes the c-Src step in PC6 cells [source: PMID:18541665 "Consistent with a role for Src signaling in PACAP38-mediated Rin activation, expression of a dominant inhibitory Src mutant (DN-Src [Src K296R/Y528F ]) suppressed PACAP38-mediated Rin activation, while expression of an activated Src (CA-Src [Src Y529F ]) mutant alone resulted in strongly elevated Rin-GTP levels in PC6 cells (Fig. 5A )."] (Results). The neurite endpoint used PP2 [source: PMID:18541665 "Furthermore, treatment with the Src inhibitor PP2 (10 μM), but not with the inactive PP3 isomer (10 μM), potently inhibited PACAP38-mediated Rin activation (Fig. 5B ). Src inhibition also disrupted PACAP38-dependent neurite elongation (Fig. 5C ). However, PP2 treatment did not inhibit Rin Q78L -mediated (Fig. 5D ) neurite outgrowth, suggesting that Src functions as an upstream regulator of Rin."] (Results). GO:0007218 preserves pathway participation while the contribution of c-Src alone to neurite growth remains open.
- The muscle paper identifies the cell line [source: PMID:18044967 "The mouse C2C12 myogenic cell line was obtained from the American Type Culture Collection (Rockville, MD)."] (Methods) and measures syntrophin phosphorylation after separate kinase knockdowns [source: PMID:18044967 "In Fig. 3D , the phosphorylation of syntrophin also was significantly blocked by c-Src and c-Fyn siRNA but the effect is only partial, perhaps because neither siRNA completely blocks its corresponding kinase (left panel)."] (Results). The authors identify the limit on assigning the Rac1 response to rat Src [source: PMID:18044967 "Thus, whether it is c-Src or c-Fyn which normally initiates this signaling is unclear."] (Discussion).
