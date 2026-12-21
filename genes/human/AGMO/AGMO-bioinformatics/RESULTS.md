# Histidine conservation in PTHR21624

The eight human positions annotated by Swiss-Prot mutagenesis are H132, H136, H145, H148, H149, H221, H224 and H225. They map to alignment columns 132, 136, 145, 148, 149, 221, 224 and 225 (one-based) in PANTHER release 19.0. The script embeds the alignment row in the full human sequence and checks each coordinate. Its first 225 alignment columns contain six gaps, so the numerical coincidence at these eight sites does not imply an ungapped row. All eight histidines align in 36/40 SF1 sequences, 3/3 SF3 and 3/3 SF4. Four SF1 rows have substitutions or gaps at one or more columns. An alignment gap alone does not establish loss of activity, nor does preservation of the metal-binding motif establish the lipid substrate. [Experimental study](https://pubmed.ncbi.nlm.nih.gov/20643956/) · [Follow-up mutagenesis](https://pubmed.ncbi.nlm.nih.gov/22220568/)

Run from the repository root against the retained PANTHER 19.0 release.

```sh
uv run python genes/human/AGMO/AGMO-bioinformatics/histidine_columns.py
```

Release-19 placement, from the two accession-matched leaves and their most recent common ancestor. Human Q6ZNB7 (PTN002502522, SF1) and C. elegans O17554 (PTN000492832, SF4) meet at PTN000492799 (Bilateria).
