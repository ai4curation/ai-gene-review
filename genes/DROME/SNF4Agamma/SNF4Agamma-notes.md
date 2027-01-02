# SNF4Agamma (AMPK gamma; CG17299; UniProt Q9VDD2) notes

- Accession: `just fetch-gene DROME SNF4Agamma` resolved to Q0KI34 (isoform I TrEMBL entry, 8 GOA rows); refetched with the expected accession Q9VDD2 (`just fetch-gene DROME Q9VDD2 --alias SNF4Agamma`, 20 GOA rows).
- Gamma subunit required for AMPK activity [source: PMID:12093363 "Expression of double stranded (ds) RNAs targeted at any of the putative alpha, beta or gamma subunits ablated this activity, and abolished expression of the alpha subunit."]
- Autophagy in fat body [source: PMID:18285699 "Our results demonstrate that SNF4Agamma has an essential role in the regulation of autophagy in Drosophila larval fat body cells."]; nuclear translocation
  [source: PMID:18285699 "SNF4Agamma translocates into the nuclei of fat body cells at the onset of the wandering stage concurrently with the beginning of the autophagic process."]
- loechrig isoform: [source: PMID:12456644 "loe affects a specific isoform of the gamma-subunit of AMP-activated protein kinase (AMPK)"].
- Cell cycle IGI (PMID:16326395): abstract describes AMPK-p53 driven arrest ("causes elimination of Cyclin E, resulting in cell cycle arrest") -> positive regulation of cell cycle left UNDECIDED.
- Deep research: first falcon run killed (exit 137, memory pressure); a retry produced SNF4Agamma-deep-research-falcon.md, which agrees [source: file:DROME/SNF4Agamma/SNF4Agamma-deep-research-falcon.md "SNF4Aγ contributes the adenine-nucleotide-sensing component of an αβγ AMPK heterotrimer"].


## Batch I IBA distance & cytoplasm curation (2026-12)

- Generated `SNF4Agamma-phylo.yaml` (`PTHR13780`, 9 IBA rows across `PTN008551371` and `PTN000350001`).
- **`GO:0045722` (`positive regulation of gluconeogenesis`, `R1` Tier 5)**: changed `KEEP_AS_NON_CORE` -> `MARK_AS_OVER_ANNOTATED` (`PROPAGATION_BAD`: `FUNCTIONAL_DIVERGENCE`, `LINEAGE_OR_TAXON_MISMATCH`, `REGULATORY_SIGN_INVERSION`). Seeded solely by *S. cerevisiae* `SNF4` (`SGD:S000003083`, 9 steps below `PTN008551371`, `36%` CBS-core identity); although a 1:1 ortholog across Opisthokonts, yeast Snf1/Snf4 derepresses gluconeogenic genes during the diauxic shift whereas metazoan AMPK is an ATP-conserving catabolic sensor (`PMID:20862213`) that inhibits ATP-consuming anabolic pathways including gluconeogenesis, and no *Drosophila* evidence links `SNF4Agamma` to positive regulation of gluconeogenesis.
- **`GO:0005737` (`cytoplasm`, `IBA` `is_active_in`)**: changed `ACCEPT` -> `TOO_GENERAL` (`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`) per `projects/CYTOPLASM.md`, entailed by `GO:0005829` (`cytosol`) in `core_functions.locations` (`PMID:18285699`).
- Reviewed `SNF4Agamma-deep-research-flybase.md` (`VERIFIED`, concise summary of `PMID:18285699` and `PMID:20862213`) and added `propagation_review` + tree-evidence quotes across all 9 IBAs.
