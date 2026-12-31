# LEFTY2 (O00292) curation notes

Gene: LEFTY2 / EBAF / LEFTA / LEFTYA / TGFB4 (HGNC:3122). UniProt O00292, 366 aa
precursor, secreted. TGF-beta superfamily, Lefty subclass. 2 isoforms
(O00292-1 displayed; O00292-2 lacks 94-127). Campaign: LIGANDS_IN_SIGNALING (b11).

## Key point: NODAL ANTAGONIST (see LEFTY1 notes)

Like LEFTY1, LEFTY2 is a secreted feedback **antagonist** of Nodal signalling, not
an agonist ligand. It inhibits Nodal by binding Nodal and the EGF-CFC co-receptor
Cripto (TDGF1)/Cryptic, preventing Nodal–activin-receptor complex assembly
"Two modes by which Lefty proteins inhibit nodal signaling" (PMID:15062104) (Chen & Shen 2004). Agonist MF terms (cytokine activity GO:0005125, growth factor activity
GO:0008083) are over-annotations from agonist paralogs. Correct MF: nodal binding
(GO:0038100) + protein sequestering activity (GO:0140311); role = negative
regulation of nodal signaling pathway (GO:1900108). No GO:0048018 row in GOA (so
campaign decision-4 N/A). Note: GO:0038102 activin receptor antagonist activity was
NOT used - its definition requires binding the receptor, whereas Lefty sequesters
the Nodal ligand and the EGF-CFC co-receptor (maintainer correction, mirrors the
INHA review's GO:0140311 treatment).

## UniProt-grounded facts
- FUNCTION: "Required for left-right (L-R) asymmetry determination of organ systems
  in mammals. May play a role in endometrial bleeding." [O00292 CC:FUNCTION]
- SUBCELLULAR LOCATION: "Secreted." [O00292 CC]
- SIMILARITY: "Belongs to the TGF-beta family." [O00292 CC]
- DISEASE: Left-right axis malformations (LRAM) [MIM:601877], ECO:0000269|PubMed:10053005.
- TISSUE SPECIFICITY: "Mesenchymal cells of the endometrial stroma."; transiently
  expressed before/during menstrual bleeding (hence EBAF = endometrial
  bleeding-associated factor).
- AltName "Transforming growth factor beta-4 / TGF-beta-4".

## Left-right determination — disease evidence (core)
[source: PMID:10053005 "Analysis of 126 human cases of LR-axis malformations showed one nonsense and one missense mutation in LEFTY A"] (Kosaki 1999 abstract) [source: PMID:10053005 "Both mutations lie in the cysteine-knot region of the protein LEFTY A, and the phenotype of affected individuals is very similar to that typically seen in Lefty1-/- mice with LR-axis malformations"] (LEFTY A = LEFTY2 = ebaf). So human LEFTY2 LOF
causes LR axis malformations → LEFTY2 is a core determinant of left/right symmetry
(propose NEW GO:0007368; GOA currently has this only on LEFTY1).

## Localization rows
- extracellular region (IBA/IEA/Reactome TAS): secreted — ACCEPT.
- extracellular matrix (HDA PMID:23658023): LEFTY2 (as "TGF-β4") detected by
  MS in human PSF-derived ECM supporting hESC growth
  [PMID:23658023, proteomic table; not found word for word in our copy: LEFTY2TGF-β4 ... 16.7]. Secreted factor
  associating with ECM; peripheral → KEEP_AS_NON_CORE.
- platelet alpha granule lumen (TAS Reactome R-HSA-481007, Platelet
  degranulation): secreted factor stored in platelet alpha granules (alpha granules
  contain "growth factors"); peripheral → KEEP_AS_NON_CORE.

## Phylogeny (just phylo human LEFTY2; PANTHER 19.0, PTHR11848:SF232)
Same pattern as LEFTY1: cytokine activity IBA at the family root
(PTN000218063, seeds 9 paralogs, nearest 20% identity) and BMP signaling IBA
(PTN008528320, BMP-ligand seeds, nearest P18075 21% identity) are
over-annotations; A/P axis specification IBA (single mouse ortholog seed, 81% id)
KEEP_AS_NON_CORE.
