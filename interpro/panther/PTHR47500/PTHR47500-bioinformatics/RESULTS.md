# Conservation of the SPATA21 EF-hand loop

Human SPATA21 residues 268–279 align as DVNGDGRVDFKD. The corresponding rat and mouse rows both read DVNGDGHVDFKD. These are three SF1 orthologs. In canonical human SPATA21 the predicted calcium-contact positions 268, 270, 272, 274 and 279 read D, N, D, R and D. The R/H difference is at loop position 7, where canonical EF hands coordinate through a backbone oxygen. Sequence compatibility supports a binding prediction without measuring calcium affinity or selectivity.

The 29 PANTHER 19.0 reference leaves span 14 species and four subfamilies. All 11 SF1, nine SF2 and five SF4 sequences retain Asp at both ends of the aligned interval. The four SF3 sequences end in Glu. One lancelet sequence has Gly at the first aligned position and a gap at position 6. This variation limits inference from the mammalian consensus to the whole family. A nonmatching loop alone cannot establish loss of binding.

## Reproduction checks

- The script takes a family, reference accession and residue range. Every sequence and alignment column comes from the retained release.
- The rat Q68A65 interval 481–492 independently resolves to the same columns as human Q7Z572 residues 268–279. The two outputs were byte-identical.
- Both recipes completed and their output matched the committed 29-row table in `loops.tsv`.
