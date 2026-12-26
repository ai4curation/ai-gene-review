# Human bL27m in the mitochondrial matrix

MitoCarta 3.0 lists Q9P0M9 (MRPL27) in the matrix, with matrix-directed APEX among its evidence. MitoCoP Table S1 identifies the same accession in protein group 11142. It reports a peripheral extraction profile, with four valid carbonate ratios and four valid sonication ratios. These measurements describe extraction of the protein group from mitochondrial membranes. They do not resolve its contact with a particular membrane. The extraction uses the accession because other proteins in the workbook have overlapping gene aliases. [MitoCarta workbook, PMID:33174596](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1, PMID:34800366](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

QuickGO places the mitochondrial large ribosomal subunit (GO:0005762) within the mitochondrial ribosome (GO:0005761), which is part of the mitochondrial matrix (GO:0005759). The output below records both edges. [QuickGO part-of path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005762/paths/GO:0005759?relations=part_of)

Run from the repository root with Python, requests, xlrd and openpyxl. The workbook output includes both input hashes and the matched worksheet rows.

```sh
d=genes/human/MRPL27/MRPL27-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```

## RNA contacts, capture experiments and source records

The [coordinate measurements](structure.tsv) report minimum heavy-atom distances and counts of distinct residue pairs within 4 Å. PDB author residue numbers and consecutive polymer positions are both shown. Human 7QI4 chain W matches Q9P0M9 throughout its 116 ordered residues. P-site tRNA and 16S rRNA both contact bL27m. The closest modelled mRNA is 61.11 Å away. In 6ZM5 the closest OXA1L heavy atom is 82.49 Å away. The analysis uses the deposited polymer entity names, the first model, and the primary alternate conformation. The accession-to-chain lookup and source coordinates have separate outputs. [Human structures 7QI4](https://www.rcsb.org/structure/7QI4), [6ZSA](https://www.rcsb.org/structure/6ZSA), [6ZM5](https://www.rcsb.org/structure/6ZM5)

The [RNA capture rows](rna_capture.tsv) come from Table S1 in each original paper. Row 244 in the HeLa table and row 619 in the embryonic kidney cell-line table identify MRPL27. The script checks the SHA-256 of each workbook before selecting the row. Download the two original Table S1 XLS workbooks and provide their paths in this order. [Castello et al., PMID:22658674](https://doi.org/10.1016/j.cell.2012.04.031) · [Baltz et al., PMID:22681889](https://doi.org/10.1016/j.molcel.2012.05.021)

Run from the repository root. The structure script uses Biopython, NumPy, SciPy and requests. The capture script uses xlrd.

```sh
d=genes/human/MRPL27/MRPL27-bioinformatics
python "$d/structure.py" > "$d/structure.tsv"
python "$d/sources.py" > "$d/sources.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/interactions.py" > "$d/interactions.tsv"
python "$d/clone.py" > "$d/clone.tsv"
python "$d/rna_capture.py" castello-table-s1.xls baltz-table-s1.xls > "$d/rna_capture.tsv"
```

The [source mappings](sources.tsv) include InterPro2GO, the UniProt subcellular-location mapping, the matching ARBA condition, SIFTS chain assignments and the QuickGO compartment path. The [Reactome paths](participants.tsv) trace each annotated event to the human 39S complex and its MRPL27 component. The [IntAct records](interactions.tsv) identify the two screens and their common partner. The [ENA comparison](clone.tsv) verifies the translated human clone against all 148 residues of UniProt Q9P0M9.
