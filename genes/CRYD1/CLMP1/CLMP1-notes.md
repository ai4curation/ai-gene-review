# CLMP1 manual notes

## Scope

- Target: UniProtKB:P0CP18 / `CLMP1_CRYD1`, the Cryptococcus deneoformans
  JEC21 clampless protein Clp1 encoded by the ordered locus `CNB01190`.
- GOA has two direct UniProt IMP rows, `GO:0000905` sporocarp development
  involved in asexual reproduction and `GO:0000909` sporocarp development
  involved in sexual reproduction, both from Ekena et al. 2008.
- The reviewed UniProt record contains no PANTHER family cross-reference and
  GOA has no PAINT IBA rows for this entry, so the review rests on the direct
  Ekena et al. mutant paper rather than phylogenetic propagation.
- A 2026-12-12 QuickGO lookup for `GO:0000905` defined the term as "The
  formation of a spore-bearing structure by fungus where spores will arise from
  asexual reproduction." and returned the related synonyms "haploid fruiting",
  "homokaryotic fruiting", and "monokaryotic fruiting".

## PMID:17993575

The repository cache for PMID:17993575 is abstract-only, although the record
points at PMC2224147. I checked the PMC HTML full text manually to verify the
experiments behind the alpha-fruiting and complementation claims.

- The abstract reports the key sexual-development phenotype: "The deletion of
  CLP1 leads to a block in sexual development after cell fusion but before
  filament formation, and cells without CLP1 are unable to grow vegetatively
  after cell fusion."
- In the `Clp1 is required for sexual development.` Results section, Ekena et
  al. describe deleting `CLP1` in both mating types, bilateral crosses lacking
  proper sexual development, and full restoration after adding a wild-type copy
  of `CLP1` back to the deletion strains.
- In the `CLP1 is required for alpha fruiting.` Results section, Ekena et al.
  report that `clp1`-delta alpha strains failed to filament under fruiting
  conditions and that fruiting was restored by a single wild-type `CLP1` copy.
- This CLMP1 branch did not run `just full-text-requests` against PMC2224147;
  the remaining Fig. 6 alpha-fruiting quote is held under
  `supporting_text_fulltext` with an open manual verification request and
  PMID:17993575 remains abstract-only in the repository cache.

The sexual-development and monokaryotic-fruiting annotations both therefore
have direct deletion and complementation support. PMID:17993575 also shows that
Sxi1alpha/Sxi2a bind the CLP1 promoter in vitro and regulate CLP1
transcript abundance during sexual development, but that upstream regulation
does not identify Clp1's own molecular activity. No subcellular localization for
Clp1 is curated in UniProt or tested in the paper.

`core_functions` is deliberately empty: both accepted GO rows are biological
process phenotypes, while the molecular function that Clp1 enables during
post-fusion growth and monokaryotic fruiting remains unknown.
