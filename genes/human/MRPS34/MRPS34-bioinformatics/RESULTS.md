# MRPS34 structural and phylogenetic evidence

## Human ribosome contacts

PDB 3J9M assigns mS34 to P82930, author chain A0 and label chain CC. Its Tyr136 hydroxyl lies 2.64 Å from the phosphate OP2 of C705 in the 12S rRNA. Its Arg99 NH2 lies 2.65 Å from A1527 O3′. The protein atoms use canonical P82930 numbering, and the RNA uses deposited author numbering. The script checks the PDBe chain and sequence mapping and measures non-hydrogen atoms in model 1. These coordinates locate the interface. Assessing individual side-chain energetics requires other evidence. [PMID:25838379](https://pubmed.ncbi.nlm.nih.gov/25838379/) · [Deposited structure](https://www.rcsb.org/structure/3J9M) · [Contact results](structure.txt)

From this directory, run the following command with the project environment. The uncompressed mmCIF used here has SHA-256 digest `40247a658d68a4c6100420bf020e87da04ec402c8904dff66a19c1a5e883b93f`.

```sh
python structure.py > structure.txt
```

## PANTHER 19.0

The release tree has one subfamily. Its two root branches contain 32 animal leaves and one Dictyostelium leaf. The script locates the mouse and human Leu68 in the same alignment column and counts every residue at human positions 68, 99 and 136. Supply the PANTHER 19.0 SQLite database produced by the project importer. [Tree membership and alignment counts](family.txt)

```sh
python family.py /path/to/PANTHER19.0.sqlite > family.txt
```

## Localization, donor and event records

The tables extraction reads MitoCoP Table S1 and the Dictyostelium Tables S7 and S8 directly from the authors’ workbooks. It checks each row's accession. The participant extraction follows the Reactome event to the physical entity for MRPS34 in the 28S subunit. The mappings extraction reads the HPA location and reliability, Ensembl one-to-one orthology and QuickGO experimental donor rows. The location extraction selects the complete SL-0173 external2go mapping. [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Dictyostelium Table S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC9118663.1/mmc7.xlsx) · [Dictyostelium Table S8](https://pmc-oa-opendata.s3.amazonaws.com/PMC9118663.1/mmc8.xlsx)

```sh
python records.py tables > tables.tsv
python records.py participants > participants.tsv
python records.py mappings > mappings.tsv
python records.py location > location.tsv
```
