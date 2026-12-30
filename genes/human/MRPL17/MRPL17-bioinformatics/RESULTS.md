# MRPL17 molecular contacts and mitochondrial localization

In human 7QI4 the bL17m chain runs from residues 9 to 162 of Q9NRX2. Its Asp116 OD2 lies 2.61 Å from the ribose O2′ of a 16S guanosine. The RNA has author residue number 2453 and polymer position 780. Tyr62 OH of bL17m lies 2.18 Å from bL19m Glu272 OE2. The analysis uses the deposited polymer entity and chain together, and verifies ordered protein residues against the human sequence. Counts in the last column are distinct residue pairs within 4 Å. [7QI4](https://www.rcsb.org/structure/7QI4)

IntAct reports three positive binary-assay records for each HuRI pair, MRPL17–HNRNPF and MRPL17–UBTD2 (Q8WUN7). The output includes individual accessions, detection methods, PMID and IntAct record identifiers. [HuRI study](https://pubmed.ncbi.nlm.nih.gov/32296183/)

Run from the repository root with the project Python environment. The workbook script reads xlrd and openpyxl formats, includes the input SHA-256 values and identifies the matching protein groups by accession. The Q9NRX2 group has an ambiguous membrane extraction result. [MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

```sh
d=genes/human/MRPL17/MRPL17-bioinformatics
python "$d/structure.py" > "$d/structure.tsv"
python "$d/interactions.py" > "$d/interactions.tsv"
python "$d/inventories.py" /path/to/human.mitocarta3.0.xls /path/to/mmc2.xlsx > "$d/inventories.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
python "$d/mappings.py" > "$d/mappings.tsv"
```

The Reactome extract records each of the 13 event-to-protein paths through the 39S complex to MRPL17. The ENA AF141338.1 CDS translation AAG49441.1 matches canonical Q9NRX2 across mature residues 9–175. A separate alignment of the shorter E9PKV2 product identifies the missing canonical segment 59–81 that includes the Tyr62 bL19m contact. [ENA AF141338](https://www.ebi.ac.uk/ena/browser/view/AF141338)

```sh
d=genes/human/MRPL17/MRPL17-bioinformatics
python "$d/participants.py" > "$d/participants.tsv"
python "$d/clone.py" > "$d/clone.tsv"
```
