# RSMC contacts with 28S rRNA in human pre-60S state F′

The coordinate depositors are Zhang, Y. and Gao, N. (mmCIF field `_audit_author.name`). The deposited structure model is revision 2.0 (2026-07-01). [PDB:8INF](https://doi.org/10.2210/pdb8INF/pdb) · [PMID:37491604](https://pubmed.ncbi.nlm.nih.gov/37491604/)

In PDB 8INF model 1, RSMC (E9PRG8) is label chain FB, author chain 1, and 28S rRNA is label chain F, author chain 2.

Reanalysis of PDB 8INF found 57 distinct RSMC residue–28S nucleotide pairs with heavy atoms less than 4 Å apart, including RSMC Arg70 and 28S G207.

The pairs span 35 protein residues and 31 RNA residues. This review counted positive-occupancy atoms in the two polymers, including modified nucleotides. Restricting the calculation to standard ATOM records omits the Arg23 contact with 2′-O-methyladenosine 4571. These counts are calculated from the deposited coordinates.

To reproduce, save the [archived coordinate file](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/in/pdb_00008inf/pdb_00008inf_xyz_v2-0.cif.gz) as `8INF.cif.gz` and run `python check_8inf.py 8INF.cif.gz` with Biopython, NumPy and SciPy. The SHA-256 of the uncompressed mmCIF is `01748b5b24eecafe14973322edc561159b49bad67f26c8fdf08db43db3d012ac`.
