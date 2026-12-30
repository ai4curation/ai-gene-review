# Human mL53 at the mitochondrial ribosomal stalk

The 7QI4 and 3J7Y structures resolve the mL53 contacts with uL10m and mL66. Both models contain an interface with mitochondrial large-subunit rRNA. Q9NVS2 is now named mL66 and was called bS18a in the 2014 structure. The modeled mL53 Lys41 side chain contacts the C2166 phosphate in 7QI4 at 3.18 Å (residue 496 in the deposited RNA polymer). The results include the author and polymer numbering, mmCIF hashes and PDBe molecule names. [Structural results](structure.tsv) · [Accession and nomenclature records](records.tsv)

The structural analysis selects model 1 heavy atoms using the primary alternate conformer. It matches the human mL53 chain to Q96EL3 by SIFTS, checks the modeled amino acids against the UniProt sequence (including modified amino acids), and counts residue pairs with a closest atom distance of at most 4 Å. The closest pair is also printed for more distant candidates. Different copies of bL12m are reported by chain.

MitoCarta assigns Q96EL3 to the matrix and records matrix-directed APEX labeling. The MitoCoP mitochondrial protein-group worksheet reports a peripheral extraction category, four valid carbonate ratios and four valid sonication ratios. The 13 Reactome reaction traces all pass through the inner-membrane compartment of the 39S complex. [Protein inventories](inventories.tsv) · [Reactome participant paths](participants.tsv) · [GO relations](matrix_location.tsv)

The 15 reported binding pairs match 45 positive IntAct experiment records by PMID and exact accession, including isoform suffixes. The method and expansion field distinguish the two-hybrid screens from the OpenCell co-purification. [Experiment records](interactions.tsv)

PDBe links 3J7Y to PMID:25278503 and 7QI4 to PMID:38769321. The publication rows give the accession, PMID, DOI and title returned by the PDBe entry publications endpoint. The contact counts come from the deposited coordinates. [Deposition records](records.tsv)

Run from the repository root with requests, openpyxl, xlrd, NumPy, SciPy and Biopython. Supply the [MitoCarta human XLS](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1 XLSX](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) to the inventory script. Its first two rows identify the inputs by SHA-256.

```sh
d=genes/human/MRPL53/MRPL53-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/records.py" > "$d/records.tsv"
python "$d/structure.py" > "$d/structure.tsv"
python "$d/interactions.py" > "$d/interactions.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```
