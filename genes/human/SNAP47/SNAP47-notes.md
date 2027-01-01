# SNAP47 (human) notes

## 2026-12-09 - SNAP-25-family review for PTHR19305

Deep research could not be generated in this two-CPU lane: `just deep-research-falcon human SNAP47 --fallback perplexity-lite` failed immediately because the only configured provider was `claude_code`, and this campaign is not allowed to spawn extra sub-workers. The review instead uses the fetched GOA rows, UniProt record, cached GOA-cited publications, the generated PANTHER phylogeny for PTHR19305, and the merged SNAP23 review as the human paralog precedent.

Key family reading:

- `PTN000447753` supports the ancestral Qbc-SNARE molecular function (`GO:0005484`) and SNARE-complex membership.
- The `PTN000447754` synaptic-vesicle terms are SNAP25/Snap25-specific and over-propagate to SNAP29, SNAP47 and SNAP23-lineage proteins.
- SNAP29 is best established as an autophagy and ciliogenesis SNARE through the STX17-SNAP29-VAMP7/VAMP8 and ciliary-vesicle fusion literature.
- SNAP47 is a long endomembrane SNARE with direct evidence for the STX17-SNAP47-VAMP7/VAMP8 complex in autophagosome-lysosome fusion and BLOC-1 binding that does not make SNAP47 a BLOC-1 subunit.

SNAP47-specific cached evidence:

- PMID:38182888 shows that SNAP47 is recruited to autophagosomes through ATG8 plus PI(4,5)P2 detection and forms the autophagy STX17-SNAP47-VAMP7/VAMP8 complex [source: PMID:38182888 "SNAP47 is recruited to autophagosomes following concurrent detection of ATG8s and PI(4,5)P2 via its Pleckstrin homology domain."].
- PMID:26359495 supports a generic VAMP7 exocytic-trafficking role for SNAP47, without localizing SNAP47 itself to the plasma membrane [source: PMID:26359495 "WT and mutant SNAP-47 overexpression impaired VAMP7 exocytic activity."].
- PMID:19546860 supports BLOC-1 binding as a non-core association, not BLOC-1 membership [source: PMID:19546860 "both alternatively spliced variants of SNAP-25 (a and b) robustly interacted with BLOC-1, like SNAP-47 and unlike the related proteins SNAP-23 and -29."].
