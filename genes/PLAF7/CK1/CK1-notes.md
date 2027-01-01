# PLAF7 CK1 review notes

## Evidence used

- `just fetch-gene PLAF7 CK1` seeded 18 current GOA rows for Q8IHZ9 / KC1_PLAF7
  and cached the two GOA-cited primary papers.
- `PMID:26629826` is full text in the local cache and is the main experimental
  source. It supports PfCK1 protein-serine/threonine kinase activity,
  protein-substrate phosphorylation of RON3, NAPL and ALBA4 in vitro, direct
  RON3 and CK2alpha binding by recombinant pull-down, host erythrocyte surface
  localization in rings and young trophozoites, a mature trophozoite parasite
  pool, microneme localization in merozoites and secretion of active PfCK1 into
  culture supernatants.
- `PMID:22188458` is full text in the local cache and supports a specific
  recombinant pull-down interaction between PfCK1 and PfRab5B. I used it only
  as a trafficking lead because the paper does not show that Rab5B controls
  PfCK1 export.
- `PMID:32356940` is abstract-only in the local cache. Only the abstract was
  used; it supports host GAPVD1 and SNX22 co-purification with PfCK1 and a
  trafficking hypothesis, but not a more specific molecular function.
- `just deep-research-falcon PLAF7 CK1 --fallback perplexity-lite` was attempted
  on 2026-12-06. Neither provider was available in this runtime, so the review
  was authored from the fetched UniProt, GOA and publication cache.

## Annotation decisions

- Kept the direct and Rhea/ARBA-supported Ser/Thr kinase molecular-function
  rows as core. The InterPro2GO `GO:0004672` row is true but too broad beside
  `GO:0004674` and `GO:0106310`.
- Kept `GO:0018105` and `GO:0018107` as the process-level serine and threonine
  branches of PfCK1's curated EC 2.7.11.1 kinase reaction, but used only the
  serine branch in `core_functions` because the threonyl reaction is a
  Swiss-Prot curator inference from the CK1-family reaction rather than a
  residue-resolved PfCK1 assay.
- Removed both `GO:0005515` rows under the bare protein-binding policy. The
  RON3, CK2alpha, NAPL, GAPVD1 and SNX22 interactions are not treated as false;
  they are candidate substrate or trafficking leads that do not define one
  shared, more specific PfCK1 molecular function. I considered `GO:0019901`
  protein kinase binding for the first row, but only the CK2alpha partner is a
  kinase.
- Kept `GO:0005576` extracellular region on the direct secretion row because
  GO's former extracellular-space child, `GO:0005615`, is now obsolete as
  equivalent to `GO:0005576`. Kept `GO:0020009` and `GO:0044228` from direct
  experiments and their UniProtKB-SubCell propagated rows. Kept the two
  `GO:0005737` cytoplasm rows as non-core because the trophozoite cytoplasmic
  pool is secondary to the assayed secreted active pool.
- Checked the current QuickGO `is_a`/`part_of` ancestors for `GO:0020009`
  microneme on 2026-12-06 with
  `https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0020009/ancestors?relations=is_a%2Cpart_of`.
  The returned IDs were `GO:0005575`, `GO:0005622`, `GO:0020007`,
  `GO:0020009`, `GO:0043226`, `GO:0043227`, `GO:0043229`, `GO:0043231`,
  `GO:0045177` and `GO:0110165`; `GO:0005737` cytoplasm was absent, so the
  accepted microneme rows do not make the separate mature-trophozoite cytoplasm
  rows `TOO_GENERAL` under `projects/CYTOPLASM.md`.
- Kept `GO:0005524` ATP binding as non-core: ATP is a real kinase substrate and
  Lys38 is an ATP-binding residue required for activity, but the binding term is
  a generic substrate-recognition property.

## PANTHER/PAINT note

`just paint-losses PLAF7 CK1` reported that `Q8IHZ9` is not a leaf of the local
`PTHR11909` tree even though Swiss-Prot cross-references Q8IHZ9 to `PTHR11909`.
No PAINT loss could be checked on this lineage, and the review records a
curator question about restoring PAINT placement/export for Plasmodium CK1.
