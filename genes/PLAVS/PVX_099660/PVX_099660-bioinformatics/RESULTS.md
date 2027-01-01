# Alignment of the alpha-tubulin acetylation site

Human TUBA1B (P68363) carries a curated acetyllysine at position 40. The first 60 residues of the three UniProt proteins align without gaps. Column 40 contains lysine in Sal-1 alpha-1 tubulin (A5K6A8) and glutamine in Sal-1 alpha-2 tubulin (A5K661). GenPept independently supplies the versioned translations EDL44849.1 and EDL45396.1. Native acetylation of Sal-1 alpha-1 remains inferred. [Source windows and reference feature](../PVX_099660-substrate-records.md) · [Alignment](k40-windows.aln.fasta)

## Reproduce the comparison

Use the three UniProt sequences at sequence version 1. Write residues 1–60 of P68363, A5K6A8 and A5K661 to FASTA with the accessions as headers. Run Clustal Omega 1.2.4 with default protein scoring and the command below. The archived alignment contains the complete input windows.

```sh
clustalo --threads 1 -i substrate-windows.fasta --outfmt=fasta -o k40-windows.aln.fasta
```

From the repository root, validate the two substrate claims against the existing LinkML class. The script checks that each archived window matches its UniProt sequence, that anchor and target positions align in the same column, and that the claimed residues and retention or loss agree with the retrieved sequences.

```sh
sites=genes/PLAVS/PVX_099660/PVX_099660-bioinformatics
uv run linkml-validate -s src/ai_gene_review/schema/gene_review.yaml -C ResidueClaim "$sites/substrate-sites.yaml"
uv run python "$sites/verify_sites.py"
```
