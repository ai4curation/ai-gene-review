# P48157 notes

- Seeded `LEIMA/P48157` from UniProt and QuickGO with `just fetch-gene LEIMA
  P48157`. The seed produced 11 GOA rows: four GO-Central IBA rows on
  PANTHER:PTN000242048, three InterPro2GO IEA rows from the uL5 signatures, two
  UniProt SubCell IEA rows, and two Saccharomyces-derived UniProt ISS rows.
- `just fetch-gene-pmids LEIMA P48157` found no GOA-cited PMIDs because all
  seeded rows cite GO_REF records. The older L. donovani 80S/cytosolic
  ribosome papers PMID:27752045 and PMID:29150609 were already cached; these
  supply Leishmania cytosolic-ribosome context. PMID:38722744 was missing and
  was fetched as an abstract-only cache entry for the L. major ribosome
  structures.
- UniProt's RX reference list was also checked. PMID:7477109, the only
  gene-specific UniProt reference, was fetched, but the local cache has only
  bibliographic metadata and no abstract or full text; UniProt scopes the
  paper to NIH S genomic DNA sequence. The other RX entries are a Friedlin
  physical-map paper and the L. major genome paper, not RPL11 functional
  studies.
- `just deep-research-falcon LEIMA P48157 --fallback perplexity-lite` failed
  because neither configured remote provider was available, so the local
  literature synthesis is in `P48157-deep-research-manual.md`.
- `just phylo LEIMA P48157` could not run because
  `.cache/panther_release/PANTHER19.0.sqlite` is absent. `just paint-losses
  LEIMA P48157` reported no IRD or IKR loss on the P48157 lineage.
- Accepted the core `GO:0003735` structural constituent of ribosome and
  `GO:0022625` cytosolic large ribosomal subunit rows. Modified generic
  `GO:0003723` RNA binding to `GO:0019843` rRNA binding, generic `GO:0005840`
  ribosome to `GO:0022625`, and generic `GO:0006412` translation to
  `GO:0002181` cytoplasmic translation.
- Kept the nucleus rows as non-core locations expected during cytosolic
  ribosome biogenesis, and marked the cytoplasm rows too general because the
  accepted cytosolic large ribosomal subunit row is the informative cellular
  component.
