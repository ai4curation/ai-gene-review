# mec-12 (worm, UniProtKB:P91910) — Research & Curation Notes

## Core picture
- Alpha-tubulin required for 15-protofilament microtubules and touch [source: PMID:9885292 "15-protofilament microtubule assembly requires MEC-12 alpha-tubulin and MEC-7 beta-tubulin, which are both highly expressed in the touch receptor neurons."]; mutants lack large-diameter microtubules [source: PMID:9885292 "Some mec-12 mutants (mechanosensory-defective) lack the large-diameter microtubules that are characteristic of these neurons (15 protofilaments, as opposed to 11)."].
- Only worm alpha-tubulin with K40; null greatly reduces touch [source: PMID:20829795 "MEC-12 is the only α-tubulin with K40, and mec-12(e1607) (probable null allele22) worms have greatly reduced touch responses."].

## Key curation calls
- Core MF GO:0005200 structural constituent + GO:0005525 GTP binding; GTPase KEEP_AS_NON_CORE (by-similarity catalytic evidence, not assayed for MEC-12).
- Mitotic cell cycle IBA MARK_AS_OVER_ANNOTATED with phylo quote (family-root node; no seed shares mec-12 branch; neuronal expression) + GO_CENTRAL CHECK defect. Cytoplasm KEEP_AS_NON_CORE; microtubule-based process x3/response TOO_GENERAL; thigmotaxis/axon/cell body KEEP_AS_NON_CORE.
- Positive-regulation IGI rows MODIFY to detection/behavior with UniProt REPOINT defects. PMID:9885292 abstract erroneously calls mec-7 an alpha-tubulin gene — noted in reference_review, not relied on. WormBase verified. No provider deep-research run; WormBase MOD description + notes instead.
