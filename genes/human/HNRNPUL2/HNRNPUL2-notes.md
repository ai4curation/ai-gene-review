# HNRNPUL2 review notes

## 2026-12-05 manual review

Automated deep research was not available in this checkout: the attempted
`perplexity` provider was unavailable and only `claude_code` was exposed. I
therefore assembled the review manually from the fetched UniProt and GOA records
and the PTHR12381 PAINT/phylogenetic reports.

HNRNPUL2 has a sparse direct literature record compared with HNRNPU and
HNRNPUL1. I kept the conserved nuclear RNA-binding claim because PAINT places
`GO:0003723` RNA binding at the PTHR12381 root and the protein retains the
HNRNP U-like SAP, SPRY and AAA-domain architecture. I left exact HPA
nucleoplasm and Ensembl synapse transfers `UNDECIDED`, because the cached rows
do not expose HNRNPUL2-specific evidence for those locations.

`just paint-losses human HNRNPUL2` reported no IRD or IKR loss on the HNRNPUL2
lineage. Nevertheless, the family-root `GO:0000380` alternative-splicing node
was marked over-propagated for HNRNPUL2: the HNRNPUL2 phylogenetic report says
the single resolved zebrafish splicing seed "is a paralog of HNRNPUL2", whereas
the same seed is orthologous on the HNRNPUL1 side of PTHR12381.

The NK-cell membrane-proteome row was also marked over-annotated. Its abstract
supports a high-throughput membrane-proteome detection, not a stable membrane
role for this nuclear HNRNP U-like RNA-binding paralog.
