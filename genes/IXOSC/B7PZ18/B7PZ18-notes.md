# B7PZ18 / GatC review notes

## Inputs and evidence

- `just fetch-gene IXOSC B7PZ18` seeded nine GOA rows: four PAINT rows, four
  UniProt/HAMAP IEAs, and one InterPro IEA.
- `just fetch-gene-pmids IXOSC B7PZ18` found no PMIDs in the seeded
  `B7PZ18-ai-review.yaml`.
- `just deep-research-falcon IXOSC B7PZ18 --fallback perplexity-lite` did not
  create a deep-research file because the configured environment only exposed
  `claude_code`; the fallback Perplexity provider was also unavailable.
- The cached B7PDC5/gatA review had already identified the key GatCAB
  literature: Araiso et al. 2014 for mitochondrial GatF/GatC-like
  structure/function and Friederich et al. 2018 for human QRSL1/GATB/GATC
  GatCAB disease and cell-biology evidence.
- I found no paper directly assaying Ixodes scapularis B7PZ18/GatC
  localization, complex membership, or mitochondrial tRNA modification.
  UniProt has only the 2008 Ixodes Wikel genome-submission reference on the
  B7PZ18 entry.

## PAINT notes

PTHR15004 currently propagates four IBA rows to B7PZ18:

- `GO:0005739` mitochondrion, `GO:0030956` glutamyl-tRNA(Gln)
  amidotransferase complex, and `GO:0032543` mitochondrial translation are
  placed at the eukaryotic GatC node `PTN001030184`. The seed clade is narrow,
  because the human GATC and mouse Gatc seeds sit below the Euarchontoglires
  node, but B7PZ18 is a one-to-one ortholog in the same PTHR15004:SF0 subfamily
  without a duplication on the path, and the target UniProt/HAMAP record
  agrees with the conserved mitochondrial GatC assignment.
- `GO:0070681` obsolete glutaminyl-tRNAGln biosynthesis via transamidation is
  placed at the family root, `PTN000385050`, and is seeded by human GATC. This
  GatC propagation is otherwise plausible, but the term should be replaced by
  `GO:0019988` charged-tRNA amino acid modification, following the merged
  IXOSC B7PDC5/gatA and Pseudomonas GatCAB reviews.

B7PZ18 inherits PAINT rows for `GO:0005739`, `GO:0030956`, `GO:0032543`, and
obsolete `GO:0070681`. It does not inherit `GO:0050567` glutaminyl-tRNA
synthase (glutamine-hydrolyzing) activity, the complete GatCAB activity that
the GatC subunit contributes to.
