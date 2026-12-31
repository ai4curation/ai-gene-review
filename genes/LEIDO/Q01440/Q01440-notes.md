# Q01440 notes

## 2026-12-09

- Started a content-only review for Leishmania donovani Q01440 from
  UniProtKB:Q01440 on the fresh-main branch
  `cmungall/aigr-ros-tritryp-leido-gtr1-20261209`.
- `just fetch-gene LEIDO GTR1` did not resolve because the Swiss-Prot record
  has entry name `GTR1_LEIDO` but no gene name; `just fetch-gene LEIDO Q01440`
  seeded four GO_REF electronic rows under `genes/LEIDO/Q01440`.
- The automated Falcon/Perplexity deep-research providers were unavailable in
  this runtime, so I wrote `Q01440-deep-research-manual.md` from the cached
  primary literature and the UniProt record.
- Candidate IBA scope query, not an asserted PAINT defect: Q01440 receives
  PANTHER-backed GO_REF:0000120 rows through PTN000628367 in PTHR48020, but
  Leishmania donovani has no GO-Central IBA rows because LEIDO is absent from
  the PAINT reference-taxon set.
