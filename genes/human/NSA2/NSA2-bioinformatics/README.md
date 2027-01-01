# Measure NSA2–RNA contacts

Download the gzipped coordinate file from https://files.rcsb.org/download/8FKR.cif.gz and run `just contacts /path/to/8FKR.cif.gz` here. The script declares its Python dependencies. It accepts author chain identifiers and an optional distance cutoff. Its default is 4 Å. The resulting TSV can be compared directly with `contacts.tsv`.

The reference run used SHA256 `a0d4ab673493178f953223c412490080b34d1042d199a7029374a054d54e262a` for the compressed coordinates, model 1 and nonhydrogen atoms with positive occupancy. Bio.PDB selects the highest-occupancy alternative for disordered atoms. Each contacting nucleotide or amino acid is counted once per chain pair.
