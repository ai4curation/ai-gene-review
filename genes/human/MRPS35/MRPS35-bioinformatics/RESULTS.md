# MRPS35 structure, family alignment and experimental records

## Human small subunit

In human PDB 7QI4, chain A1 Glu45 N lies 2.80 Å from chain Az mRNA A21 OP2. The contact uses the peptide backbone. In human 3J9M, the nearest atoms of mS35 and mS29/DAP3 are 2.86 Å apart. All heavy-atom contacts within 4.0 Å comprise 32 distinct residue pairs. The calculation counts each residue pair once even when multiple atoms contact each other. These distances describe model 1; coordinates and alternate conformers are specified in the scripts. [7QI4](https://www.rcsb.org/structure/7QI4) · [3J9M](https://www.rcsb.org/structure/3J9M)

## Family scope

Human Glu45 maps to column 53 in the PANTHER 19.0 reference alignment. There are 47 glutamates and 36 gaps among 107 sequences. Budding yeast Q03976 and Neurospora Q1K5Z0 both have gaps. Cauliflower 9GYT chain a is modeled as mS35, 424 residues. Global alignment to Arabidopsis A0A1P8B5A6 gives 341 identical of 413 aligned residue pairs; Q9LJQ6 gives 351 of 417. The comparison establishes sequence similarity and does not distinguish which Arabidopsis protein assembles in vivo. [9GYT](https://www.rcsb.org/structure/9GYT)

## Primary tables and database records

Baltz Table S1 lists MRPS35 at row 219 of *identified proteins*, including P82673 in the group. The authors report mean log2 fold enrichment of 4.1522. MitoCoP Table S1, sheet 2 row 710, lists P82673 as leading accession of mitochondrial protein group 5469. Both groups contain P82673-2. The archived accession groups do not establish distinct isoform activities. [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

IntAct records identify the DAP3 crosslink in the U2OS nuclear preparation and the DAP3-bait co-immunoprecipitation in 293T cells. The mapping extract contains the SL-0173 line, both IPR039848 lines, the HPA gene-level IF score and the yeast and bovine donor annotations. The eleven Reactome traces verify successive component memberships from each event to MRPS35.

## Reproduction

From the repository root in the project environment, use its PANTHER 19.0 database and provide the original Baltz workbook at the indicated path. Reading the legacy workbook requires Python package xlrd 2.0.2. The other workbooks use openpyxl.

```bash
repo=$(pwd)
cd genes/human/MRPS35/MRPS35-bioinformatics
python family.py "$repo/.cache/panther_release/PANTHER19.0.sqlite" > family.txt
python plant.py > plant.txt
python structure.py > structure.txt
python mrna.py > mrna.txt
python records.py tables --baltz-table /path/to/1-s2.0-S1097276512004376-mmc1.xls > tables.tsv
for dataset in mappings intact participants; do
    python records.py "$dataset" > "$dataset.tsv"
done
```
