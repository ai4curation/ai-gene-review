# WSCD family evidence for Anopheles gambiae Q7Q297

## InterPro family match

InterPro assigns residues 102–316 of Q7Q297 to the sialate O-sulfotransferase family IPR051589. The protein-specific response gives the match boundaries in `proteins[].entry_protein_locations[].fragments[]` and identifies PTHR45964 as the member signature. The record supplies a family classification. The evidence for the reaction chemistry comes from the mouse assays. [InterPro match for Q7Q297](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR051589/protein/uniprot/Q7Q297/)

## PANTHER placement and PAINT coverage

Mosquito Q7Q297 and fly Q9VXV9 meet at the Diptera speciation node PTN001830838 in PTHR45964:SF5. Their common ancestor with either assayed mouse protein is the duplication node PTN002319451.

Run the command below from the repository root using the release 19.0 database produced by `just fetch-panther-release` and the 28 August 2026 PAINT GAF. The script locates each UniProt accession, reads the leaf and common-ancestor identifiers from the family tree, and matches all persistent node identifiers in each family to column 2 of the same GAF. It checks that every tree node has an identifier and that the known positive IBD row is recovered. [PANTHER tree releases](https://data.pantherdb.org/ftp/downloads/TreeGrafter/) · [PAINT GAF](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

```sh
uv run python genes/ANOGA/AGAP003962/AGAP003962-bioinformatics/check_paint.py \
  .cache/panther_release/PANTHER19.0.sqlite /path/to/2026-08-28/IBD.gaf
```

```text
Q7Q297 PTN002319468 PTHR45964:SF5
Q9VXV9 PTN001830839 PTHR45964:SF5
Q80XH4 PTN000446481 PTHR45964:SF8
D4PHA7 PTN000792149 PTHR45964:SF7
Q7Q297 Q9VXV9 PTN001830838 SPECIATION Diptera
Q7Q297 Q80XH4 PTN002319451 DUPLICATION -
Q7Q297 D4PHA7 PTN002319451 DUPLICATION -
PTHR45964 145 nodes, 0 GAF rows
PTHR32295 2586 nodes, 34 GAF rows
PTN002087665 GO:0009834 IBD
```
