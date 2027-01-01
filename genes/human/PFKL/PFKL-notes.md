# PFKL review notes

## 2026-11-29 family review

- Scope: human `PTHR13697` ATP-dependent 6-phosphofructokinase family review for `PFKL`,
  `PFKM`, and `PFKP`. `PFKL` was the seed; `PFKM` had a partial older review that was
  modernized in the same family pass.
- Deep research: automated Perplexity deep research was unavailable in this checkout
  (`agentapi` provider stack missing), so the review used the cached GOA rows, UniProt,
  the existing `PTHR13697` family review, Reactome caches, and the locally cached
  publications directly.
- PAINT: `just paint-losses human PFKL` reported no IRD or IKR loss on the PFKL lineage.
  The PTN000344216 IBA rows for `GO:0003872`, `GO:0005945`, `GO:0070095`, `GO:0006002`,
  `GO:0030388`, and `GO:0061621` are in scope for PFKL. The animal membrane IBD at
  PTN000344223 is not a convincing active-in-membrane assertion for this soluble
  cytosolic enzyme and was marked over-annotated.
- Core function: PFKL is the liver-type PFK-1 subunit. The core activity is the
  cytosolic ATP-dependent phosphorylation of beta-D-fructose 6-phosphate to
  beta-D-fructose 1,6-bisphosphate in a PFK tetramer, contributing directly to
  glycolysis, fructose 6-phosphate metabolism, and fructose 1,6-bisphosphate
  metabolism.
- Classic isozyme evidence:
  - PMID:6444721 is abstract-only but directly supports human M/L PFK tetramers, with
    liver PFK as L4 and erythrocyte PFK as all M/L combinations.
  - PMID:6227635, PMID:6444532, and PMID:2960695 are abstract-only but support the
    muscle/liver subunit model through PFK deficiency cases whose residual erythrocyte
    PFK shifts toward L4 when M-containing isozymes are lost.
  - PMID:6451249 has only a PubMed title in the cache. Reactome uses it for the PFK
    event, but rows from this paper were accepted using independent UniProt/Reactome
    support rather than quoting unavailable text.
- PFKL-specific regulation: PMID:22923583 is full text and directly shows
  O-GlcNAcylation of PFK1 at Ser529, inhibition of PFK activity, and redirection of
  glucose flux. The 6-phosphofructokinase and glycolysis rows from this paper are valid;
  the broad `response to glucose` row was marked over-annotated because the paper assays
  regulation of PFK1 and downstream metabolic flux rather than PFKL executing a
  glucose-response process.
- Peripheral and unresolved localizations: Reactome neutrophil-degranulation rows place
  PFKL in secretory/ficolin-1 granule lumen and extracellular-region events, and several
  HDA rows place PFKL in exosomes. The available Reactome and publication caches do not
  expose participant tables that name PFKL for those exact compartments, so these rows
  were left unresolved instead of being treated as core.
- Protein interactions: all bare `GO:0005515` rows were removed per the project
  protein-binding policy. `GO:0042802` and `GO:0019900` rows that reflect PFK subunit
  oligomerization were kept as non-core because the informative core annotation is the
  tetrameric `GO:0005945` 6-phosphofructokinase complex.
