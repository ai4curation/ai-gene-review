# C-terminal comparison of human UBAP1 and UBAP1L

From the repository root with the PANTHER 19.0 release database installed, run `uv run python genes/human/UBAP1L/UBAP1L-bioinformatics/map_triplets.py`. The script scans the final 125 residues of each tracked canonical UniProt sequence for `[LM]G[FY]` and maps every match to unambiguous, one-based columns in the PTHR15960 alignment.

Q9NZ09 UBAP1: MGY (402–404), MGF (470–472).

F5GYI3 UBAP1L: LGY (282–284), MGF (351–353).

PANTHER 19.0 PTHR15960 columns 347–349 align UBAP1 MGY with UBAP1L LGY. Columns 381–383 align their MGF motifs.

The first triplet differs by a methionine-to-leucine substitution. These sequence matches locate the variants relative to the alignment. They do not establish a ubiquitin contact or count UBA repeats.

The four output records are in [triplets.txt](triplets.txt). Columns give the accession, gene, PANTHER leaf, triplet, canonical residue range and one-based alignment columns.
