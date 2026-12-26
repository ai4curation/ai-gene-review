# Human mL37 evidence

In both 3J7Y and 7QI4, PDBe maps human MRPL37 (Q9BZE1) to author chain 5 and its paralog MRPS30/mL65 (Q9NP92) to chain s. Arg173 NH2 contacts phosphate OP1 of 16S rRNA A2395 in both structures. Across the full interface, 93 residue–nucleotide pairs in 3J7Y and 97 in 7QI4 lie within 4 Å. In 7QI4 the closest modeled mRNA atom is 70.76 Å from mL37. [Chain identities and primary citations](chains.tsv) · [Distances and residue pairs](structure.tsv)

Castello Table S1 row 299 identifies MRPL37 in the crosslinked HeLa sample. RBDmap Table S1 reports residues 234–242 as the observed peptide within the inferred region 234–249. The extract retains the distinction between high-confidence, candidate and input sheets. The MitoCoP extract includes the blank identification flag for canonical Q9BZE1. [Primary workbook rows and SHA-256 hashes](tables.tsv)

The release-19.0 alignment maps human Arg112, Arg173 and Gln384 to columns 103, 164 and 374. GenBank provides different coding intervals for the three sea anemone models. The Reactome event paths terminate at Q9BZE1 through the 39S complex R-HSA-5368233. [Alignment](family.tsv) · [Database, locus and GO mapping records](records.tsv) · [Participant paths](participants.tsv)

## Reproduction

Run from the repository root in the project environment. The structure script uses model 1, primary alternate conformations, heavy atoms and author numbering. It counts unique residue pairs with at least one heavy-atom distance at or below 4 Å. Each coordinate file is identified by its hash. The family script uses the project's PANTHER 19.0 reference release. The records and participant scripts query the databases directly.

```sh
b=genes/human/MRPL37/MRPL37-bioinformatics
python "$b/chains.py" > "$b/chains.tsv"
python "$b/structure.py" > "$b/structure.tsv"
python "$b/family.py" > "$b/family.tsv"
python "$b/records.py" > "$b/records.tsv"
python "$b/participants.py" > "$b/participants.tsv"
python "$b/tables.py" --castello castello-s1.xls --rbdmap rbdmap-s1.xlsx --mitocop mitocop-s1.xlsx > "$b/tables.tsv"
```

The last command reads the original supplements using xlrd for XLS and openpyxl for XLSX. [Castello 2012 Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls) · [RBDmap Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5003815.1/mmc2.xlsx) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)
