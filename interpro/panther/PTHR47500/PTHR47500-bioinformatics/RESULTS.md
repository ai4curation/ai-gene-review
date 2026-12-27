# Conservation of the SPATA21 EF-hand loop

Human SPATA21 residues 268–279 align as DVNGDGRVDFKD. The corresponding rat and mouse rows both read DVNGDGHVDFKD. These are three SF1 orthologs. In canonical human SPATA21 the predicted calcium-contact positions 268, 270, 272, 274 and 279 read D, N, D, R and D. The R/H difference is at loop position 7, where canonical EF hands coordinate through a backbone oxygen. Sequence compatibility supports a binding prediction without measuring calcium affinity or selectivity.

The 29 PANTHER 19.0 reference leaves span 14 species and four subfamilies. All 11 SF1, nine SF2 and five SF4 sequences retain Asp at both ends of the aligned interval. The four SF3 sequences end in Glu. One lancelet sequence has Gly at the first aligned position and a gap at position 6. Glu at loop position 12 is the canonical bidentate ligand. Asp at the same position is also compatible with calcium coordination. Three complete SF3 loops retain the expected ligand pattern. The exception is BRAFL A0A9J7KQ83, with Gly at the first ligand position and a gap at position 6. No family member has a direct binding measurement in the evidence reviewed. [PROSITE EF-hand documentation](https://prosite.expasy.org/PDOC00018)

The single annotated human EF-hand corresponds to the second, consensus-matching rat motif. The rat and human aligned loops begin at residues 481 and 268 and end 193 and 190 residues before their respective C termini.

## Reproduction checks

- The script takes a family, reference accession and residue range. Every sequence and alignment column comes from the retained release.
- The rat Q68A65 interval 481–492 independently resolves to the same columns as human Q7Z572 residues 268–279. The two outputs were byte-identical.
- Both recipes completed and their output matched the committed 29-row table in `loops.tsv`.
