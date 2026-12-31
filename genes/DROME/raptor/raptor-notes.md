# raptor (Q9W437) curation notes

Deep research: `raptor-deep-research-falcon.md` (falcon; the wrapper reported a 600 s timeout but the run completed later). Folded in as an EDIT; its conclusions agree with the review and it is cited in the core function.

## Literature journal

- raptor knockdown decreases S6K Thr398 phosphorylation and S6K-driven overgrowth
  [source: PMID:17462592 "However, the knockdown of another TOR binding partner, raptor, decreased S6K-Thr-398 phosphorylation and inhibited S6K-induced cell overgrowth."]
- raptor depletion causes premature autophagy in dying midgut
  [source: PMID:25882046 "raptor depletion resulted in premature autophagy similar to Tor ablation, suggesting that raptor and Tor function in TORC1 and negatively regulates autophagy in this cell death context"]
- TORC1 negative feedback on Akt
  [source: PMID:20585550 "Under wild-type conditions, negative feedback to the PI3K/Akt signaling branch is mediated by TORC1 (containing TOR, Lst8 and Raptor), independently of S6K."]
- Muscle raptor knockdown blocks eclosion
  [source: PMID:25866192 "muscle-specific knockdown of Raptor causes flies to be too weak to emerge from their pupal cases during eclosion"]
- NMJ: raptor knockdown does not phenocopy Tsc2/rictor overgrowth
  [source: PMID:23393158 "Increased synaptic growth was also observed in rictor mutants, while raptor knockdown did not phenocopy the TSC mutant phenotype"]

## Curation decisions

- Core: protein-macromolecule adaptor (substrate-recruiting scaffold) in TORC1; TORC1 signaling, positive
  regulation of cell size, negative regulation of macroautophagy (sign checked; same as mTor).
- TOR signaling MODIFY -> TORC1 signaling; regulation of autophagy MODIFY -> negative regulation of macroautophagy.
- NMJ negative regulation and axon-guidance positive regulation UNDECIDED (sign not supported by the
  cached abstracts; same decision as mTor for axon guidance).
