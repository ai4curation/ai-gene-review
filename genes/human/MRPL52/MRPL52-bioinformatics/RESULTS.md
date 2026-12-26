# MRPL52 subcompartment evidence

MitoCarta assigns Q86TS9 to the matrix and records matrix-directed APEX labeling. MitoCoP Table S1A group 7661 has five protein identifiers and is classified as peripheral; the gene summary lists Q86TS9. The group measurement cannot distinguish the canonical chain from the other members. [Inventory rows](inventories.tsv)

All 13 Reactome events with inner-membrane annotations contain Q86TS9 through a 39S complex with that compartment. The accepted large-subunit term entails the matrix through the mitochondrial ribosome. [Reaction-to-protein paths](participants.tsv) · [QuickGO relations](matrix_location.tsv)

Run these commands from the repository root with requests, openpyxl and xlrd. Supply the [human MitoCarta workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).

```sh
d=genes/human/MRPL52/MRPL52-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```

## Human RNA and protein interfaces

The 7QI4 and 6ZM5 coordinate sets independently place canonical mL52 Asn36 within 2.46 and 2.54 Å of the ribose of 16S rRNA A2148 (author numbering, polymer position 478). The segment absent from isoform 2 contributes 20 of the 29 residue pairs in 7QI4 and 18 of 27 in 6ZM5. The protein partners include uL30m (Q8TCC3), mL63 (Q9BQC6) and mL38 (Q96DV4). [Coordinate measurements](structure.tsv)

The structure script matches human protein chains to UniProt accessions by SIFTS, verifies ordered mL52 residues against the canonical sequence, and takes the RNA molecule name from PDBe. It measures non-hydrogen atoms from model 1 and counts distinct residue pairs at a 4 Å cutoff. The output includes the nearest atom pair even when it lies outside that cutoff.

## Assay provenance

Scan 18087 in the PXD007513 soluble nuclear-preparation file contains the mL38–mL52 cross-linked peptides. The mL52 peptide maps to three UniProt products. The modified lysines are 16.42 and 16.54 Å apart at the Cα atoms in the two canonical mitochondrial structures. Whole-cell BioPlex AP-MS also recovers this pair in both networks. Those purifications do not locate the association in the nucleus. [Original dataset rows and peptide mapping](interactions.tsv)

Run the following from the repository root using the project environment (requests, Biopython, NumPy and SciPy). The scripts read PRIDE, BioPlex, IntAct, wwPDB, PDBe, HPA, UniProt and GO external2go from the URLs in the scripts. The output records the structure and spectrum source hashes and deposited identifiers.

```sh
d=genes/human/MRPL52/MRPL52-bioinformatics
python "$d/structure.py" > "$d/structure.tsv"
python "$d/interactions.py" > "$d/interactions.tsv"
python "$d/records.py" > "$d/records.tsv"
```
