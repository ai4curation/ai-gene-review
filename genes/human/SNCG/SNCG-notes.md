# SNCG notes

2026-12-07:
- Perplexity-lite deep research failed in this worktree because the wrapper reported only `claude_code` as
  an available provider; I used the GOA-cached primary papers, UniProt and targeted extra PMIDs instead.
- PANTHER PAINT slicing for `PTHR13820` was attempted once but stalled while resolving PTN nodes; the IBA
  rows were therefore judged by their GOA WITH/FROM donors and by direct synuclein-family literature rather
  than a fresh `PTHR13820-paint.tsv`.
- PMID:11746666 is abstract-only but gives the row-specific evidence behind UniProt's gamma-synuclein
  centrosome, spindle and perinuclear-region localization statements.
- PMID:35417693 showed that gamma-synuclein binds synaptic-vesicle-like liposomes less avidly than alpha-synuclein
  and can reduce alpha-synuclein's membrane-bound pool, but it also found gamma-synuclein is much less synaptic
  than alpha- or beta-synuclein. I treated the shared PANTHER synaptic process rows as over-propagated from
  alpha-synuclein.
- I found direct Cu(I) support for alpha- and beta-synuclein in the PAINT donors, but no cached or targeted
  primary source showing gamma-synuclein Cu(I) coordination.
