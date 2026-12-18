# VKORC1 / VKORC1L1 manual review notes

Perplexity deep research was unavailable in this environment on 2026-12-11 (`Provider 'perplexity' not available`), so this review used the fetched UniProt records, the GOA rows, cached primary papers, Reactome entries and PTHR14519 family metadata.

- VKORC1 is the canonical warfarin-sensitive vitamin K epoxide reductase. The core claim is direct ER-membrane reduction of vitamin K epoxide/quinone to regenerate vitamin K hydroquinone for vitamin-K-dependent gamma-carboxylation; PMID:33154105 gives human VKOR structures with substrates and vitamin K antagonists and states that VKOR reduces KO first to K and then to KH2.
- VKORC1L1 is the VKOR paralog. PMID:21367861 found ER-membrane VKOR and vitamin K reductase activities and tied expression to vitamin-K-dependent oxidative-stress protection. PMID:23928358 found VKORC1L1 has VKOR activity but is ~50-fold more resistant to vitamin K antagonists than VKORC1. PMID:24532791 showed that VKORC1L1 supports vitamin-K-dependent carboxylation in cells.
- The many `GO:0005515` rows in both genes are screening IPI rows and were removed under the protein-binding policy.
- Clinical warfarin-dose genotype associations were not treated as xenobiotic metabolism by VKORC1.
