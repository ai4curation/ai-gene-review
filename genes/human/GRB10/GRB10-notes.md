# GRB10 review notes

Deep research through `just deep-research-falcon human GRB10 --fallback perplexity-lite`
was unavailable in this checkout because Rosalind exposed only the `claude_code`
provider. This review was therefore built from the cached UniProt and GOA records,
the PTHR11243 PAINT/phylo context, and primary papers cached with `fetch-gene` or
`fetch-pmid`.

- Core function: GRB10 is a signaling receptor complex adaptor for activated insulin
  and related receptor tyrosine kinases. PMID:15664450 shows that the C-terminal
  region binds phosphotyrosine residues in insulin receptors and that full-length
  GRB10 inhibits insulin-stimulated receptor autophosphorylation and glucose uptake.
  PMID:12493740 shows the IRS/PI3K/AKT inhibitory mechanism, and PMID:16434550
  supports an additional insulin-receptor degradation mechanism.
- PAINT: the GRB10 IBA rows for insulin receptor binding, signaling receptor complex
  adaptor activity, intracellular signal transduction, Wnt signaling and negative
  regulation of insulin receptor signaling are on the correct vertebrate GRB10 branch
  or its immediate GRB10/GRB14 ancestor; no PAINT loss applies on the GRB10 lineage.
- Non-core branches: LRP6/Wnt, VEGFR2/NEDD4, FLT3, and mTORC1/thermogenesis are
  retained as context-specific extensions of GRB10 adaptor biology rather than the
  receptor-inhibitory core.
- Phosphorylated GRB10 binds 14-3-3 proteins through Ser428. The five YWHA-family
  bare protein-binding rows are still removed under the repository policy, but the
  specific 14-3-3 protein binding activity is proposed from PMID:15722337.
