# LEFTY1 (O75610) curation notes

Gene: LEFTY1 / LEFTYB / LEFTB (HGNC:6552). UniProt O75610, 366 aa precursor,
secreted. Member of the TGF-beta superfamily, Lefty subclass. Campaign:
LIGANDS_IN_SIGNALING (batch 11).

## Key point: Lefty is a NODAL ANTAGONIST, not an agonist ligand

LEFTY1 and LEFTY2 are divergent secreted TGF-beta-family proteins that do **not**
bind-and-activate a signalling receptor. They are feedback **antagonists** of the
Nodal pathway. Two documented (non-exclusive) molecular modes:
- binding Nodal directly, and
- binding the EGF-CFC co-receptor Cripto (TDGF1) / Cryptic, blocking assembly of
  the Nodal–activin-receptor complex.
"Two modes by which Lefty proteins inhibit nodal signaling" (PMID:15062104) (Chen & Shen 2004) [source: PMID:15062104 "Lefty can inhibit signaling by Nodal but not by Activin or TGFbeta1, which are EGF-CFC independent"] (Lefty inhibits Nodal via interaction with EGF-CFC coreceptors). Reactome models this as "LEFTY binds the EGF-CFC coreceptor in the
NODAL ... pathway" (R-HSA-1181351, R-HSA-1433617 Regulation of signaling by NODAL).
Consequently, agonist-ligand MF terms (cytokine activity GO:0005125, growth factor
activity GO:0008083) are over-annotations propagated from agonist paralogs; the
correct molecular functions are **nodal binding (GO:0038100)** and **protein
sequestering activity (GO:0140311)**, with the role captured as **negative
regulation of nodal signaling pathway (GO:1900108)**.

Note on MF choice (maintainer correction): GO:0038102 "activin receptor antagonist
activity" was initially considered but its OLS definition requires interacting with
an activin receptor complex to block the agonist. Lefty does NOT bind the receptor;
the two-modes paper shows it sequesters the Nodal ligand and the EGF-CFC co-receptor
(Cripto), so GO:0038102 is mechanistically wrong and is not used. GO:0140311 protein
sequestering activity (binding a protein to prevent it interacting with other
partners) correctly captures Lefty sequestering Nodal/Cripto, mirroring the INHA
review's treatment of activin antagonism. GO:0038103 and GO:1900146 are OBSOLETE
(checked via OLS). GO:0140311, GO:0038100 and GO:1900108 are current.

## UniProt-grounded facts
- FUNCTION: "Required for left-right axis determination as a regulator of LEFTY2
  and NODAL." [O75610 CC:FUNCTION]
- SUBCELLULAR LOCATION: "Secreted." [O75610 CC]
- SIMILARITY: "Belongs to the TGF-beta family." [O75610 CC]
- Signal peptide 1-21; propeptide 22-76 (or to 135, second R-X-X-R site 132-135);
  chain 77-366; cystine-knot disulfides; N-glyc at 158. PE 1 (protein level).

## Left-right axis determination (core developmental process)
[source: PMID:10053005 "Two family members, Lefty1 and Lefty2, are expressed exclusively on the left side of the mouse embryo by 8.0 days post coitum"] (Kosaki 1999 abstract) [source: PMID:10053005 "mice homozygous for a Lefty1 null allele manifest LR malformations and misexpress Lefty2"]. Lefty1-/- mice show LR malformations (bilateral expression of
left-side genes). Core process = determination of left/right symmetry (GO:0007368,
already annotated ISS). Heart morphogenesis and A/P axis specification are
downstream/secondary developmental consequences (non-core).

## Phylogeny (just phylo human LEFTY1; PANTHER 19.0, PTHR11848:SF257)
- cytokine activity (IBA PTN000218063): node is the FAMILY ROOT (duplication node
  before Eumetazoa, 823 leaves); seeds are 9 paralogs, nearest at 19% identity.
  Agonist-ligand function placed at the superfamily root → over-annotation for a
  derived antagonist.
- BMP signaling pathway (IBA PTN008528320): seeded by BMP ligands (nearest P18075,
  22% identity); over-propagation onto a Nodal-branch antagonist.
- extracellular region (IBA): secreted — sound, ACCEPT.
- A/P axis specification (IBA PTN000218066): single mouse ortholog seed (82% id) →
  plausible secondary developmental role, KEEP_AS_NON_CORE.

## No GO:0048018 receptor-ligand-activity row exists in GOA for LEFTY1 (so the
campaign's decision-4 does not apply). The IEA GO:0005160 (TGF-beta receptor
binding, from the Lefty-specific LRDF signature IPR003942) is corrected to the
ligand-binding MF GO:0038100 (nodal binding); the inhibitory MF is GO:0140311
protein sequestering activity.
