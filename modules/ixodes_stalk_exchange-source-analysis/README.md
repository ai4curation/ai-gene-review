# Identification of the tick stalk exchange factors

The table includes every *Ixodes scapularis* UniProt entry retrieved on 2027-01-01 for the Mrt4, Yvh1 and P0 PANTHER families. From the repository root, with PANTHER release 19 installed, reproduce it with

```sh
uv run python modules/ixodes_stalk_exchange-source-analysis/compare.py |
  diff -u modules/ixodes_stalk_exchange-source-analysis/placements.tsv -
```

The PANTHER WITH/FROM values in QuickGO recover placements of current accessions on the release tree. The script compares each placement with the yeast and human reference leaves and reports the stable node and event of each common ancestor. QuickGO annotations supply placement provenance only. PTN002912053 is a Hexapoda-Crustacea reference node. A tick sequence mapped there supports assignment to the Yvh1 family, while the mapping cannot resolve its position within the chelicerates. PTN002911851 also represents an internal node. Only the P0 placement is an *Ixodes* reference leaf.

Both DUSP12-family products have GeneID 115324442. The P0 entry A0ACM8DGK0 carries the gene symbol RpLP0. Q4PMB4 has the same P0-family placement but no gene symbol in this query. The model uses the named product and makes no separate locus assignment for Q4PMB4.
