# PTHR13832: metal-binding motifs in the TAB1 clade

`motif_check.py` reads the PANTHER 19.0 tree and alignment of PTHR13832 from the local
release database and compares two metal-binding motifs of the PPM (PP2C) fold between
the TAB1 clade (PTN007625279, Eumetazoa, 26 leaves) and its sister clade, the PPM1L
clade (PTN000353615, Bilateria, 31 leaves). The motifs are located in human PPM1L
(Q5SGD2) as DGHGG at 128-132 and DGLWD at 302-306; every other row is read at the same
alignment columns and reported in its own numbering. The raw output is
`motif_check.out`.

## Findings

- Every member of the PPM1L clade has DGHGG and DGLWD intact.
- In the TAB1 orthologs of bony vertebrates (node PTN002675954, 18 leaves) the first
  Asp of the DGHGG motif is Asn in 17 of 18 rows (human TAB1 N69), and the His of the
  same motif is Tyr in 17 and Phe in 1 (human TAB1 Y71). Across the rest of the family
  that Asp is Asp in 1898 of 1965 rows.
- The invertebrate and early-chordate members of the TAB1 clade (sea squirt,
  amphioxus, sea urchin, insects, Daphnia, sea anemone, Trichoplax; 8 rows) keep Asp
  at that position in 6 of 8 rows and His in 5 of 8.
- The last Asp of the DGxxD motif is Lys in 22 of the 26 TAB1-clade rows (human TAB1
  K294), but that column varies across the family (Asp in 1176 of 1965 rows, then Glu,
  Gln and Lys), so it does not by itself separate active from inactive members.

## Reading

Human TAB1 was shown to have no detectable phosphatase activity and to lack several
residues needed for binding the two metal ions (PMID:16879102). The substitution of
the family-invariant DGHGG Asp is shared by all bony-vertebrate TAB1 orthologs, so the
loss of the phosphatase active site is a property of node PTN002675954, not of the
human protein alone. The invertebrate members of the TAB1 clade keep that Asp and
His; whether they are active phosphatases has not been tested, and this analysis
cannot settle it.

The role of the DGHGG Asp as the ligand that bridges the two metal ions comes from
the PP2Calpha crystal structure (PMID:9003755), whose cached copy is abstract only;
this analysis rests on the conservation pattern, not on that assignment.
