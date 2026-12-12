# B5APK2 / DHS notes

## 2026-12-06 Review

- `just fetch-gene LEIDO DHS` did not resolve because the reviewed
  *L. donovani* DHS34 UniProt entry has no `GN` gene-name line; fetching by
  accession `B5APK2` seeded seven GOA rows under `genes/LEIDO/B5APK2/`.
- `just deep-research-falcon LEIDO B5APK2 --fallback perplexity-lite` failed
  because neither Falcon nor Perplexity was available through
  `deep-research-client`, so the literature synthesis lives in
  `B5APK2-deep-research-manual.md`.
- `just mod-description-deep-research LEIDO B5APK2` skipped as expected because
  LEIDO has no configured MOD description provider.
- The only seeded PMID was PMID:19880510, which was newly cached as
  `publications/PMID_19880510.md`; PMC XML was unavailable and the cache is
  abstract-only.
- Candidate IBA scope query, not an asserted PAINT placement defect: B5APK2 is
  in PANTHER `PTHR11703:SF1`, PTHR11703 has PAINT IBD rows for
  `GO:0034038` deoxyhypusine synthase activity, `GO:0008216` polyamine
  metabolic process, and `GO:0005737` cytoplasm, and this zero-IBA *L. donovani*
  GOA snapshot receives TreeGrafter/combined automated GO_REF rows but no
  GO-Central IBA rows.
- The first AI review round asked for the weak cytoplasm-row support to be
  replaced with the cached PTHR11703 PAINT IBD row, for the description to avoid
  adding the unobserved promastigote life-stage detail to the genetic
  essentiality result, and for the PAINT notes to mention the third
  `GO:0008216` IBD row.
