# Comparing the SF2 predictions with human ENOPH1

Run `just align | diff - alignment.tsv` from this directory to check the committed output. The recipe reads the adjacent human UniProt record and the two versioned query sequences in `sf2.fasta`. Sequence retrieval is unnecessary for a rerun.

For another comparison, pass a single Swiss-Prot reference record, a query FASTA file, and one or more reference sites to `align_sites.py`. Positions in the output use one-based numbering, including the ends of each aligned block. [Methods and interpretation](RESULTS.md)
