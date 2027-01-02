# EIF1AD contacts in the human late pre-40S particle

In 6ZXG, 28 modeled EIF1AD residues lie within 4 Å of 17 different 18S rRNA nucleotides. The measurement uses deposited non-hydrogen atom centers in EIF1AD (author chain j, polymer entity 35) and the RNA (author chain 2, polymer entity 1). The entity filter excludes magnesium ions with the same author chain as the RNA. These distances describe the deposited cryo-EM model and do not measure affinity. [PDB 6ZXG](https://www.rcsb.org/structure/6ZXG)

Download the [coordinate file](https://files.rcsb.org/download/6ZXG.cif.gz) and run `python measure_rna_contacts.py 6ZXG.cif.gz` with Biopython, NumPy and SciPy. The script prints each unique residue–nucleotide pair in author numbering.
