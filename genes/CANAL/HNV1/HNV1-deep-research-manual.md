# Manual deep research: CANAL HNV1

## Scope

The automated deep-research provider was unavailable for HNV1. This manual file records the local sources used for the first Candida albicans HNV1 review: the GOA seed, the reviewed UniProtKB record A0A1D8PES5, and the abstract-only cached primary publication PMID:40484102.

## Primary HNV1 paper

Yang et al. 2025 identified `orf19.4872` as `HNV1`, for hydroxyurea-responsive negative regulator of virulence. The cached abstract reports a genome-wide RNA-seq response to hydroxyurea, identifies HNV1 as a previously uncharacterized gene induced by hydroxyurea, MMS, and H2O2, and describes HNV1 deletion phenotypes in stress resistance and animal virulence.

The abstract is enough to support CGD's two process rows:

- `GO:0034599` cellular response to oxidative stress, because Yang et al. state that HNV1 deletion conferred enhanced resistance to oxidative stress and that Hnv1 modulates antioxidant defense pathways including `CAT1`, `FDH1`, and `HPD1`.
- `GO:0050709` negative regulation of protein secretion, because the same abstract states that Hnv1 suppresses extracellular protease secretion through SAP4, SAP5, and SAP6 output.

The cached abstract does not identify a molecular activity for Hnv1, does not report a localization assay, and does not explain whether Hnv1 directly binds DNA, alters secretion as a secretory-pathway component, or acts indirectly through another signaling protein.

## Sequence and propagation

The HNV1 UniProt record has no PANTHER family and the HNV1 GOA file has no IBA annotations. UniProt predicts an N-terminal signal peptide, but has no curated subcellular-location statement for the mature protein.
