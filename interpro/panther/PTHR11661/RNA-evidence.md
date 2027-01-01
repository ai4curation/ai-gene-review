# Human uL11 and uL11m RNA evidence

Run `python rna_capture.py castello.xls baltz.xls > rna_capture.tsv` with xlrd. The script verifies the SHA-256 hash of each primary supplement. Castello Table S1 identifies MRPL11 in the HeLa crosslinked sample only. Baltz Table S1 classifies MRPL11 as class I and RPL12 as class II in RNA-enriched human kidney-cell preparations. Protein-level enrichment does not resolve the RNA species crosslinked to either protein. [Castello Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls) · [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls)

Run `python rna_contacts.py > rna_contacts.tsv` with requests, Biopython, NumPy and SciPy. PDBe SIFTS identifies each human protein chain; the PDBe molecule record identifies the large-subunit RNA. For model 1 and primary alternate conformers, the program computes the closest heavy-atom pair and the number of distinct residue pairs within 4 Å. It checks each ordered protein residue against the canonical human sequence and reports both author and polymer residue numbers. MRPL11 contacts 16S rRNA in 7QI4 and 6ZM5. RPL12 contacts 28S rRNA in 8YOO. [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5) · [8YOO](https://www.rcsb.org/structure/8YOO)

## Reproducing the other evidence tables

From the repository root, use the project Python environment and run the scripts in this family folder. Each script writes its tab-separated result to standard output. Retain the output under the corresponding basename, for example `python interpro/panther/PTHR11661/classification.py > classification.tsv`. The RNA workbook and coordinate procedures are given above.

| Script | Source and interpretation |
| --- | --- |
| `family.py` | Reads the pinned PANTHER 19.0 SQLite tree, MSA and sequences in `.cache/panther_release`. Reports subfamily sizes, species, leaf paths and one-based columns of the two structurally observed RNA contacts. Counts include gaps. |
| `classification.py` | Reads the PANTHER 19.0 species sequence-classification files for the representatives. The human file assigns MRPL11 to SF19 and RPL12 to SF21. |
| `sources.py` | Reads the GO Consortium's InterPro2GO and UniProt subcellular-location mappings and the human PDBe SIFTS entries. SIFTS coverage can exceed the experimentally modeled residues. Use the coordinate table to distinguish the splice products. |
| `protein_records.py` | Retrieves UniProt accession, locus, splice-feature and cross-reference records. For MRPL11 it selects ARBA input sets whose FunFam signatures match the protein. |
| `orthology.py` | Resolves the Ensembl human–mouse RPL12 relationship and returns both protein identifiers. |
| `localization.py` | Extracts gene-level reliability and cell-line-specific antibody localizations from the MRPL11 Human Protein Atlas XML. |
| `partial_cds.py` | Translates the joined CDS of ENA AB051338.1, checks its recorded translation and locates the unique match in human MRPL11. |
| `participants.py` | Verifies successive Reactome component links or queries the event's participant reference entities. Reports unavailable event identifiers explicitly. |
| `interactions.py` | Collects positive human–human IntAct records by PMID and original partner. Reports method, expansion and IntAct identifier, keeping accession forms as reported. |

In 7QI4, human uL11m Arg25 NH1 is 2.37 Å from mL54 Asp58 OD1. The expanded coordinate table also distinguishes the 18–157 coverage of uL11m in 3J7Y, 3J9M, 5OOL and 5OOM from the 18–192 coverage in 7QI4 and 6ZM5. Cytosolic uL11 is resolved in 4V6X and 8YOO. The assay- and isoform-specific interpretations are in the two gene reviews.
