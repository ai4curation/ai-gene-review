# LIPC notes

## 2026-12-12 manual review

Deep research was unavailable: `deep-research-client` reported only the `claude_code` provider and `agentapi` was absent. I used the cached UniProt record, the seeded GOA rows, the PTHR11610 PAINT/family review, and the cached primary papers instead.

LIPC/hepatic lipase is a secreted dimeric vascular lipase. The decisive direct support is PMID:26193433, which assays recombinant human HL on native human HDL, LDL and VLDL labeled in PC or TAG. PMID:7592706 and PMID:12032167 place HL between LPL and EL in the TAG-versus-phospholipid preference spectrum.

The PTHR11610 family review scopes `GO:0008970` and `GO:0034375` onto the hepatic/endothelial vascular lipase branch and `GO:0006633` away from the family. The inherited `GO:0004465` node is seeded by LPL orthologs only, so LIPC is kept out of the LPL EC-specific term while retaining `GO:0004806`.
