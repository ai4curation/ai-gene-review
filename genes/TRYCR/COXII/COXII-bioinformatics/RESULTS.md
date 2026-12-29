# Strain attribution of the edited COXII transcript

Kim et al. deposited the Tulahuen cDNA as L22643. The archived record identifies its source with the qualifier `/strain="Tulahuen"`. Run the following in the project environment from the repository root. The script uses the archived ENA flat file and the reviewed UniProt sequence in this gene directory. [ENA L22643.1](https://www.ebi.ac.uk/ena/browser/view/L22643.1)

```sh
python genes/TRYCR/COXII/COXII-bioinformatics/check_translation.py
```

```text
L22643.1 strain = Tulahuen
CDS 13..645, translation table 4
Position 186: GCA (A)
Protein length: 210 residues
Matches AAA16806.1: True
Matches P98023: True
```

Figure 1 identifies the cDNA as Tulahuen. Figure 2 and the Discussion compare it with genomic sequences from Y and Corpus Christi. The authors report that the latter two have identical predicted amino acid sequences in the compared region and differ from Tulahuen at position 186. Taken with Ala186 in the deposited Tulahuen cDNA, this places Pro186 in Y and Corpus Christi. The paper names L22643 as its sequence accession. The archived PIR entry A49872 is also labeled Tulahuen and has Ala186. The suggested identifiers B49872 and C49872 did not resolve in NCBI Protein. The strain assignment for the other two samples comes from the paper. [Primary study](https://doi.org/10.1016/S0021-9258(17)42243-5) · [PIR A49872](https://www.ncbi.nlm.nih.gov/protein/A49872)
