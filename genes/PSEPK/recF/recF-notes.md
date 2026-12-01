# recF curation notes

## 2026-08-08 pathway pass

The Q88RW7 HAMAP record states that RecF preferentially binds single-stranded
linear DNA and is required for normal replication and SOS inducibility
[file:PSEPK/recF/recF-uniprot.txt, "RecF binds preferentially to single-stranded,
linear DNA."]. RecF is a mediator rather than a repair DNA polymerase, so the
imported repair-synthesis annotation is removed.

Comparative E. coli genetics separates RecJ/RecQ gap extension from RecFOR-
dependent RecA loading [PMID:35653392, "the loading of RecA (mediated by
RecFOR)"]. GO:0000730 is proposed by ISS from reviewed E. coli RecF
UniProtKB:P0A7H0, not from the module assembled during this curation.

## 2026-12-01 correction: GO:0000731 is kept as non-core, not removed

The sentence above ("RecF is a mediator rather than a repair DNA polymerase, so
the imported repair-synthesis annotation is removed") no longer matches the
review, which now has `GO:0000731` as `KEEP_AS_NON_CORE`. Two problems with the
removal:

- **It tested the wrong thing.** `involved_in` does not require the gene product
  to catalyse the step. "Not a polymerase" would strip the term from every
  mediator, loader and accessory factor in the pathway.
- **Its quote did not bear on the claim.** The `supported_by` was "RecF binds
  preferentially to single-stranded, linear DNA." — the quote this review uses
  for `GO:0003697` single-stranded DNA binding, which is silent on repair
  synthesis.

There was also an internal inconsistency: `GO:0006260` DNA replication is kept
as non-core on the strength of [file:PSEPK/recF/recF-uniprot.txt, "required for
DNA replication and normal SOS inducibility."], and that same sentence speaks to
repair-associated synthesis just as well. The row now cites it.

**Citation still to add.** *E. coli* `recF` mutants are known to fail to resume
replication after UV, which is close to what `GO:0000731` denotes and is the
strongest argument for keeping the term. No primary reference for it is cached in
`publications/`, so the review deliberately does not cite it; the claim is left
out of `reason` rather than asserted without provenance. A later pass should
fetch the replication-recovery literature and quote it here.

