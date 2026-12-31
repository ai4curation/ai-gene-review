# TEK (TIE2, angiopoietin-1 receptor) review notes

## Literature search scope

No provider deep-research file exists for TEK in this campaign; the notes below are
my own. Sources read (2026-12-11): every PMID cited in TEK-goa.tsv as cached in
publications/ (abstract-only for most; full text for PMID:15851516, 19167335,
19451274, 19922791, 28620713, 32822567, 19079259). I did not run a separate
literature search: the GOA rows already cite the primary papers on the ligands,
structures, signalling outputs and disease genetics of TEK.

## Key facts with provenance

- TEK is an endothelial receptor tyrosine kinase; ANGPT1 is its activating ligand
  [source: PMID:8980223 "Although Angiopoietin-1 binds and induces the tyrosine phosphorylation of TIE2, it does not directly promote the growth of cultured endothelial cells."].
- ANGPT2 is context dependent: an agonist when ANGPT1 is absent and an antagonist of
  ANGPT1 when it is present [source: PMID:19223473 "Here we show that Ang2 functions as an agonist when Ang1 is absent but as a dose-dependent antagonist when Ang1 is present."]. TIE1 association with TEK decides whether ANGPT2 acts as agonist
  [PMID:22342979; PMID:17054925]. ANGPT4 (human) is an agonist [PMID:15284220].
- Structure: ANGPT2 binds the tip of the TEK Ig/EGF arrowhead, and all angiopoietins
  are thought to bind the same way [PMID:16732286].
- Location-dependent signalling: ANGPT1 bridges TEK in trans at cell-cell contacts
  (with VE-PTP, AKT, quiescence) or locates TEK at cell-matrix contacts (ERK,
  migration) [PMID:18425120; PMID:18425119].
- VE-PTP (PTPRB) associates with and restrains TEK [source: PMID:19451274 "Vascular endothelial protein tyrosine phosphatase (VE-PTP) is an endothelial-specific receptor-type tyrosine phosphatase that associates with Tie-2 and VE-cadherin."].
- Disease: activating germline and somatic TEK mutations cause venous malformations
  [PMID:8980225; PMID:19079259]; loss-of-function variants cause primary congenital
  glaucoma via Schlemm's canal hypoplasia [PMID:27270174].

## Review decisions worth flagging

- No ligand-named receptor MF term exists for the angiopoietin receptor (GO has only
  GO:0048014 Tie signaling pathway). GOA uses GO:0004714, which I accept; the two
  GO:0019199 rows are refined to GO:0004714.
- Agonist/antagonist handling: ANGPT1 and ANGPT2 protein-binding rows are both MODIFYed
  to growth factor binding; binding does not say whether the ligand activates, and
  GO has no annotation for TEK that would encode ANGPT2's antagonism. Recorded as a
  suggested question rather than a term.
- PTPRB (VE-PTP) protein binding rows: MODIFY to protein phosphatase binding.
- GO:0005856 cytoskeleton (IEA from UniProt subcellular location) is marked
  over-annotated: TEK colocalises with actin stress fibres but is a transmembrane
  receptor.
