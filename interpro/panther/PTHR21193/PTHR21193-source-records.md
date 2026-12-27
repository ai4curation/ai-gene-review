# PTHR21193 source records

## PANTHER release 19

PTN000476264 (AN11, Euarchontoglires, SPECIATION) | Homo sapiens Q5BKU9 (AN15) | Rattus norvegicus M0R3T0 (AN21) | PTHR21193:SF3

PTHR21193:SF3 | HUMAN Q5BKU9, RAT M0R3T0, DROME Q9VBA6, YEAST Q02873, SCHPO Q9USH2, DICDI Q54XZ1, ARATH Q9FFI3

The reference tree has 130 nodes and 66 leaves. All leaves are assigned to SF3. The two paths from AN11 to the human and rat leaves contain only speciation events before the tips. The family PAINT export returned no annotated node.

## Reviewed fungal proteins

[Q02873, Saccharomyces cerevisiae YPL107W](https://www.uniprot.org/uniprotkb/Q02873/entry)

CC   -!- SUBCELLULAR LOCATION: Mitochondrion {ECO:0000269|PubMed:14562095}.

[Q9USH2, Schizosaccharomyces pombe SPCP31B10.02](https://www.uniprot.org/uniprotkb/Q9USH2/entry)

CC   -!- SUBCELLULAR LOCATION: Mitochondrion {ECO:0000269|PubMed:16823372}.

## Release and accession checks, 2026-12-27

The source was `Tree_MSF/PTHR21193.tree` in [the PANTHER 19.0 TreeGrafter bundle](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz). The decompressed tree field of the retained PANTHER19.0.sqlite release database has SHA256 `4b3f62bbbf286db3a9db5464eede4d38392973106657ed1f11877d5b64910eec`. With the repository PantherRelease reader, `tree("PTHR21193").mrca("AN15", "AN21")` returned AN11. The node table maps AN11 to PTN000476264. The yeast location lines above were checked against UniProtKB entry versions [Q02873.137](https://rest.uniprot.org/unisave/Q02873?format=txt&versions=137) and [Q9USH2.98](https://rest.uniprot.org/unisave/Q9USH2?format=txt&versions=98).

The PANTHER rat classification identifies RAT|RGD=1590060|UniProtKB=M0R3T0 as Oxld1 in PTHR21193:SF3. The local PANTHER 19 member index resolves M0R3T0 to that subfamily. The [rat RefSeq transcript](https://www.ncbi.nlm.nih.gov/nuccore/NM_001305985.1) identifies the same locus, RGD:1590060, and names NP_001292914.1 as its CDS product (209 amino acids). [UniProtKB M0R3T0, entry 67](https://rest.uniprot.org/unisave/M0R3T0?format=txt&versions=67), is a 310-residue product. These identifiers establish gene-level orthology. The experimental clone and the PANTHER representative have different protein sequences.
