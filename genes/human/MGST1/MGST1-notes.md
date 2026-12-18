# MGST1 curation notes

Seeded by the G-M human family lane from Swiss-Prot MGST1 (P10620), PANTHER
PTHR10689:SF6. Automated Falcon deep research with the Perplexity-lite fallback
was attempted in this checkout, but the wrapper reported that neither provider
was available; this review was therefore built from the cached UniProt record,
GOA seed rows, PAINT rows for PTHR10689, Reactome records, and cached primary
papers.

## Evidence summary

- The main human paper in GOA is PMID:20727966. The cache is abstract-only, but
  the abstract explicitly states that MGST1 is a membrane-bound enzyme,
  predominantly in the ER and mitochondrial outer membrane, and concludes that
  it protects cells and mitochondria through both GSH conjugation and
  glutathione peroxidase functions. That supports the direct GO:0004364,
  GO:0004602, GO:0005739, GO:0071449, and logically inferred GO:0098869 rows.
- UniProt curates MGST1 as an ER membrane and mitochondrial outer membrane
  multipass membrane protein by similarity to rat Mgst1. Those locations are
  specific enough to keep the ER-membrane and mitochondrial-outer-membrane
  transfers and to make bare GO:0016020 `membrane` too general.
- PAINT places GO:0004364 glutathione transferase activity and GO:0005739
  mitochondrion on the MGST1 subfamily node PTN002581327. The activity row is
  safe for the MGST1 clade. The mitochondrion seeds sit at Euarchontoglires
  node PTN000074843, so the family review recommends moving that IBD down while
  still allowing the human MGST1 IBA row to be retained.
- The human cache did not recover evidence that MGST1 directly transports
  glutathione; the PMID:20727966 abstract only supports glutathione-dependent
  enzymatic consumption of GSH. It also did not recover primary evidence for
  peroxisomal membrane, azurophil granule membrane, or plasma membrane pools
  asserted by orthology or Reactome.
- The PMID:20195357 and PMID:32296183 rows are bare GO:0005515 protein binding
  interactions. They do not identify a specific MGST1 molecular function or
  complex role and are removed under the generic protein-binding policy.

## Annotation decisions

- Accept the core catalytic rows for glutathione transferase activity and
  glutathione peroxidase activity, including the IBA and electronic transfers,
  because the direct human paper and UniProt enzymology agree that MGST1 uses
  GSH for both conjugation and peroxide reduction.
- Accept ER, ER membrane, mitochondrion, and mitochondrial outer membrane
  localization. Mark GO:0016020 `membrane` as `TOO_GENERAL` because the review
  keeps the specific membrane compartments.
- Leave peroxisomal membrane, plasma membrane, azurophil granule membrane, and
  glutathione transport undecided pending evidence that actually shows those
  locations or transport activity for human MGST1.
- Accept cellular lipid-hydroperoxide response and oxidant detoxification as
  direct consequences of the enzyme's GSH conjugation and peroxidase chemistry.
