# CIMIP2C lattice contact and orthology

## Human doublet structures

Table S2 of PMID:36191189 identifies FAM166C in the human respiratory doublet, including Ala34 in its built residues. In its 7UNG model the Ala34 backbone oxygen lies 2.40 Å from alpha-tubulin Arg221 NH2. The later 8J07 model gives 2.78 Å for that contact and 2.39 Å between FAM166C Glu12 OE2 and TEKT1 Arg367 NH2. These are distances between modeled atoms, with precision limited by the cryo-EM maps. The 8J07 authors initially fitted the 96-nm repeat with two copies of 7UNG. [Primary study](https://pubmed.ncbi.nlm.nih.gov/36191189/) · [Later reconstruction](https://pubmed.ncbi.nlm.nih.gov/37258679/) · [Chain mappings and atom identifiers](../CIMIP2C-source-observations.md)

From the repository root, using the project environment:

```sh
analysis=genes/human/CIMIP2C/CIMIP2C-bioinformatics
curl --fail --location -o /tmp/7UNG.cif.gz https://files.rcsb.org/download/7UNG.cif.gz
curl --fail --location -o /tmp/8J07.cif.gz https://files.rcsb.org/download/8J07.cif.gz
uv run python "$analysis/inspect_contacts.py" --entry 7UNG /tmp/7UNG.cif.gz
uv run python "$analysis/inspect_contacts.py" --entry 8J07 /tmp/8J07.cif.gz
```

## PANTHER 19.0

All 27 reference-tree leaves are assigned to PTHR34924:SF1. Human and mouse share the Euarchontoglires speciation node PTN002167318 with 136 identities in 200 aligned positions. Human and cow share the Eutheria speciation node PTN002167310 with 158 identities in 201 aligned positions. These comparisons support orthology. They do not test the interface in the divergent copies.

```sh
just fetch-panther-release
uv run python genes/human/CIMIP2C/CIMIP2C-bioinformatics/inspect_family.py
```

The script uses the repository PANTHER release database and prints the root, each reference leaf, both ancestors and both alignment summaries.
