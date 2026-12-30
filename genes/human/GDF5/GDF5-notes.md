# GDF5 (human, P43026) curation notes

GDF5 = Growth/Differentiation Factor 5, a.k.a. CDMP-1 (cartilage-derived morphogenetic protein 1),
BMP-14, radotermin. TGF-beta/BMP superfamily ligand, PANTHER PTHR11848 (TGF-BETA FAMILY),
subfamily PTHR11848:SF44. Reviewed as batch 10 of LIGANDS_IN_SIGNALING ("BMP/GDF ligands II"),
mirroring genes/human/TGFB1 and following project decision 4 (receptor-specific binding MF →
GO:0048018 receptor ligand activity; core MF = GO:0005125 cytokine activity).

## Protein architecture (UniProt P43026)
- 501-aa precursor: signal peptide 1-27; large propeptide/proregion 28-381 (PRO_0000033912);
  mature chain 382-501 (PRO_0000033913). Cystine-knot cytokine fold; disulfide-linked homodimer.
  [source: file:human/GDF5/GDF5-uniprot.txt "Homodimer; disulfide-linked"] (FT lines)
- The ~354-residue proregion folds as a monomeric, intramolecular-disulfide-stabilised domain and
  is homologous to the TGF-beta1 LAP [source: PMID:25174448 "In the absence of the mature part, the proregion folds reversibly to form a monomeric polypeptide that is stabilized by an intramolecular disulfide bond"].

## Core function (receptor binding, signalling)
- UniProt FUNCTION: "Growth factor involved in bone and cartilage formation." During cartilage
  development, "positively regulates differentiation of chondrogenic tissue through its binding of
  high affinity with BMPR1B and of less affinity with BMPR1A, leading to induction of
  SMAD1-SMAD5-SMAD8 complex phosphorylation and then SMAD protein signaling transduction"; and
  "negatively regulates chondrogenic differentiation through its interaction with NOG".
- GDF5 signals via BOTH BMP type I receptors but chondrogenesis is "exclusively mediated through
  BMPR-IB" [source: PMID:19229295 "GDF-5-mediated signal transduction involves both BMP type I receptors, BMPR-IA and BMPR-IB"] [source: PMID:19229295 "In BMPR-IB, a loop within the ligand-binding epitope functions similar to a latch allowing high-affinity binding of GDF-5"]. Crystal structures: GDF-5:BMPR-IB (PMID:19229295),
  GDF5R57A:BMPR-IA (PMID:21543859).
- Type II receptor: knuckle epitope binds BMPR2 (and ActRII/ActRIIB). "Antagonists such as noggin
  counteract BMP signaling by covering the ligand's BMP type I (BMPRI) and type II (BMPRII, ActRII,
  ActRIIB) interaction sites"; GDF5-S94N "exhibits impaired binding to BMPRII causing alleviated
  Smad and non-Smad signaling and reduced chondrogenic differentiation" [PMID:21976273].
- IntAct partners (GOA IPI): O00238 = BMPR1B, P36894 = BMPR1A, Q13873 = BMPR2 (all signalling
  type I/II ser/thr-kinase receptors → decision 4 MODIFY to GO:0048018); Q13253 = NOG (secreted
  antagonist); P35555 = FBN1, P35556 = FBN2 (ECM fibrillins); P43026 = self (homodimer). Confirmed
  by UniProt INTERACTION/SUBUNIT block.

## Noggin antagonism / disease
- Many GDF5 disease variants map to the receptor-interaction site and alter receptor affinity or
  noggin sensitivity: L441P inactivating (BDA2/AMD2B/SYNS2), R438L gain-of-function (SYM1B/SYNS2)
  [source: PMID:16127465 "Here we describe 2 mutations in growth and differentiation factor 5 (GDF5) that alter receptor-binding affinities"]. SYNS2 S94N/N475S etc. confer noggin resistance.
