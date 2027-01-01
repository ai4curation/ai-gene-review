# SNAP25 (human) notes

## 2026-12-09 - SNAP-25-family review for PTHR19305

Deep research could not be generated in this two-CPU lane: `just deep-research-falcon human SNAP25 --fallback perplexity-lite` failed immediately because the only configured provider was `claude_code`, and this campaign is not allowed to spawn extra sub-workers. The review instead uses the fetched GOA rows, UniProt record, cached GOA-cited publications, the generated PANTHER phylogeny for PTHR19305, and the merged SNAP23 review as the human paralog precedent.

Key family reading:

- `PTN000447753` supports the ancestral Qbc-SNARE molecular function (`GO:0005484`) and SNARE-complex membership.
- The `PTN000447754` synaptic-vesicle terms are SNAP25/Snap25-specific and over-propagate to SNAP29, SNAP47 and SNAP23-lineage proteins.
- SNAP29 is best established as an autophagy and ciliogenesis SNARE through the STX17-SNAP29-VAMP7/VAMP8 and ciliary-vesicle fusion literature.
- SNAP47 is a long endomembrane SNARE with direct evidence for the STX17-SNAP47-VAMP7/VAMP8 complex in autophagosome-lysosome fusion and BLOC-1 binding that does not make SNAP47 a BLOC-1 subunit.

SNAP25-specific cached evidence:

- PMID:26635000 records that presynaptic syntaxin-1, SNAP-25 and VAMP-2 are the fundamental neurotransmitter-release SNAREs and distinguishes SNAP25/syntaxin-1 on the presynaptic membrane from VAMP2 on the synaptic-vesicle membrane [source: PMID:26635000 "Presynaptic SNARE (soluble N-ethylmaleimide sensitive factor attachment protein receptors) proteins, Syntaxin1 (Stx1), SNAP-25 and VAMP-2/synaptobrevin-2 are fundamental to neurotransmitter release."].
- PMID:19546860 shows that SNAP25 and SNAP47 bind BLOC-1 without making either Qbc-SNARE a BLOC-1 subunit [source: PMID:19546860 "both alternatively spliced variants of SNAP-25 (a and b) robustly interacted with BLOC-1, like SNAP-47 and unlike the related proteins SNAP-23 and -29."].
- PMID:8760387 establishes SNAP25 A and B isoforms outside neurons in insulin-responsive tissue rather than supporting the UniProt neurotransmitter-uptake mapping from the cached abstract alone [source: PMID:8760387 "human insulin-responsive tissues. It describes the isolation and characterization of cDNA molecules encoding SNAP-25 A and B isoforms"].
