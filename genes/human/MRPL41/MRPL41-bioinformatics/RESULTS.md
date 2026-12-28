# Human mitochondrial ribosomal protein mL41

MitoCarta row 362 assigns accession Q8IXM3 to the mitochondrial matrix. MitoCoP group 7938 has an ambiguous extraction profile based on four valid carbonate and four valid sonication measurements. Its gene alias MRPL27 also names a distinct human protein (Q9P0M9). Select Q8IXM3 in both workbooks. The accepted mitochondrial large-subunit assignments entail the mitochondrial matrix through the mitochondrial ribosome. [Inventory rows](inventories.tsv) · [QuickGO path](matrix_location.tsv)

Table S1 in each original RNA-capture study identifies the human protein as NP_115866. Castello’s crosslinked HeLa sample contains MRPL41 in row 754. Baltz’s class I row 236 identifies Q8IXM3. Neither row specifies the RNA ligand of this protein. [Matched rows](rna_capture.tsv) · [Castello et al., PMID:22658674](https://doi.org/10.1016/j.cell.2012.04.031) · [Baltz et al., PMID:22681889](https://doi.org/10.1016/j.molcel.2012.05.021)

Three intact human ribosome structures resolve 124 residues of mL41 and place it in direct contact with the mitochondrial large-subunit 16S rRNA. Their nearest modelled mRNA atoms lie 101.49–102.91 Å away. Human 6ZM5 places the nearest OXA1L heavy atom 8.89 Å from mL41. This distance measures separation from the insertase in one structure. It does not measure the distance to the bilayer. The script identifies the mL41 chain by SIFTS accession and the partners by deposited polymer entity. It prints author numbering and polymer positions, minimum heavy-atom distances and distinct residue pairs within 4 Å. [Coordinate measurements](structure.tsv) · [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5) · [6ZSA](https://www.rcsb.org/structure/6ZSA)

Run the scripts from the repository root. For the inventories, download the [Broad human MitoCarta workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx). The RNA-capture script takes the two primary Table S1 XLS workbooks and verifies each input hash.

```sh
d=genes/human/MRPL41/MRPL41-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/rna_capture.py" castello-table-s1.xls baltz-table-s1.xls > "$d/rna_capture.tsv"
python "$d/structure.py" > "$d/structure.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```


The same script includes human 5OOM, a large-subunit assembly intermediate. It identifies mL41 and uL24m by their SIFTS mappings and compares the variant site uL24m Leu91 with the actual protein interface. The 7QI4, 6ZM5 and 5OOM structures have 44 uL24m–mL41 residue pairs within 4 Å. In those three models, Leu91 is more than 30 Å from every modelled mL41 atom. The Lys24 side-chain to U2422 phosphate distance in 7QI4 is 2.58 Å. Author residue numbers and consecutive polymer positions are shown in the output. [Assembly intermediate](https://www.rcsb.org/structure/5OOM)

The scripts below extract the lines of the InterPro and subcellular mapping files, SIFTS accession-to-chain assignments, HPA ICC/IF records, the two published partner-specific IntAct datasets, and the Reactome path from each event to mL41 in the 39S complex. They run from the repository root using Python and requests.

```sh
d=genes/human/MRPL41/MRPL41-bioinformatics
python "$d/sources.py" > "$d/sources.tsv"
python "$d/hpa.py" > "$d/hpa.tsv"
python "$d/interactions.py" > "$d/interactions.tsv"
python "$d/participants.py" > "$d/participants.tsv"
```
