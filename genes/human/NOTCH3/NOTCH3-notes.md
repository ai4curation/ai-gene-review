# NOTCH3 review notes

- Reviewed NOTCH3 together with NOTCH2 and NOTCH4 as single-pass Notch
  receptors. NOTCH3 is the PTHR45836:SF17 human member of the
  PTN001933897 receptor clade, so the PTHR45836 Notch-signaling and
  plasma-membrane PAINT assertions are well-scoped to the human protein.
- Kept the canonical receptor, plasma membrane, cell surface, NICD
  nuclear-transcriptional and NOTCH3-autoregulation rows as core or
  near-core. Cytosolic NEXT3/NICD3 turnover and EGFR or WWP2 regulation were
  treated as downstream regulatory episodes rather than core receptor function.
- Generic protein-binding rows were removed, including high-throughput and
  interactor-specific rows that stop at GO:0005515. The homotypic
  negative-regulatory-region interface is kept as a more informative
  identical-protein-binding row.
- The root axon-guidance IBA follows the same PTHR45836 over-propagation seen in
  NOTCH2: the PAINT node is the heterogeneous family root, and its resolved
  seeds all lie in a Slit/LRR branch outside the NOTCH3 receptor lineage.
- The Reactome NOTCH3-miRNA event regulates NOTCH3 mRNA abundance. It does not
  establish ER residence by the mature NOTCH3 protein, and the UniProt
  biosynthetic transit statement is not enough to retain an ER-membrane row.
