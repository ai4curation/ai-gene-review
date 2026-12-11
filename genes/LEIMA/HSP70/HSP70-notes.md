# HSP70 notes

2026-12-11:
- `just fetch-gene LEIMA HSP70` seeded two InterPro2GO molecular-function rows: ATP binding and ATP hydrolysis activity.
- `just fetch-gene-pmids LEIMA HSP70` found no GOA PMIDs to cache. Manual research cached the UniProt-cited original L. major HSP70 family paper, PMID:3186441, and the later Leishmania HSP70-locus paper, PMID:17054823.
- Perplexity deep research was unavailable, so the literature and PTHR19375 synthesis was recorded in `HSP70-deep-research-manual.md`.
- UniProtKB:P14834 is a fragmentary 516-aa entry with a `NON_TER` residue at 516 and a VEuPathDB cross-reference to full locus `LmjF.28.2780`. The missing PTHR19375 GO-Central IBA row for `GO:0044183` was recorded as a candidate accession-scope PAINT/GOA question rather than a checked fragment-scoping conclusion or a disagreement with the family-root Hsp70 chaperone and ATPase node placements.
