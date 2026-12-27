# NT1.2 notes

## 2026-12-07

- Started a content-only review for Leishmania donovani NT1.2 from
  UniProtKB:O76269 on the fresh-main branch
  `cmungall/aigr-ros-tritryp-leido-nt12-20261207`.
- `just fetch-gene LEIDO NT1.2` seeded four GO_REF electronic rows:
  nucleoside transmembrane transporter activity, plasma membrane, membrane, and
  nucleoside transmembrane transport.
- The automated Falcon/Perplexity deep-research providers were unavailable in
  this runtime, so I wrote `NT1.2-deep-research-manual.md` from the cached
  NT1.2 primary literature and UniProt record.
- Candidate IBA scope query, not an asserted PAINT defect: O76269 receives
  PANTHER-backed GO_REF:0000120 rows through PTN000035879 in PTHR10332, but
  Leishmania donovani has no GO-Central IBA rows because LEIDO is absent from
  the PAINT reference-taxon set.
