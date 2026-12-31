# SPATA21 EF-hand loop comparison

Use the repository's locked Python environment and the PANTHER 19.0 tree, alignment and full-sequence database installed by `just fetch-panther-release`. Run `just loops` in this directory for the human-reference calculation and `just rat-control` for the independent coordinate check. Compare either TSV with `loops.tsv`.

The reference intervals come from the first and last predicted calcium ligands in UniProt Q7Z572 (268–279) and Q68A65 (481–492). The script requires each reference residue to occupy an unambiguous alignment column. Output preserves gaps and reports the aligned amino acids in reference-column order. Insertions between those columns are outside the comparison.
