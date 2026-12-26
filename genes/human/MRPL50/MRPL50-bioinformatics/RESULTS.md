# Human mL50 localization

MitoCarta row 516 assigns accession Q8N5N7 to the matrix with matrix-directed APEX evidence. MitoCoP protein group 8174 identifies the same accession and marks the extraction category ambiguous, with four valid carbonate and four valid sonication ratios. The accepted mitochondrial large-subunit assignments entail the matrix location through the mitochondrial ribosome. [Workbook rows](inventories.tsv) · [QuickGO path](matrix_location.tsv)

From the repository root, run the extracts with requests, xlrd and openpyxl. The output includes SHA-256 hashes of both input workbooks. [Human MitoCarta workbook, PMID:33174596](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1, PMID:34800366](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

```sh
d=genes/human/MRPL50/MRPL50-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```

## Protein interfaces and membrane docking

The nearest mL50–uL4m and mL50–mL43 distances in human 7QI4 are 2.61 and 2.71 Å, with 48 and 34 distinct residue pairs within 4 Å. In 6ZM5 the corresponding counts are 49 and 27. The shortest Val112 contact with uL4m runs from its backbone oxygen to Trp65 NE1 in both structures. The closest modeled mL50 heavy atom to OXA1L is 30.28 Å away in 6ZM5. This tests contact with the modeled insertase. The measurement does not give a distance to lipid. [Coordinate measurements](structure.tsv) · [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

The script uses PDBe SIFTS to identify the three protein chains and PDBe molecule records to identify RNA and OXA1L. It counts distinct author-numbered residue pairs from heavy atoms in model 1 and reports label sequence positions alongside author positions. Its input hashes refer to the compressed PDB depositions. Run the following commands from the repository root with requests, BioPython, NumPy and SciPy installed.

```sh
d=genes/human/MRPL50/MRPL50-bioinformatics
python "$d/structure.py" > "$d/structure.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/hpa.py" > "$d/hpa.tsv"
python "$d/sources.py" > "$d/sources.tsv"
python "$d/fly_table.py" > "$d/fly_table.tsv"
```

Each Reactome path verifies the links from a human event through the 39S complex to Q8N5N7. The spatial annotation comes from that complex. HPA022925 identifies mitochondria in Hep-G2, U2OS and KOLF2.1J, and cytosol in OE19. Reliability is assessed for the antibody imaging at the gene level. [Participant paths](participants.tsv) · [ICC/IF observations](hpa.tsv)

The mapping extract reports the InterPro and UniProt localization mappings, chain assignments and two distinct budding-yeast proteins. The XML table extract reports the fly orthology assignment by Marygold et al. [Mapping records](sources.tsv) · [Published Table 2 row](fly_table.tsv)

From the repository root, run the family extract with the pinned PANTHER 19.0 sequence, tree and alignment database. The family output reports every leaf, checks both yeast comparator accessions, and maps the two human interface positions to alignment columns.

```sh
d=interpro/panther/PTHR31542
python "$d/family.py" > "$d/family.tsv"
```
