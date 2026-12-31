# egl-20 review notes (2026-12-12, DRAFT)

Accession G5EG05 (unreviewed, 393 aa, Wnt-16-like, signal peptide 1-17).
Fetch: 66 GOA annotations fetched, 64 seeded (fetch deduplicates), 64 reviewed
plus 1 NEW (GO:0035567 non-canonical Wnt signaling) = 65 rows.
`just mod-description-deep-research worm egl-20` returned `no_curated: 1` —
WormBase has no hand-written description served for egl-20, so no
deep-research-wormbase file; noted in UniProt reference_review.

## Wnt signaling / secretion / location
- Core: frizzled binding (IBA PTN000246517 + ISS from Wg, corroborated by
  MIG-1/MOM-5 genetics), Wnt signaling + canonical (IMP in QL/VA) +
  non-canonical NEW (low-dose anterior migration, repulsive guidance).
  Canonical IBA spans all Wnts at PTN000246517 and alone would over-generalize
  branch; verdict rests on direct IMP evidence. Branch is dose/receptor
  context dependent, not ligand-intrinsic.
- Cytokine activity IBA kept KEEP_AS_NON_CORE: not false for a secreted Wnt
  morphogen, routinely propagated across Wnts, but vague vs frizzled binding.
  No IBA REMOVE/MODIFY, so `just phylo` not run; `.cache/panther_release`
  absent on this machine (checked 2026-12-12).
- Location: extracellular region ACCEPT (IBA is_active_in + IEA located_in);
  secreted glycoprotein since PMID:9834184. No extracellular space/matrix row
  in GOA; UniProt ARBA "extracellular matrix" wording alone insufficient to
  MODIFY. No cytoplasm row, no bare protein-binding row.
- MODIFY: receptor tyrosine kinase binding IPI (interactor cam-1/ROR) ->
  GO:0005115 receptor tyrosine kinase-like orphan receptor binding.
- 48 KEEP_AS_NON_CORE rows are mostly redundant IGI migration/fate contexts
  from PMID:18622031 network analysis; each kept with quote, none deduplicated
  by REMOVE.

## wnt_signaling module assessment (report only, module not edited)
See final report: generic module already covers ligand secretion, Frizzled
binding, canonical/non-canonical branches; egl-20 adds a nematode exemplar
with dose-dependent branch switching and CAM-1/ROR sequestration, but no
structural module change is required.
