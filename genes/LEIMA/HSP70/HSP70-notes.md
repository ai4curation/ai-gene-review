# HSP70 notes

2026-12-11:
- `just fetch-gene LEIMA HSP70` seeded two InterPro2GO molecular-function rows: ATP binding and ATP hydrolysis activity.
- `just fetch-gene-pmids LEIMA HSP70` found no GOA PMIDs to cache. Manual research cached the UniProt-cited original L. major HSP70 family paper, PMID:3186441, and the later Leishmania HSP70-locus paper, PMID:17054823.
- Perplexity deep research was unavailable, so the literature and PTHR19375 synthesis was recorded in `HSP70-deep-research-manual.md`.
- UniProtKB:P14834 is a fragmentary 516-aa entry with a `NON_TER` residue at 516 and a VEuPathDB cross-reference to full locus `LmjF.28.2780`.
- The sibling `genes/LEIDO/HSP70` review found the same missing PTHR19375 IBA rows on full-length P17804, and nearly all local TriTrypDB GOA snapshots lack GO-Central IBA rows. The missing HSP70-family IBA was therefore recorded as a candidate PAINT/GOA export or near-zero-IBA taxon question rather than a checked fragment-scoping conclusion or a disagreement with the family-root Hsp70 chaperone and ATPase node placements.
- The authored chaperone row mirrors PAINT with `GO:0044183` protein folding chaperone, while `core_functions` refines the activity to `GO:0140662` ATP-dependent protein folding chaperone based on the accepted ATP-binding and ATP-hydrolysis rows. The sibling `GO:0031072` and `GO:0042026` nodes remain candidate PAINT leads pending direct L. major HSP70 assays of J-protein binding or refolding. The LEIDO/HSP70 sibling review should eventually be harmonized to use the ATP-dependent child for its core function too.
