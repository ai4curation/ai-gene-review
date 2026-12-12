# GBP130 notes

## Search and provider notes

- `just deep-research-falcon PLAF7 GBP130 --fallback perplexity-lite` failed
  because neither `falcon` nor the `perplexity-lite` fallback was available in
  this checkout; only `claude_code` was reported as available. I used a manual
  PubMed/UniProt pass instead of creating a fake `-deep-research-*` file.
- GOA seeded PMID:15591202 and PMID:18614010. PMID:15591202 is abstract-only in
  the local cache, so I used only its abstract.
- The UniProt ISS donor `P02895` is an older *P. falciparum* GBP130 entry from
  FCR-3/Gambia and FC27 work. I added its three primary support papers,
  PMID:3512098, PMID:3553939 and PMID:6206188; all three are abstract-only in
  the local cache.
- A PubMed search for `GBP130`, `PF10_0159` and `PF3D7_1016300` found a 2026
  3D7 paper, PMID:42206825, showing PfGBP130 at the infected red-cell surface
  and identifying LFA-1 as a host integrin receptor. That paper is full text in
  the cache and drives the new `integrin binding`, `host cell surface receptor
  binding`, `symbiont-mediated activation of host signal transduction pathway
  via agonism of host cell surface receptor` and `host cell plasma membrane`
  rows.

## PANTHER and PAINT

- `just fetch-gene PLAF7 GBP130` reported no PANTHER family in the UniProt
  record, and `just paint-losses PLAF7 GBP130` therefore had no PTN lineage to
  check.
- GBP130 still receives no IBA annotations. The missing PTN family is the first
  blocker: Q8I6U8 has Pfam `PF02526`/InterPro `IPR003681` repeat signatures and
  no PAINT tree.
- The review records a suggested PANTHER family question for Plasmodium
  GBP-repeat proteins because they now have direct 3D7 evidence for host plasma
  membrane exposure, LFA-1/integrin host receptor binding, and LFA-1-dependent
  host signalling agonism, plus older same-locus evidence for host glycophorin
  binding in FCR-3/FC27 GBP130. I left 3D7 glycophorin/carbohydrate binding and
  invasion as an explicit question because the direct glycophorin-binding
  literature used the older P02895 donor.
