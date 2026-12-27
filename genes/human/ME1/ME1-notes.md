# ME1 curation notes

- Seeded `ME1` for the human malic enzyme family split covering `ME1`, `ME2`, and `ME3` in PANTHER:PTHR23406.
- Deep research was unavailable in this environment: `just deep-research-falcon human ME1 --fallback perplexity-lite` failed because only the `claude_code` provider was reported by the wrapper.
- Review will be built from the cached UniProt and GOA records, PANTHER family metadata, and the primary publications cached from the GOA references.
- ME1 is the cytosolic NADP-dependent paralog. PMID:7622060 cloned human liver
  ME1 and reported that the recombinant protein has NADP-dependent malate oxidoreductase
  activity and is virtually inactive with NAD. PMID:7757881 purified the human
  brain cytosolic enzyme, identified it as an apparent homotetramer, and measured
  oxaloacetate decarboxylation at only about 24% of the maximum NADP-dependent
  malate decarboxylation rate. PMID:8187880 showed that the human tumor-cell cytosolic
  NADP-dependent enzyme is the same housekeeping ME1 rather than a tumor-specific
  isoform. PMID:8804575 supports Mn2+/NADP+ kinetics for a breast-cancer-cell
  cDNA.
- Curation calls: direct generic `GO:0004470` rows were modified to `GO:0004473`,
  while the generic InterPro2GO family row was kept because that source stops at
  "malic enzyme". The ME1 mitochondrial IBA row from PTN001157886 was removed
  as propagation of the mitochondrial ME2/ME3 clade onto experimentally cytosolic
  ME1. `GO:0008948` was kept as a non-core oxaloacetate side activity. Exact NAD
  and ADP binding were removed because ME1 is NADP-dependent and the InterPro
  NAD(P)-binding domain or the ADP moiety of NADP do not support free NAD/ADP
  binding annotations.
