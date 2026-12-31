# A0A3Q8ICM4 curation notes

## 2026-12-10

- Seeded the *Leishmania donovani* A0A3Q8ICM4 review with `just fetch-gene LEIDO
  A0A3Q8ICM4`.
- `just fetch-gene-pmids LEIDO A0A3Q8ICM4` found PMID:26032732, which was
  already present as an abstract-only cache.
- Falcon and Perplexity deep-research providers both failed in this runtime, so
  `A0A3Q8ICM4-deep-research-manual.md` records the manual evidence scan instead
  of a generated provider report.
- The seeded GOA rows cover mitochondrion, cytosol, iron-sulfur cluster
  assembly, PLP binding, cysteine desulfurase activity, [2Fe-2S] cluster
  assembly and L-cysteine desulfurase complex membership.
- UniProt assigns A0A3Q8ICM4 to PTHR11601:SF34, the IscS/NifS/NFS1 subfamily.
  The existing PTHR11601 family review marks the eukaryotic NFS1 branch as a
  sound source for cysteine desulfurase activity, iron-sulfur cluster assembly,
  mitochondrion and cytosol PAINT annotations.
- Because the EUKARYOTIC_PATHOGENS zero-IBA report shows that *L. donovani* has
  no PAINT IBA rows, the GOA file contains TreeGrafter/ARBA/InterPro electronic
  rows where a PAINT IBA from the PTHR11601 eukaryotic NFS1 node would otherwise
  be expected.

## Candidate PAINT request

- **Family/node:** PTHR11601:SF34, eukaryotic NFS1/IscS branch assessed as sound
  in `interpro/panther/PTHR11601/PTHR11601-review.yaml`.
- **Gene:** A0A3Q8ICM4 / LdCL_270015900, the *L. donovani* group I cysteine
  desulfurase.
- **Missing propagated terms:** `GO:0031071` cysteine desulfurase activity,
  `GO:0016226` iron-sulfur cluster assembly, `GO:0005739` mitochondrion and
  `GO:0005829` cytosol are represented in GOA by electronic TreeGrafter/ARBA
  rows, but *L. donovani* receives no PAINT IBA.
- **Rationale:** the protein is in the UniProt PANTHER subfamily
  `PTHR11601:SF34`, has direct *L. donovani* cysteine-desulfurase support from
  PMID:26032732, and falls under a PANTHER family review whose eukaryotic NFS1
  node was judged sound for the same core annotations.
