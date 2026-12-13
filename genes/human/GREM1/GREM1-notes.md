# GREM1 curation notes

## Evidence review

- `just deep-research-falcon human GREM1 --fallback perplexity-lite --timeout 600` could not reach Falcon or Perplexity; the review was built manually from cached UniProt, GOA, PAINT/phylo context, the cached publication records, and GO issue 6717.
- The conserved DAN-family role is extracellular BMP antagonism. The cached GREM1-specific and PANTHER evidence support Gremlin-1 as a secreted BMP-binding inhibitor rather than as a BMP receptor ligand.
- GO issue 6717 clarifies that `GO:0016015` morphogen activity now sits under receptor ligand activity and is no longer suitable for BMP antagonists that sequester ligands without activating a receptor.
- PMID:27036124 directly supports GREM1 binding BMP2 and forming the BMP2/Gremlin-1 assembly.
- PMID:20660291 is abstract-only in the local cache, but the abstract directly states that Gremlin binds VEGFR2 and activates VEGFR2-dependent angiogenic responses. This justifies keeping the KDR-binding and receptor-tyrosine-kinase activator rows while treating downstream endothelial migration and angiogenesis rows as peripheral.
- The PTHR15283 root PAINT `GO:0048018` IBD is too broad for the family. GREM1 has independent VEGFR2/KDR agonist evidence, so its own IBA rows for receptor ligand activity are accepted on that direct evidence even though the family-level root placement should be retired.
