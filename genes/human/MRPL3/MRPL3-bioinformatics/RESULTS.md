# MRPL3 in human mitoribosomes and the PTHR11229 family

In the human 39S structure 3J7Y, chain E makes 201 residue–nucleotide contacts with 16S rRNA within 4 Å. In the higher-resolution 7QI4 model the Phe215 backbone oxygen lies 2.29 Å from A2458 O2′ and Thr234 OG1 lies 2.32 Å from the phosphate of pseudouridine 3067. The closest modeled mRNA atoms are 77.06 Å away in 7QI4 and 77.16 Å away in 6ZM5. These distances apply to the RNA resolved in those particles. The original HeLa and human kidney-cell capture tables establish crosslink-dependent or class I protein recovery respectively. Neither protein table identifies the RNA attached to MRPL3. [Coordinates](structure.tsv) · [Original table lookups](tables.tsv)

The two green algal uL3 proteins occupy different organelles. The chloroplast chromosome of the diatom encodes A0T0X2, which lies with two bacterial proteins below PTN008318179. The gene review and family review propose restricting the bacterial cytosolic annotation at the single diatom leaf. [PDBe mappings](chains.tsv) · [ENA and UniProt records](records.tsv) · [Release classifications](classifications.tsv) · [Release alignment and transfer branch](family.tsv)

## Reproduction

Run from this directory with the repository environment and its PANTHER 19.0 release cache. The structure script uses model 1, polymer atoms with non-hydrogen elements, primary alternate conformations, author chain and residue numbers, and Cartesian distances. Multiple atom contacts between the same residue and nucleotide count once. The coordinate output includes the SHA-256 of each compressed mmCIF file. Use an optional `--coordinate-dir` containing the original compressed files to repeat offline.

```sh
python structure.py > structure.tsv
python chains.py > chains.tsv
python family.py > family.tsv
python classifications.py > classifications.tsv
python records.py > records.tsv
python participants.py > participants.tsv
python tables.py --castello castello.xls --baltz baltz.xls --mitocop mitocop.xlsx > tables.tsv
```

The classification script compares PANTHER's organism-specific 19.0 releases with live UniProt records. The family script uses the release tree and alignment. The records script extracts accession relationships, CDS coordinates, sequence comparisons and GO mapping lines. The Reactome script checks each participant edge and the terminal accession. [Event paths](participants.tsv)

The last command uses xlrd for XLS and openpyxl for XLSX. It prints the SHA-256 of each workbook, the worksheet name, the original row number and the relevant cells. Use the linked primary studies' supplementary tables. [Castello Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls) · [Baltz et al., Table S1](https://doi.org/10.1016/j.molcel.2012.05.021) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)
