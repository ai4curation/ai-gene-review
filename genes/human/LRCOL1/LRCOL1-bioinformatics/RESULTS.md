# Evolutionary scope of the colipase activity annotation

The PTHR10041 PAINT file assigns GO:0008047 to ancestral node PTN000004988. The table shows whether the PANTHER 19.0 tree places each target or seed below that gain.

```text
Gain	PTN000004988	GO:0008047
Protein or seed	Leaf	Below gain
UniProtKB:A6NCL2	PTN002467521	no
UniProtKB:P04118	PTN002467524	yes
MGI:MGI:88421	PTN000005005	yes
RGD:2363	PTN000005006	yes
```

Human pancreatic colipase (P04118) descends from the annotated node. Human LRCOL1 (A6NCL2) lies outside its descendants. This gain supplies no phylogenetic evidence for enzyme activation by LRCOL1. The biological activity of the LRCOL1 branch remains open.

Reproduce from the repository root with `uv run python genes/human/LRCOL1/LRCOL1-bioinformatics/paint_scope.py .cache/panther_release/PANTHER19.0.sqlite`. The inputs are the PANTHER 19.0 tree and the tracked [PTHR10041 PAINT records](../../../../interpro/panther/PTHR10041/PTHR10041-paint.tsv).
