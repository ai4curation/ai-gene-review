# STX1B notes

- `just deep-research human STX1B --provider perplexity` failed because the local
  provider stack could not import `agentapi`; this review therefore used the seeded
  GOA rows, UniProt, PAINT context, Reactome, and cached primary publications.
- `just paint-losses human STX1B` reported no IRD or IKR loss on the human STX1B
  lineage.
- STX1B is a presynaptic Qa-SNARE. PMID:24587181 shows that Stx1b-null mouse
  neurons have reduced spontaneous quantal release, altered evoked transmission and
  a smaller readily releasable pool, and it concludes that STX1B is primarily
  involved in fast spontaneous and evoked synaptic vesicle exocytosis.
- The STX1B isoform-2 nuclear, centrosomal and spindle locations come from the
  curated UniProt record and are treated as real but non-core relative to the
  membrane-anchored presynaptic function of isoform 1.
