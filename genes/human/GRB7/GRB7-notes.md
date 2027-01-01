# GRB7 review notes

Deep research through `just deep-research-falcon human GRB7 --fallback perplexity-lite`
was unavailable in this checkout because Rosalind exposed only the `claude_code`
provider. This review was therefore built from the cached UniProt and GOA records,
the PTHR11243 PAINT/phylo context, and primary papers cached with `fetch-gene` or
`fetch-pmid`.

- Core function: GRB7 is an SH2/PH adaptor for receptor- and focal-adhesion signaling.
  PMID:10893408 shows that focal-contact targeting through the SH2 domain is needed
  to stimulate cell migration, and PMID:12021278 shows that the PH domain binds
  phosphatidylinositol phosphates in vitro and in intact cells.
- The two NOT IBA rows for insulin receptor signaling and negative regulation of
  insulin receptor signaling are deliberate PAINT losses at PTN002600044. They block
  the GRB10/GRB14 ancestral insulin-signaling placement from descending onto the
  GRB7-only subfamily.
- The stress-granule localization, stress-granule assembly and translation rows are
  orthology/electronic transfers from mouse Grb7 and are kept as non-core rather than
  promoted to the human core receptor/focal-adhesion adaptor function.
