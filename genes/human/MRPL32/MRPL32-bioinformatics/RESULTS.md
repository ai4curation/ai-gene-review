# Human MRPL32 sequence evidence

Run `python partial_cds.py > partial_cds.tsv` with Biopython and requests. The script extracts and translates the annotated partial CDS from the human ENA record, checks it against BAB54933.1, and searches the complete UniProt sequence for an exact unique match. ENA reports an incomplete CDS at both ends. Its 22 residues match canonical human bL32m positions 105–126, including Cys110, Cys113, Cys123 and Cys126. The clone establishes sequence identity for this interval. Metal coordination requires separate structural evidence. [ENA AB051343.1](https://www.ebi.ac.uk/ena/browser/view/AB051343.1) · [UniProt Q9BYC8](https://www.uniprot.org/uniprotkb/Q9BYC8/entry)

## Ribosomal contacts

Run `python structures.py > structures.tsv` with requests, Biopython, NumPy and SciPy. The script retrieves the deposited wwPDB mmCIF files, logs their SHA-256 hashes, resolves the bL32m chain from PDBe SIFTS and selects the RNA by PDBe molecule type and name. It checks every ordered protein residue against the canonical sequence. Columns give author residue number and polymer position. The latter is the index in that deposited polymer sequence.

Model 1, heavy atoms and the primary alternate conformation give 75 distinct residue pairs within 4 Å of human 16S rRNA in 7QI4, 72 in 5OOL, 66 in 5OOM and 72 in 6ZM5. In 7QI4, Arg84 NH2 is 2.75 Å from A2306 O2′ (RNA polymer position 636). The four cysteine sulfurs within 3 Å of one zinc ion recur in all four human models. The table reports individual bond lengths and all six angles. In budding yeast 5MRC, bL32m contacts 21S rRNA and the equivalent cysteines surround a zinc ion. [Human structure](https://www.rcsb.org/structure/7QI4) · [Yeast structure](https://www.rcsb.org/structure/5MRC)

## Evolution and annotation sources

Run `python family.py > family.tsv` in the repo environment with the PANTHER 19.0 database at `.cache/panther_release/PANTHER19.0.sqlite`. Member columns give the accession, leaf, organism code, locus, subfamily, four aligned residues, sequence length and cysteine count. A gap denotes a missing residue in the alignment. The tetrad is intact in 97 of 106. The alignment measures compatibility with the observed site; actual binding requires a folded protein and a metal ion.

Run `python sources.py > sources.tsv` for InterPro2GO and Swiss-Prot location mapping lines, UniProt locus records, chain mappings and the QuickGO part-of path. Run `python participants.py > participants.tsv` to verify one participant path per annotated Reactome event and the final protein accession. The 13 translation event records reach MRPL32 through a membrane-associated 39S particle. The other four reach a matrix substrate set. Run `python interactions.py > interactions.tsv` for the human IntAct binary records for Q9BYC8 and Q9GZV8.

## Published workbooks

With xlrd, run `python mrna_capture.py mmc1.xls > mrna_capture.tsv`. The script verifies the workbook hash, finds MRPL32 on the HeLa worksheet and reports both crosslinked and control identifications. [Castello Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls)

With xlrd and openpyxl, run `python inventories.py human.mitocarta3.0.xls mmc2.xlsx > inventories.tsv`. MitoCarta human row 393 reports matrix and matrix-directed APEX; MitoCoP protein and gene tables report group 10008. Both workbook hashes are in the output. [Human MitoCarta3.0](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

MitoCoP Table S1, sheet A row 650, classifies the human Q9BYC8 protein group (10008) as peripheral. Both carbonate extraction and sonication have four valid ratios. The experiment resolves membrane association in the mitochondrial preparation. It does not identify the membrane surface contacting bL32m. In human 6ZM5, 58.94 Å separates the closest modelled heavy atoms of bL32m and OXA1L. This distance describes one protein pair in the docked structure. [MitoCoP Table S1, PMID:34800366](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [6ZM5 coordinates](https://www.rcsb.org/structure/6ZM5)
