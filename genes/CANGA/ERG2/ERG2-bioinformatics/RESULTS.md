# ERG2 reference graft

The Q6FKL1 GOA snapshot supplies PTN000788444 on the ER and ergosterol biosynthesis rows. I looked up that node in PANTHER 19.0 family PTHR10868, followed its parents to the root, and compared the resulting path with the family PAINT TSV.

PTN000788444 is a Saccharomycetaceae speciation node with two reference leaves, yeast Erg2 (P32352) and Eremothecium gossypii Q755Q1. Its children are PTN000788445 (SGD S000004815) and PTN000788446 (AGOS_AFL181C). Q6FKL1 is the grafted query and has no separate reference-tree leaf in this release.

The family PAINT table assigns the ER to PTN001328958 and ergosterol biosynthesis and C-8 sterol isomerase activity to the Dikarya node PTN001280219. The animal receptor-function node PTN001593709 lies outside the graft lineage. The activity row on Q6FKL1 itself comes from Ensembl ortholog transfer. [PAINT assertions](../../../../interpro/panther/PTHR10868/PTHR10868-paint.tsv)

From the repository root, run the following command with the indexed PANTHER 19.0 release. Use `--db /path/to/PANTHER19.0.sqlite` for an existing index outside the default cache.

```sh
uv run python genes/CANGA/ERG2/ERG2-bioinformatics/reference_graft.py
```

```text
PANTHER 19.0 PTHR10868
Q6FKL1 reference leaf: absent
Root to graft:
PTN001328958 SPECIATION Eukaryota
PTN001280216 SPECIATION Unikonts
PTN001280217 SPECIATION Opisthokonts
PTN001280219 SPECIATION Dikarya
PTN000788442 SPECIATION Ascomycota
PTN000788443 SPECIATION Pezizomycotina-Saccharomycotina
PTN001280220 SPECIATION Saccharomycetales
PTN001280221 SPECIATION Saccharomycetaceae-Candida
PTN000788444 SPECIATION Saccharomycetaceae
Children of PTN000788444
PTN000788445 LEAF YEAST|SGD=S000004815|UniProtKB=P32352
PTN000788446 LEAF EREGS|EnsemblGenome=AGOS_AFL181C|UniProtKB=Q755Q1
```
