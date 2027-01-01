# Identifying tick symportin and its ribosomal protein cargo

From the repository root, run the comparison with the project Python environment and PANTHER 19 database installed.

~~~sh
uv run python modules/ixodes_syo1_import-source-analysis/compare.py
~~~

The UniProtKB 2026_04 query retrieves every taxon 6945 record in the symportin, uL18 and uL5 families, plus the named human and budding-yeast references. The archived PANTHER leaf and persistent identifier belong to the reference protein in that row. PTHR13347 has no IXOSC leaf in release 19. The current tick assignments use UniProt family calls, InterPro signatures and full-length global alignments to UniProt reference sequences (BLOSUM62, gap open −10, extension −0.5). Paired residues are alignment columns containing amino acids in both sequences.

The two tick uL5 records have different lengths and match human RPL11 at 153 of 178 paired residues each. They establish a candidate cargo class. The comparison does not distinguish their loci or identify an imported product.
