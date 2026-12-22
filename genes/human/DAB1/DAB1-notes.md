# DAB1 notes

Deep research was unavailable for this run because the configured deep-research wrapper only exposed `claude_code`, and the attempted Falcon/Perplexity fallback failed before creating provider output.

## Review notes

- PTHR47695 places human DAB1 in PANTHER:PTHR47695:SF4, the official DISABLED HOMOLOG 1 subfamily.
- The UniProt FUNCTION line summarizes the conserved Reelin role: DAB1 is the signaling adaptor for RELN-bound VLDLR/LRP8 and mediates intracellular transduction by docking proteins through its phosphotyrosine residues and PID domain.
- The existing `modules/reelin_signaling.yaml` already models the human Reelin module and references the two production human GO-CAMs that include DAB1 as a signaling adaptor, `66187e4700002704` and `66187e4700002778`.
- The 51 GO:0005515 rows are all bare IntAct/BioPlex IPIs. They are useful as partner observations but not as distinct DAB1 molecular functions.
- The PTHR47695 PTN002599543 neuron-migration IBD is DAB1-subfamily-specific and sound. The root cytoplasm IBD is true but broad relative to the cytosol rows in the Reelin GO-CAM reactions.
