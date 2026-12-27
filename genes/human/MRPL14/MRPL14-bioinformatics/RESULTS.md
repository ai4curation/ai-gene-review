# MRPL14 RNA contacts, capture and localization

In human 7QI4, the uL14m Tyr61 hydroxyl is 2.55 Å from the OP1 phosphate oxygen of 16S rRNA U3049. The 3J7Y structure gives 2.47 Å for the same pair. In 5OOM, MRPL14 Arg118 NH1 lies 3.34 Å from MALSU1 Asp200 OD2. The output includes each model's compressed mmCIF checksum, chain identifiers, residue numbers and closest atom pair. RNA author numbering follows the deposited model. For example, 7QI4 author U3049 corresponds to position 1376 in that model's RNA polymer. [7QI4](https://www.rcsb.org/structure/7QI4) · [3J7Y](https://www.rcsb.org/structure/3J7Y) · [5OOM](https://www.rcsb.org/structure/5OOM)

From the repository root with the project Python environment, run the following commands. For the capture table, supply the original Excel workbook from Baltz et al. The extractor verifies its SHA-256 before reading it. Row 612 lists Q6P1L8 as a Class II candidate. [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls)

```sh
d=genes/human/MRPL14/MRPL14-bioinformatics
python "$d/structure.py" > "$d/structure.tsv"
python "$d/mrna_capture.py" /path/to/Baltz-Table-S1.xls > "$d/mrna_capture.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/localization.py" > "$d/localization.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```

The Reactome extract records the event-to-protein path through the membrane-associated 39S particle. The Human Protein Atlas extract records the gene-level reliability, antibody, cell lines and mitochondrial staining. The QuickGO extract records the two part-of edges from the 39S subunit to the mitochondrial matrix. The family-level workbooks independently place Q6P1L8 in the MitoCarta matrix inventory and the MitoCoP peripheral extraction class. [Family evidence](../../../../interpro/panther/PTHR21037/RESULTS.md)
