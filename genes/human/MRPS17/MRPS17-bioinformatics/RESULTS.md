# Human uS17m in the mitochondrial small ribosomal subunit

PDBe maps author chain AN to Q9Y2R5 in both human structures. The observed residues span 5–111 in 3J9M and 4–113 in 7QI4. RCSB links each deposition to its primary publication. [Chain mappings and citations](chains.tsv)

The Arg73 NH2–G769 OP2 contact measures 2.57 Å in 3J9M and 2.35 Å in 7QI4. The same models have 46 and 50 distinct protein residue–RNA nucleotide pairs within 4 Å. The models differ at Arg5. The nearest nucleotide atom to NH1 is 9.55 Å away in 3J9M and 2.59 Å away in 7QI4. These distances refer to deposited conformations. [Coordinate results and input hashes](structure.txt)

All eleven Reactome events listed in the imported inner-membrane annotations contain the Q9Y2R5 entity through the mitochondrial 28S subunit. Each output row gives the complete participant path. [Reactome results](participants.tsv)

## Reproduction

Run from the repository root using the project environment. The coordinate script reads model 1 heavy atoms in the primary conformation and uses author chain and residue numbering.

```sh
b=genes/human/MRPS17/MRPS17-bioinformatics
python "$b/chains.py" > "$b/chains.tsv"
python "$b/structure.py" > "$b/structure.txt"
python "$b/participants.py" > "$b/participants.tsv"
```

## Family and annotation sources

PANTHER 19.0 aligns human uS17m to 36 other leaves. The human, chimpanzee and gorilla [organism classification records](classifications.tsv) give the original PANTHER gene identifiers and assignments for the seven primate sequences in these three files. The extract reads columns 1 and 4 from the [PANTHER 19.0 sequence classifications](https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/). The alignment extract gives the number of identical and comparable residues for each pair and the states at human Arg5, Arg73 and Lys78. The Ensembl extract joins the UniProt accessions to their ape gene models. For the two chimpanzee SF2 candidates, it lists all genes overlapping the human LASTZ_NET interval. [Alignment extract](family.tsv) · [Genomic records](loci.tsv)

The mapping extract contains the original InterPro2GO and UniProt location mapping lines. The IntAct extract lists the screening and validated records for the two human pairs. [Mappings](mappings.tsv) · [Interactions](intact.tsv)

Four uS17m deposits have chain-to-accession and citation mappings. Human 3J9M and 7QI4 show direct uS17m–mS26 contacts. Bovine 3JD5 identifies P82916 as chain Q, and human 6ZM5 places Q9Y2R5 in the OXA1L-bound mitoribosome. [Chains and citations](chains.tsv) · [Measured contacts](structure.txt)

Run these commands from the repository root using the project environment. For the workbook extraction, openpyxl reads the XLSX file and xlrd reads the two legacy XLS files.

```sh
b=genes/human/MRPS17/MRPS17-bioinformatics
python "$b/family.py" > "$b/family.tsv"
python "$b/classifications.py" > "$b/classifications.tsv"
python "$b/loci.py" > "$b/loci.tsv"
python "$b/mappings.py" > "$b/mappings.tsv"
python "$b/intact.py" > "$b/intact.tsv"
python "$b/tables.py" --mitocop mmc2.xlsx --fly pnas.1515623112.sd02.xls --mitocarta human.mitocarta3.0.xls > "$b/tables.tsv"
```

The workbook hashes and extracted cells are recorded in [tables.tsv](tables.tsv). [Human MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Drosophila muscle APEX Dataset S2](https://www.ebi.ac.uk/biostudies/files/S-EPMC4593093/pnas.1515623112.sd02.xls) · [Human MitoCarta3.0](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls)
