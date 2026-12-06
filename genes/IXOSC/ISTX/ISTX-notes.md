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
  subtypes. This directly supports `GO:0019871` sodium channel inhibitor
  activity; no new GO molecular-function term is needed.
- The paper frames ISTX-I as a tick salivary neurotoxin that might reduce host
  pain or itch signaling during feeding, but it assays recombinant peptide
  against neurons and cloned host channels rather than ISTX loss of function
  during tick feeding. I therefore did not add a biological-process term for
  regulation of host sensory signaling.
- I did not add `GO:0090729` toxin activity from the toxin-related UniProt
  keywords. Rong et al. frame ISTX-I as a salivary analgesic that may dampen
  host sensory signaling at a tick feeding site, not as a prey-incapacitating
  toxin or a pathogenesis effector.
- The Swiss-Prot entry annotates a 65-residue chain spanning precursor
  residues 24 to 88, but its PDB cross-reference assigns the 2NDI NMR structure
  to residues 42 to 86 and all three experimentally mapped disulfide bonds are
  within residues 43 to 79. Residues 24 to 41 may therefore be an unannotated
  propeptide, but the mature-chain start is only a candidate UniProt check
  because the full Rong et al. methods available in the cached article describe
  recombinant ISTX-I expression without naming the cloned precursor interval.
