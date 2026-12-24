# Manual literature and family synthesis for L. major P84066

Automated Perplexity deep research was unavailable for `LEIMA P84066`, so this
file records the manual synthesis used for the review.

## Identity and structure

UniProtKB:P84066 is the reviewed L. major ATD-like protein. The entry
records TriTrypDB accessions including `LmjF.34.3360`, a solved 1.93 A PDB
structure `1TC5`, and membership in PTHR10472:SF1, the D-aminoacyl-tRNA
deacylase 2 branch of the DTD/ATD aminoacyl-tRNA deacylase family.

PMID:29410408 is the key cached full-text paper for the SF1 ATD branch. It did
not assay recombinant L. major P84066, but it identified the P84066 crystal
structure as Leishmania ATD, found that LmATD superposes on mouse ATD with an
RMSD of 1.29 A over 148 C-alpha atoms, and reported that LmATD has the
cross-subunit Gly-transPro active-site motif characteristic of ATD rather than
the Gly-cisPro selector of canonical DTD1 enzymes.

## PTHR10472 and missing IBA

P84066 is in the local PTHR10472 reviewed-entry inventory as a member of
PTHR10472:SF1, while Q4Q1E7 is the L. major canonical DTD1 paralog in
PTHR10472:SF5. The cached PAINT slice places `GO:0051500`
D-tyrosyl-tRNA(Tyr) deacylase activity and `GO:0006399` tRNA metabolic process
at the PTHR10472 family root. `just paint-losses LEIMA P84066` reported no
IRD/IKR loss but also reported that P84066 is not a leaf in the cached
PANTHER tree, so the missing family-root rows are recorded as candidate
PAINT/GO-Central scope questions rather than as a disagreement with PAINT.

## Existing annotations

- `GO:0002161` aminoacyl-tRNA deacylase activity: accept. P84066 is an
  ATD-like DTD fold protein, but its exact aminoacyl-tRNA substrate has not
  been assayed.
- `GO:0051499` D-aminoacyl-tRNA deacylase activity: keep as non-core. The
  family-level PAINT D-tyrosyl-tRNA(Tyr) row supports retained D-aminoacyl
  hydrolysis, but L. major already has the canonical Q4Q1E7 DTD1 paralog.
- `GO:0106074` aminoacyl-tRNA metabolism involved in translational fidelity:
  accept. DTD/ATD aminoacyl-tRNA deacylases perform direct editing reactions on
  mischarged tRNAs.
- `GO:0005737` cytoplasm: keep as non-core. UniProt infers cytoplasm by
  similarity, but no direct P84066 localization assay resolves the endogenous
  parasite compartment.

## Open questions

The exact L. major substrate is open. PMID:29410408 showed mouse ATD can
hydrolyze D-tyrosyl-tRNA(Tyr) and Gly-tRNA(Gly), and human, mouse, chicken and
zebrafish ATDs preferentially hydrolyze the AlaRS error product
L-Ala-tRNA(Thr)(G4.U69). Because LmATD was used only as a structural homolog,
P84066 should not be assigned `GO:0051500` or `GO:0106105` as core functions
until the Leishmania enzyme or a closer kinetoplastid ortholog has been tested
directly.
