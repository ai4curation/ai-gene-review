# Assignment of CNAG_00519 to the fungal Erg3 branch

H99 J9VLS4 and JEC21 Q5KNX1 have 310 identical residues across 328 paired positions. This alignment spans both proteins from end to end. The JEC21 leaf PTN000933291 and budding yeast Erg3 (P32353) both descend from PTN000221192 and PTN008528770. The former node carries GO:0050046, and the latter carries GO:0006696 in the PTHR11863 PAINT table.

| Reference protein | Length | Identical residues | Paired positions | Alignment score |
| --- | ---: | ---: | ---: | ---: |
| JEC21 Q5KNX1 | 328 | 310 | 328 | 1714 |
| JEC21 Q5KKN5 | 343 | 85 | 300 | 192.5 |
| JEC21 Q5KM26 | 346 | 84 | 264 | 127.5 |
| S. cerevisiae Erg3 (P32353) | 365 | 146 | 314 | 668.5 |
| S. cerevisiae Erg25 (P53045) | 309 | 80 | 260 | 168 |
| S. cerevisiae Sur2 (P38992) | 349 | 87 | 283 | 168.5 |

The comparison tests three alternatives within PTHR11863. The H99 sequence aligns best to the Erg3 representative in each comparison. PAINT annotates ancestral nodes of the JEC21 and budding yeast sequences. H99 J9VLS4 has no IBA row in its GOA snapshot.

Run `python compare.py /path/to/PANTHER19.0.sqlite` from this directory in the repository environment. The script reads the tracked H99 UniProt sequence and the ungapped reference sequences from the PANTHER 19.0 family. Each alignment is global with BLOSUM62, gap opening −10 and extension −0.5. The denominator excludes alignment columns containing a gap. The tree check uses the same release, and the ancestral assertions can be checked in `interpro/panther/PTHR11863/PTHR11863-paint.tsv`.