- Disease spectrum (UniProt): AMD2A/2B/2C (acromesomelic dysplasias; Grebe/Hunter-Thompson/Du Pan),
  BDA2, BDA1C, BDC, SYM1B, SYNS2, OS5 (osteoarthritis susceptibility via 5'UTR polymorphism).

## Expression / matrix
- CDMP-1 originally cloned from articular cartilage; cartilage-restricted, "predominantly found at
  the stage of precartilaginous mesenchymal condensation and throughout the cartilaginous cores of
  the developing long bones" [PMID:7961761]. Also chondrodysplasia gene [PMID:8589725].
- Propeptide complex docks on fibrillin microfibrils: "the N-terminal end of fibrillin-1 serves as
  a universal high affinity docking site for the propeptides of BMP-2, -4, -7, and -10 and GDF-5";
  "These data implicate the fibrillin microfibril network in the extracellular control of BMP
  signaling" [PMID:18339631]. → explains the FBN1/FBN2 GO:0005515 rows (matrix targeting, not a
  receptor activity; removed as bare protein binding).
- Peripheral roles: corneal stromal expression, GDF-5 inhibits corneal epithelial/stromal
  proliferation [PMID:9950587]; rat-ortholog electronic transfers add neuronal survival/
  differentiation, mechanical-stimulus response and bone-remodeling ossification (all KEEP_AS_NON_CORE).
- UniProt "Cell membrane" subcellular location rests on the LPS-receptor cluster paper
  (PMID:11276205; GDF5/CXCR4/HSP90AA1/HSPA8 on monocytes) → GO:0005886 plasma membrane KEEP_AS_NON_CORE.

## Review decisions (summary)
- Receptor-binding MF rows (GO:0005102 signaling receptor binding; GO:0005515 IPI with BMPR1A/1B/2;
  GO:0036122 BMP binding IPI with BMPR1A/1B/2) → MODIFY to GO:0048018 (decision 4). Specific child
  activity (cytokine activity GO:0005125) kept on its own rows / as the core MF.
- Bare GO:0005515 with non-receptor partners FBN1, FBN2, NOG → REMOVE (protein-binding policy).
  Noggin biology captured by GO:0032331 (KEEP_AS_NON_CORE); fibrillin biology is a propeptide/matrix
  property, peripheral.
- Growth factor activity (GO:0008083, IEA) → KEEP_AS_NON_CORE: GDF5 is a genuine mitogen
  (chondro/osteogenic growth promotion), so the term is true but non-core; the core ligand MF is
  cytokine activity (GO:0005125) on its own rows. (Batch rule: KEEP_AS_NON_CORE for the mitogenic
  ligands, MARK_AS_OVER_ANNOTATED for the non-mitogenic/antagonistic ones; no convention-only MODIFY.)
- GO:0007179 TGF-beta (SMAD2/3) receptor signaling pathway TAS → MODIFY to GO:0030509 BMP signaling
  pathway: GDF5 signals via the BMP branch (SMAD1/5/8), not canonical TGFBR/SMAD2-3. GO:0007179 is a
  sibling of BMP signaling under GO:0141091, not an ancestor (confirmed via OLS ancestors of GO:0030509).
- GO:0007178 cell surface receptor protein ser/thr kinase signaling pathway → ACCEPT: aligned with the
  siblings (BMP15/GDF9/GDF10), it is a respectably specific signalling-mode term for a TGF-beta-family
  ligand (not a membrane-style umbrella), so it is kept rather than marked TOO_GENERAL. GO:0090092
  (broad ARBA regulation term) → TOO_GENERAL (positive regulation of BMP signaling asserted on its own row).
- Core chondrogenic/SMAD/BMP rows (GO:0030509, GO:0060391, GO:0032332, GO:0060591, GO:0030513) → ACCEPT.
- GO:0042802 identical protein binding (homodimer) → KEEP_AS_NON_CORE.
- No IBA row is REMOVEd/MARK_AS_OVER_ANNOTATED, so `just phylo` was not required.

## Ontology checks run (OLS MCP)
- GO:0008083 and GO:0005125 share identical ancestors; both children of GO:0048018 receptor ligand
  activity (via signaling receptor activator activity) → siblings.
- GO:0030509 BMP signaling pathway ancestors include GO:0007178 (cell surface receptor protein
  ser/thr kinase signaling pathway) and GO:0141091 (TGF-beta receptor superfamily signaling
  pathway), NOT GO:0007179.

## PubMed / tool queries run
- Reviewed only cached publications/PMID_*.md (all 11 cited PMIDs present); full text available for
  PMID:24098149 and PMID:21543859, others abstract-only. No new PMIDs needed to be fetched.
- OLS getAncestors for GO:0008083, GO:0005125, GO:0030509.
- IntAct partner identities cross-checked against the UniProt INTERACTION and SUBUNIT blocks.
