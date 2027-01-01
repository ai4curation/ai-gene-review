# PTHR13832: metal-site residues in the TAB1 clade

`motif_check.py` reads the PANTHER 19.0 tree and alignment of PTHR13832 from the local
release database and the UniProt features of two proteins from the EBI Proteins API.
It compares the TAB1 clade (PTN007625279, Eumetazoa, 26 leaves) with its sister clade,
the PPM1L clade (PTN000353615, Bilateria, 31 leaves); the script prints the tree
relation rather than assuming it, and both clades sit directly below the duplication
node PTN008551921. The raw output is `motif_check.out`.

## Which residues, and where their roles come from

UniProt annotates four manganese ligands in human PPM1L (Q5SGD2): D128 and G129 of
the DGHGG motif, D302 and D342. These are by similarity (ECO:0000250) to the ligands
of human PP2Calpha (PPM1A, P35813: D60, G61, D239, D282), which UniProt takes from
the crystal structure (PMID:9003755, PDB 1A6Q). PPM1A is in PANTHER family PTHR47992,
not PTHR13832, so it supplies the roles but is not in this alignment. The script also
reads the His of the DGHGG motif (PPM1L H130), which UniProt does not annotate as a
ligand. Every other row is read at the same alignment columns as PPM1L and reported in
its own numbering. The cached copy of PMID:9003755 is abstract only; it states that
the PP2C catalytic domain binds two manganese ions but does not list the ligands.

## Findings

- The 30 members of the PPM1L clade aligned at these columns keep Asp at D128, D302
  and D342 and His at H130. The platypus fragment F7F2D9 has no residue aligned to the
  DGHGG motif.
- All 18 TAB1 orthologs of bony vertebrates (node PTN002675954) lack the first Asp or
  the His of the DGHGG motif, or both. The Asp is Asn in 17 of 18 (human TAB1 N69;
  Xenopus laevis A0A1L8GGZ6 has Asp), and the His is Tyr in 17 and Phe in 1 (human
  TAB1 Y71). Outside the TAB1 clade that Asp is Asp in 1898 of 1965 rows and Asn in
  only 2; the His is His in 1594, Phe in 269 and Tyr in only 9.
- At the other two ligand columns all 18 have Glu for the D302 ligand (human TAB1
  E290; Asp in 1853 of the other 1965 rows) and none has a residue aligned to the D342
  ligand, a column where 151 of the other 1965 rows also have none.
- The 8 invertebrate and early-chordate members of the TAB1 clade (sea squirt,
  amphioxus, sea urchin, insects, Daphnia, sea anemone, Trichoplax) are mixed: Asp at
  the DGHGG position in 6 of 8, His in 5 of 8, both in 4 of 8.

- The controls of the review's `residue_sites` entry are read at the same columns.
  PPM1G (O15355) has D60, G61, H62, D441 and D496, and PPM1F (P49593) has D198, G199,
  H200, D360 and D404, so the positions stated for the two positive controls are the
  aligned residues, not only residues of the right identity. TAB1 (Q15750), the
  negative control, has N69, G70, Y71, E290 and nothing aligned to the D342 ligand.

## Reading

Human TAB1 has no detectable phosphatase activity and lacks several residues needed
for binding the two metal ions (PMID:16879102). The substitutions at the DGHGG Asp and
His are shared by every bony-vertebrate TAB1 ortholog, so the loss of the active site
is a property of node PTN002675954, not of the human protein alone. The invertebrate
members are mixed and untested, and this analysis cannot say whether they are active.

The argument rests on substitutions co-occurring, in one clade with a measured loss of
activity, at positions that are conserved across the rest of the family, not on the
exact role of each residue. The ligand roles are UniProt's transfer from PP2Calpha, and
the His has no annotated role.

An earlier version of this analysis read the last Asp of the DGxxD motif (PPM1L D306)
as a metal ligand. UniProt annotates the first Asp of that motif (D302) instead, so the
column was replaced.
