# Canonical sequence comparison for PfIspF

UniProt P62368 (3D7, entry 122) and P62369 (HB3, entry 85) match at all 240 residues. Their shared SHA-256 digest is `1721908ea6ad6f80f78907da3b2b972358fbfca4f8539d730b4ac3947ee23c2b`. [3D7 UniSave sequence](https://rest.uniprot.org/unisave/P62368?format=fasta&versions=122) · [HB3 UniSave sequence](https://rest.uniprot.org/unisave/P62369?format=fasta&versions=85)

Run `python3 compare_sequences.py` from this directory. The script retrieves those two entry versions, verifies each accession, compares the canonical amino-acid strings, and hashes the sequence bytes without a trailing newline.
