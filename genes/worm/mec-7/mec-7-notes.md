# mec-7 (worm, UniProtKB:P12456) — Research & Curation Notes

## Core picture
- Beta-tubulin required for 15-protofilament microtubules [source: PMID:7983175 "mec-7, a beta-tubulin gene required for the production of 15-protofilament microtubules in the nematode Caenorhabditis elegans"]; assembly requires MEC-12 alpha- and MEC-7 beta-tubulin [source: PMID:9885292 "15-protofilament microtubule assembly requires MEC-12 alpha-tubulin and MEC-7 beta-tubulin, which are both highly expressed in the touch receptor neurons."].
- Dosage modifies mec-15 phenotypes [source: PMID:19652181 "all mec-15 phenotypes can be dominantly suppressed by mutations in mec-7, which encodes a beta-tubulin, and dominantly enhanced by mutations in mec-12, which encodes an alpha-tubulin."].

## Key curation calls
- Core MF GO:0005200 structural constituent of cytoskeleton + GO:0005525 GTP binding (conserved binding residues, GTP-domain mutations); GTPase activity KEEP_AS_NON_CORE (not assayed for this isotype; UniProt cap text attributes GTPase to alpha-tubulin).
- Mitotic cell cycle IBA MARK_AS_OVER_ANNOTATED with phylo quote (family-root node PTN000172598; neuronal tubulin, no mitotic role) + GO_CENTRAL CHECK defect. Cytoplasm IBA KEEP_AS_NON_CORE per cytoplasm policy; cytoskeleton/microtubule-based process/response TOO_GENERAL; general sensory-perception IMP MODIFY to touch detection.
- Positive-regulation IGI rows MODIFY to detection/behavior with UniProt REPOINT defects. PMID:7227647 cached stub (no abstract) marked UNVERIFIED; PMID:8187641 abstract does not show MEC-7 localization, support repointed to PMID:7983175. WormBase verified. No provider deep-research run; WormBase MOD description + notes instead.
