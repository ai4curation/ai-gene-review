# RECQL4 review notes

## 2026-11-29 manual RecQ-family review

`just deep-research-falcon human WRN --fallback perplexity-lite` failed before provider output because the local
deep-research configuration exposed only `claude_code`, not `falcon` or `perplexity`. I therefore used the fetched
GOA/UniProt records, the cached RECQL4 primary papers, and the PTHR13710 PAINT context directly.

- RECQL4 combines an Sld2-like amino-terminal region with a carboxyl-terminal RecQ ATPase/helicase module.
  PMID:19177149 directly established RECQL4 DNA helicase and annealing activities, and the later structure paper
  confirmed ATP-dependent unwinding of 3-prime-overhang DNA by the helicase core [source: PMID:28653661 "RecQ4 exerts a helicase mechanism"].
- The older NOT row for 3-prime-to-5-prime DNA helicase activity was removed: PMID:19177149 demonstrated
  helicase activity without assigning polarity, and PMID:28653661 plus UniProt now support the positive
  3-prime-to-5-prime term.
- RECQL4's telomeric function is directly supported by the telomere-maintenance paper, which reports that RECQL4
  localizes to telomeres and resolves telomeric D-loop substrates with help from shelterin proteins [source: PMID:22039056 "RECQL4 resolves telomeric D-loop structures"].
- Cytoplasmic RECQL4 rows were kept non-core where the cited human UBR paper or UniProt transit through
  extranuclear pools supported them, but they were not used to place the core DNA-unwinding and telomere functions
  outside the nucleus.
- PMID:28653661 summarizes the reported N-terminal mitochondrial localization sequence and describes RECQL4 as
  present in mitochondria as well as cytosol and nucleus; no mitochondrion GOA row is present here, so the review
  records the extranuclear pool as a question rather than adding a new component assertion.
- Protein-binding screen rows against shelterin and UBR partners were not collapsed into one action: each GOA row
  was reviewed separately, preserving its WITH/FROM entity, and removed only because the bare binding term is
  uninformative under the project policy.
