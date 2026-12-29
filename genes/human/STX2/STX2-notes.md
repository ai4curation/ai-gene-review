# STX2 notes

- `just deep-research human STX2 --provider perplexity` failed because the local
  provider stack could not import `agentapi`; this review therefore used the seeded
  GOA rows, UniProt, PAINT context, and cached primary publications.
- `just paint-losses human STX2` reported no IRD or IKR loss on the human STX2
  lineage.
- STX2/epimorphin keeps the conserved syntaxin Qa-SNARE activity, but cached
  evidence for several epimorphin-specific development and extracellular rows is
  abstract-only and does not expose the exact human STX2 assays behind those rows.
  Those rows are therefore marked UNDECIDED rather than rejected.
- The two presynaptic active-zone IBA rows are PAINT over-propagations from a mouse
  Stx1b-only seed. The PTHR19957 family review proposes moving those IBD assertions
  to the mammalian STX1B node so they no longer descend to STX2.
