# INPP5B review notes

Deep research through `perplexity-lite` was unavailable in this checkout because only the `claude_code` provider was configured. I therefore reviewed the Swiss-Prot record, QuickGO/GOA rows, Reactome event caches, the generated PAINT/phylo slices and the cached primary papers directly.

INPP5B is the OCRL-related type II 5-phosphatase. Its direct catalytic evidence supports PtdIns(4,5)P2 and soluble Ins(1,4,5)P3 activity [PMID:7721860]. Reactome additionally curates the plasma-membrane Ins(1,3,4,5)P4/Ins(1,4,5)P3 reactions. Williams et al. report Golgi and ERGIC localization through RAB binding [PMID:17956944].

The OCRL neuron-projection PAINT row is too deep for INPP5B: the only seed on that row is human OCRL, while INPP5B is outside the seed clade in `INPP5B-phylo.yaml`.
