# SNAP29 (human) notes

## 2026-12-09 - SNAP-25-family review for PTHR19305

Deep research could not be generated in this two-CPU lane: `just deep-research-falcon human SNAP29 --fallback perplexity-lite` failed immediately because the only configured provider was `claude_code`, and this campaign is not allowed to spawn extra sub-workers. The review instead uses the fetched GOA rows, UniProt record, cached GOA-cited publications, the generated PANTHER phylogeny for PTHR19305, and the merged SNAP23 review as the human paralog precedent.

Key family reading:

- `PTN000447753` supports the ancestral Qbc-SNARE molecular function (`GO:0005484`) and SNARE-complex membership.
- The `PTN000447754` synaptic-vesicle terms are SNAP25/Snap25-specific and over-propagate to SNAP29, SNAP47 and SNAP23-lineage proteins.
- SNAP29 is best established as an autophagy and ciliogenesis SNARE through the STX17-SNAP29-VAMP7/VAMP8 and ciliary-vesicle fusion literature.
- SNAP47 is a long endomembrane SNARE with direct evidence for the STX17-SNAP47-VAMP7/VAMP8 complex in autophagosome-lysosome fusion and BLOC-1 binding that does not make SNAP47 a BLOC-1 subunit.

SNAP29-specific cached evidence:

- PMID:25686604 supports SNAP29 as the Qbc component of the STX17-SNAP29-VAMP8 autophagic t-SNARE complex [PMID:25686604; not found word for word in our copy: STX17, SNAP29 and the vesicle (v)-SNARE VAMP8 (vesicle-associated membrane protein 8) form a SNARE complex].
- PMID:38182888 preserves SNAP29's starvation-induced autophagy role while distinguishing it from SNAP47's default role in non-starvation selective autophagy [source: PMID:38182888 "Two SNAP29-containing SNARE complexes have been extensively studied in starvation-induced bulk autophagy"].
