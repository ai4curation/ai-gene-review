# ISTX notes

- `just fetch-gene IXOSC Q4PN35 --alias ISTX` seeded one existing GO annotation:
  a UniProt SubCell-derived `GO:0005576` extracellular-region row. The
  Swiss-Prot entry has no PANTHER family cross-reference, so the no-IBA state is
  a missing-family issue rather than a candidate PAINT request.
- Deep research could not be generated in this runtime. Falcon failed with
  `Provider 'falcon' not available. Available: claude_code`, and the
  `perplexity-lite` fallback failed with `Provider 'perplexity' not available.
  Available: claude_code`. I therefore cached and read the two primary papers
  manually: Ribeiro et al. 2006 for the salivary-gland transcript catalog, and
  Rong et al. 2016 for recombinant ISTX-I structure and Nav1.7 inhibition.
- Rong et al. expressed the mature peptide and showed whole-cell patch-clamp
  inhibition of tetrodotoxin-sensitive dorsal-root-ganglion sodium currents and
  selective inhibition of human Nav1.7/SCN9A among tested sodium-channel
  subtypes. This directly supports `GO:0008200` ion channel inhibitor activity.
- GO currently has `GO:0008200` ion channel inhibitor activity and `GO:0017080`
  sodium channel regulator activity, but it does not have a
  sodium-channel-inhibitor molecular-function child. This review therefore adds
  `GO:0008200` and requests the more exact child instead of adding both a broad
  inhibitor term and a separate broad sodium-channel regulator term.
- The paper frames ISTX-I as a tick salivary neurotoxin that might reduce host
  pain or itch signaling during feeding, but it assays recombinant peptide
  against neurons and cloned host channels rather than ISTX loss of function
  during tick feeding. I therefore did not add a biological-process term for
  regulation of host sensory signaling.
