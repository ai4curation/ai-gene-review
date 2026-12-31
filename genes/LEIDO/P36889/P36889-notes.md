# P36889 curation notes

- 2026-12-08: `just fetch-gene LEIDO P36889` seeded the P36889 review with
  four GOA rows: the UniProt EC/Rhea/PANTHER row for
  adenosylhomocysteinase activity, the UniProtKB-SubCell cytoplasm row and
  TreeGrafter rows for cytosol and L-methionine cycle.
- 2026-12-08: `just deep-research-falcon LEIDO P36889 --fallback
  perplexity-lite` failed because neither provider was available in this
  checkout. I recorded manual synthesis in `P36889-deep-research-manual.md`.
- 2026-12-08: PTHR23420 has a supported descendant loss of
  adenosylhomocysteinase activity on the Eumetazoan AHCYL-related subtree.
  The PTHR23420 family review explicitly warns that SF0 alone is not a
  catalytic boundary, so the P36889 accept decision should rest on
  target-specific EC/Rhea curation and the PAINT loss boundary, not on SF0
  membership.
- 2026-12-08: Reviewed all four GOA rows. Accepted
  adenosylhomocysteinase activity, cytosol and L-methionine cycle, and marked
  the UniProt cytoplasm row too general once the specific TreeGrafter cytosol
  row was accepted.
- 2026-12-09: The cached PANTHER 19.0 PTHR23420 tree places TreeGrafter node
  `PTN000602899` under the `PTN000602759` IBD node used by all three
  P36889-propagated rows. `just phylo` still could not emit a tracked
  `P36889-phylo.yaml` because `.cache/panther_release/PANTHER19.0.sqlite` is
  absent in this checkout.

- 2026-12-27: Yang and Borchardt measured catalytic activity of recombinant parasite SAHH. [source: PMID:11185563 "The gene encoding S-adenosylhomocysteine (AdoHcy) hydrolase in Leishmania donovani was subcloned into an expression vector (pPROK-1) and expressed in Escherichia coli."] [source: PMID:11185563 "Unlike recombinant human AdoHcy hydrolase, the catalytic activity of the recombinant L. donovani enzyme was shown to be dependent on the concentration of NAD+ in the incubation medium."] This supplies direct evidence for GO:0004013 independent of PTHR23420:SF0 membership.
- The affinity and substrate kinetics answer the earlier biochemical question. [source: PMID:11185563 "The dissociation constant (Kd) for NAD+ with the L. donovani enzyme was estimated to be 2.1 +/- 0.2 microM. The Km values for the natural substrates of the enzyme, AdoHcy, Ado, and Hcy, were determined to be 21 +/- 3, 8 +/- 2, and 82 +/- 5 microM, respectively."] The QuickGO records of human AHCY (P23526), budding yeast SAH1 (P39954) and fission yeast sah1 (O13639) carry GO:0004013 without a separate GO:0070403 row. NAD+ binding is recorded with the catalytic activity here.
