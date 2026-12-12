# A4ZZ93 / DHSL20 notes

## 2026-12-07

- `just fetch-gene LEIDO A4ZZ93` seeded three GOA rows under
  `genes/LEIDO/A4ZZ93/`. The Swiss-Prot record has no `GN` gene-name line, so
  this review uses the UniProt accession as its repo symbol and describes the
  named protein as chromosome-20 DHSL20.
- `just deep-research-falcon LEIDO A4ZZ93 --fallback perplexity-lite` failed in
  this checkout: the local deep-research tool reported only `claude_code` as an
  available provider and then failed because `agentapi` was not installed. I
  recorded a fallback synthesis in `A4ZZ93-deep-research-manual.md`.
- `just fetch-gene-pmids LEIDO A4ZZ93` found no PMIDs in the seed review.
  PMID:19880510 was already cached from the B5APK2/DHS34 review and was not
  re-fetched. PMID:23525104, which reports the T. brucei DHSp prozyme
  mechanism, was already cached from the PTHR11703 family review and was not
  re-fetched.
- `just phylo LEIDO A4ZZ93 && just paint-losses LEIDO A4ZZ93` could not run
  because `.cache/panther_release/PANTHER19.0.sqlite` is absent in this child
  checkout. The A4ZZ93 GOA snapshot has PANTHER/ARBA/InterPro IEA rows but no
  GO-Central IBA rows, and the existing `interpro/panther/PTHR11703/` snapshots
  were sufficient for the PAINT root context.
- A4ZZ93 is experimentally inactive as a standalone DHS-like paralog, not merely
  a weak sequence match. PMID:19880510 reports that DHSL20 lacks a critical
  lysine and recombinant DHSL20 had no DHS activity in vitro, while
  DHS34/B5APK2 is the active L. donovani DHS enzyme. PMID:23525104 changes the
  interpretation of that inactivity: the inactive T. brucei DHSp ortholog forms
  an activating heterotetramer with the catalytic DHSc subunit, so DHSL20 is
  likely an L. donovani DHS prozyme rather than a branch that should lose
  peptidyl-hypusine biosynthetic process outright.
- Candidate PAINT request: PTHR11703 already has a family-level request to move
  the root deoxyhypusine synthase activity and spermidine-process IBDs below
  the eubacterial outgroup. The A4ZZ93/DHSL20 row shows that a later PAINT
  pass also needs a loss or member exception for the `enables` deoxyhypusine
  synthase activity transfer to inactive DHSL20-like prozyme paralogs if the
  moved IBD would still reach A4ZZ93.
