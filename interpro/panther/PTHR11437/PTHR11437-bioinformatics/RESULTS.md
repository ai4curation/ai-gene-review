# PTHR11437: the ribonuclease A catalytic triad across the family

Two scripts, both reading the PANTHER 19.0 release database already cached on the
machine. Neither contacts the network and neither hardcodes a result.

- `tree_nodes.py` (output in `tree_nodes.out`) prints every internal node of the
  PTHR11437 tree with its event, taxon, leaf count and subfamily composition, then
  every leaf with its parent node and subfamily.
- `catalytic_residues.py` (output in `catalytic_residues.out`) locates the three
  catalytic residues in human RNASE1 (P07998), maps them to alignment columns and
  reports the residue each of the 203 leaves carries at those columns, in that
  protein's own numbering.

## How the three positions were located

The ribonuclease A active site is His12, Lys41 and His119 in the mature bovine
numbering used throughout the literature. The script finds them in P07998 by local
sequence motif rather than by an assumed offset: `QHMD` for His12, `CKPVNTF` for
Lys41, `HFDA` for His119. In P07998 these resolve to positions 40, 69 and 147 of
the full precursor, which is the mature numbering plus the 28-residue signal
peptide, and to alignment columns 37, 65 and 142.

Those three columns are then read for every leaf. The anchor residues were checked
independently against the cached release: P07998 40/69/147 = H/K/H, and for the
other cited proteins P10153 position 42 = H and P03950 position 37 = H. The offset
from the mature His12 of RNase A is not constant across the family, because the
signal peptides differ in length and some members carry an N-terminal extension:
the catalytic histidine is His15 of mature P10153 and His13 of mature P03950. That
is why the residues are read off the alignment column rather than by applying one
offset to every sequence.

## What the tally says

`catalytic_residues.out` ends with three summaries. The first counts, per
subfamily, the leaves carrying all three residues. The second splits the rest into
leaves carrying a substitution at one or more positions and leaves that align to
none of the three columns. The third groups the subfamilies.

Of the seventeen subfamilies:

- Five keep the triad in every leaf: SF4 (18/18), SF25 (3/3), SF60 (19/19),
  SF62 (3/3), SF66 (2/2).
- Six keep it in most leaves: SF3 (21/24), SF10 (25/28), SF24 (22/23), SF31 (8/9),
  SF53 (12/14), SF65 (6/7).
- Five have a substitution at one or more positions in every leaf: SF11 (0/7),
  SF14 (0/16), SF20 (0/10), SF22 (0/9), SF63 (0/9). These are the
  reproductive-tract RNase-like proteins 9 to 13.
- One, SF61, has no call in either of its two leaves.

## The no-call caveat

A zero in the first tally does not by itself mean catalytic loss. A leaf scores
zero when its residues are substituted and also when nothing in it aligns to the
catalytic columns, and those are different claims: the first is evidence of loss,
the second is absence of evidence. The second tally separates them, and the
distinction decides the reading of exactly one subfamily.

SF61's two leaves, chimpanzee A0A2K6I215 and gorilla G3QR85, read
`His12=gap Lys41=gap His119=gap`. They are short predicted entries in the
Homininae node PTN007505720, and no residue aligned. Read from the first tally
alone, SF61 looks like a sixth dead subfamily and a candidate for a further PAINT
pruning of GO:0004540; read correctly it supports nothing either way, which is why
the review asserts nothing about it. Every leaf of the five genuinely dead
subfamilies, by contrast, carries at least one real substitution: SF20 has no gaps
at all, and in SF11, SF14, SF22 and SF63 the gapped leaves still show Pro, Ile,
Val, Glu or Phe at the other positions.

The same conflation survives in milder form inside the second tally's first
count, which holds every leaf that is neither wholly intact nor wholly uncalled.
Three leaves there keep both residues they align to and are unaligned only at
His119: cat A0A2I2UVI5 (SF31), pig A0A5G2R360 and horse F7ATC2 (SF53). The
script now lists them below the tally so they are not read as substitutions.
These three are in fact every non-intact leaf of those two subfamilies, SF31's
one and SF53's two, so neither carries a substitution anywhere: both are
conserved as far as they align. None of the three is cited in the review, which
reports both subfamilies only as intact in most leaves, SF31 8 of 9 and SF53 12
of 14, so no verdict rests on the distinction here.

## What this supports and what it does not

This is conservation, not measurement. An intact triad means the site is present,
not that the protein was assayed; angiogenin keeps the triad and cleaves RNA only
weakly. The analysis is used in the review to judge where PAINT's prunings of
GO:0004540 sit, which is a question about which leaves retain the site, and not to
assert activity for any leaf that has not been assayed.
