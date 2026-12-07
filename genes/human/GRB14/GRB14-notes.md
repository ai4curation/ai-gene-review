# GRB14 review notes

Deep research through `just deep-research-falcon human GRB14 --fallback perplexity-lite`
was unavailable in this checkout because Rosalind exposed only the `claude_code`
provider. This review was therefore built from the cached UniProt and GOA records,
the PTHR11243 PAINT/phylo context, and primary papers cached with `fetch-gene` or
`fetch-pmid`.

- Core function: GRB14 is a BPS/SH2 insulin-receptor adaptor and inhibitor.
  PMID:11726652 shows early insulin-stimulated IR binding and direct inhibition of
  IR catalytic activity, while PMID:16246733 resolves the BPS region bound to the
  insulin-receptor tyrosine kinase domain.
- The PDK1 branch in PMID:15210700 is direct evidence for adaptor activity at the
  activated insulin receptor and for insulin-signal transduction, but it does not
  change the dominant negative-regulatory role of GRB14.
- The GO:0030971 receptor tyrosine kinase binding row is sound but too broad for
  PMID:16246733: that paper is specifically insulin-receptor binding. The DisProt
  GO:0060090 molecular adaptor activity row is likewise correct but should use the
  more precise GO:0030159 signaling receptor complex adaptor activity term supported
  by PDK1 recruitment to the activated insulin receptor.
