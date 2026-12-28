# The MTERF4–NSUN4 interface in human 4FZV

In biological assembly 1 of human 4FZV, MTERF4 Glu311 OE2 lies 2.88 Å from NSUN4 Arg136 NH2 and MTERF4 Glu326 OE2 lies 2.45 Å from NSUN4 Arg141 NH1. These contacts locate two acidic residues at the protein–protein interface of the purified human complex. Their individual contributions to binding affinity and to recruitment of NSUN4 to ribosomal RNA have not been measured here. [4FZV](https://www.rcsb.org/structure/4FZV) · [Structure of the heterodimer](https://pubmed.ncbi.nlm.nih.gov/23022348/)

PANTHER 19.0 does not align human Glu311 or Glu326 to a family match column. The alignment cannot establish conservation or loss of this interface in other subfamilies. [Measurements](interface.yaml)

## Reproduction

Run this command from the repository root with its Python environment active and the PANTHER 19.0 release database installed.

```sh
just -f genes/human/MTERF4/MTERF4-bioinformatics/justfile interface "$PWD/.cache/panther_release/PANTHER19.0.sqlite"
```

Inspection of the C-terminal interface illustrated in Figure 6 of the heterodimer structure paper identified two Glu–Arg pairs in the assembly coordinates. Those pairs were selected before running the distance calculation below. The script measures each specified pair.

The script downloads biological assembly 1 in mmCIF format from RCSB. For each residue pair it measures all four Euclidean distances from the Glu carboxyl oxygens to the Arg terminal nitrogens. It reports the shortest distance, using model 1, author chain and residue numbers, and the primary conformer. It then embeds the aligned MTERF4 row in full-length Q7Z6M4 and checks the match column for each Glu. The machine-readable output includes the input checksum. To use local coordinates, pass `--coordinates path/to/4FZV-assembly1.cif.gz` to `interface.py`.

The separate `verify-records` recipe checks each gene's selected IntAct experiments, Atlas locations, Reactome participant paths and MitoCoP workbook cells against their public sources. It also checks MTERF3's donor annotations and the two entries for MTERFD1 in the Sarraf interaction workbook. Native identifiers in the gene-local YAML specify the records to retrieve.
