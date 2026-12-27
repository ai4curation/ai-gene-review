# Reproduce the spinach bS18–16SS rRNA contact

Run `just results` from this directory. It uses Biopython 1.85 from the repository lockfile and downloads the deposited mmCIF. For an offline run, use `just results /path/to/5X8P.cif.gz`. `just measure` prints the same result to standard output. [Coordinate archive](https://files.rcsb.org/download/5X8P.cif.gz)

The script selects the two residues named in the report using model 1 and author chain and residue identifiers. It verifies the entry and residue identities, compares every pair of modeled heavy atoms in those residues, and reports the closest pair and its Euclidean distance in ångströms. The source is a spinach chloroplast ribosome. The poplar assignment is inferred from the conserved protein family. [Ahmed et al., PMID 28582576](https://pubmed.ncbi.nlm.nih.gov/28582576/) · [PDB 5X8P](https://www.rcsb.org/structure/5X8P)

SHA-256 of the decompressed mmCIF used here is `c6b030925a64ed95a130963a6e7d3150815a677a3d9dbac4a5cb74547096d1c3`.
