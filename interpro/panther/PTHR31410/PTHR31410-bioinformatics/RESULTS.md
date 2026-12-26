# PGAP4 catalytic-site comparison

Run `uv run python interpro/panther/PTHR31410/PTHR31410-bioinformatics/check_sites.py` from the repository root with the PANTHER 19 release database. The script maps full-length human coordinates through the family alignment and counts every leaf, including gaps or substitutions. E211, D213 and D363 were tested by mutagenesis in PMID:29374258.

```text
Subfamily | residues aligned to human E211, D213, D363 | leaves
PTHR31410:SF1 | EDD | 34
PTHR31410:SF1 | QDD | 4
PTHR31410:SF2 | EDD | 3
```

The two aspartates are conserved across both subfamilies. A glutamine replaces the aligned human glutamate in four SF1 sequences. These comparisons support conservation of the catalytic region. They do not identify the acceptor glycan or compartment of individual nonhuman proteins.
