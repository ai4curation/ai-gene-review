# fosB (Q81EF2) versus the crystallized B. cereus FosB (Q739M9)

## Question

The biochemical and structural work on "FosB from Bacillus cereus" (FosB-Bc;
PMID:24004181, which prepared its plasmid as in PMID:23030527; also PMID:36525630)
does not name the strain in its text. The FosB-Bc crystal structures of PMID:24004181
(PDB 4JH1-4JH9) map in RCSB/SIFTS to Q739M9, FosB of B. cereus ATCC 10987 (BCE_2111),
not to this entry, Q81EF2 of B. cereus ATCC 14579 (BC_2027). The UniProt entry Q739M9
lists these and later FosB structures (8DTD, 8E7Q, 8E7R, 8G7F-8G7H); Q81EF2 has no PDB
cross-reference. How close are the two proteins, and are
the residues the structures identify as functional conserved?

## Method

`compare_fosb_homolog.py` fetches both sequences from UniProt REST, confirms that
both are 138 residues (so they compare without gaps), counts identical positions and
reports the residues at the positions named in PMID:24004181. Run with
`python compare_fosb_homolog.py`; the output is saved in `output.txt`.

## Result

Q81EF2 and Q739M9 are both 138 residues long and share 122/138 identical positions
(88.4% ungapped identity). The 16 differences are conservative or surface
substitutions (for example 3R>N, 47I>V, 60V>I, 130D>E, 131E>D).

Every residue PMID:24004181 assigns a role in the active site is conserved in Q81EF2:
the metal ligands His7, His66 and Glu115, Tyr39 (about 3.3 A from the L-cysteine
sulfur) and Asn50.

## Interpretation

The activity measured on Q739M9 (Mn2+-activated bacillithiol- and L-cysteine-dependent
fosfomycin thiol transfer, kinetic preference for bacillithiol, Zn2+ inhibition) can be
transferred to Q81EF2 by sequence similarity (ISS), with the same metal-coordination
and active-site residues. It is not direct evidence on Q81EF2; no publication reports an
assay of the ATCC 14579 protein.
