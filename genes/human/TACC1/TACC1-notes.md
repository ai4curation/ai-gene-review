# TACC1 manual review notes

Perplexity deep research was unavailable in this workspace (`Provider 'perplexity' not available. Available: claude_code`), so this review used the cached UniProt/GOA/PANTHER records and the seeded primary literature caches.

## Nuclear-receptor arm

PMID:20078863 is the main human TACC1 paper. Its abstract reports that TACC1 binding to thyroid hormone receptors and several other nuclear receptors was detected by yeast two-hybrid and confirmed by GST pulldown, colocalization, and co-IP; F9 cells placed endogenous TACC1 in a chromatin-enriched nuclear fraction where it interacted with RARalpha; and TACC1 knockdown reduced RARalpha and TRalpha ligand-dependent transcriptional activity while partially delocalizing TR from the nucleus to cytoplasm. The supplemental captions also name TRalpha1/TRalpha2 and the RARalpha, PPARG, ERalpha, RXRalpha and GR co-IP panel. That supports GO:0016922 nuclear receptor binding and the live GO:0042975 PPAR-binding row; the retired receptor-specific GO rows should be carried only as modifications to live nuclear receptor binding.

## HPA rows

Manual lookup of the Human Protein Atlas subcellular page for ENSG00000147526 on 2026-12-06 reported Cytosol as TACC1's approved Main location.

## Centrosome/cytokinesis arm

TACC1 is much less directly worked out at the mitotic spindle than TACC3. UniProt curates weak mitotic centrosome localization and midbody colocalization with AURKC from PMID:21531210. Those rows are kept as non-core locations/processes. The inherited PTN000357964/PTN000357967 neurogenesis and nuclear-migration rows come from a supported vertebrate TACC node and are kept as broad developmental context, whereas the PTN000357967 cytosol row rests on the human TACC2 seed alone and supports a peripheral TACC1 cytosol localization without showing that TACC-family activity occurs in the cytosol.

## Bare protein-binding rows

The IntAct rows to CKAP5, YEATS4, HTT, MEMO1, SH2D4A and BioPlex/HuRI partners all assert only GO:0005515 protein binding. They remain one row per GOA line but are removed under the project protein-binding policy as generic interaction annotations rather than core TACC1 molecular functions.
