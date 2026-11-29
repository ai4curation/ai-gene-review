# MEP1A notes

2026-11-29: `just deep-research-falcon human MEP1A --fallback perplexity-lite` could not run in this checkout because neither provider is available here. This review therefore used the local UniProtKB record, QuickGO GOA export, cached PANTHER PTHR10127 PAINT slice, and cached publication abstracts/full texts.

All GO:0005515 annotations in this family PR are bare protein-binding rows; the root protein-binding policy removes GO:0005515 because it is uninformative.

No production GO-CAM in `gocams/index.tsv` names MEP1A or its UniProt accession. PTHR10127 does not define a reusable multi-step module in this review: ASTL catalyzes a single ZP2-cleavage step in the fertilization block, and MEP1A/MEP1B form a protease complex rather than a pathway with at least two separable reactions.

PMID:11487543 is an HDA intestinal epithelial-cell exosome study; the cached abstract does not name MEP1A, so the GO:0070062 row is treated as proteomic cargo rather than a core meprin-alpha location.
