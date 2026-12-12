# Q4FXY8 curation notes

- Fetched `LEIMA Q4FXY8` on 2026-12-12; this seeded eight GOA rows from Q4FXY8 and the three GO_REF references.
- Automated Perplexity deep research failed because only `claude_code` was available to the wrapper in this environment. I recorded the manual synthesis in `Q4FXY8-deep-research-manual.md`.
- `just phylo LEIMA Q4FXY8` could not run because `.cache/panther_release/PANTHER19.0.sqlite` is absent in this checkout. No IBA row was overruled in this review.
- `just paint-losses LEIMA Q4FXY8` tried to fetch the PTHR11741 tree from the older remote endpoint and stalled; I stopped it before editing.
- `just fetch-pmid 24033548` and `just fetch-pmid 16020728` both returned NCBI HTTP 429 rate-limit errors twice. The T. brucei EF-Ts and L. major genome papers were therefore not cached, but this review uses already-cached mammalian EF-Ts papers for orthologous experimental support of the exchange-factor activity.
