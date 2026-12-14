# CLSTN3 notes

## 2026-12-04

- Seeded with `just fetch-gene human CLSTN3`; the GOA file has 29 data rows and is not header-only.
- `just deep-research-falcon human CLSTN3 --fallback perplexity-lite` could not create a provider report because the Falcon and Perplexity providers were unavailable in this runtime. This review uses the cached UniProt flat file, GOA, PANTHER/PAINT data, and cached PMIDs.
- GOA has two direct UniProt rows for `GO:0042043 neurexin family protein binding` and `GO:0098632 cell-cell adhesion mediator activity` that cite PMID:33101212. That paper measures CLSTN3beta expression in brown adipose tissue and does not assay neurexin binding; direct CLSTN3-neurexin binding is disputed between PMID:25352602 and PMID:24613359 but is curated in UniProt from PMID:25352602, so the neurexin-binding row is kept as non-core, the mediator row is kept on PAINT support, and both `source_defects` ask UniProt to check the PMID.
- PMID:39110596 is a 2024 erratum for PMID:24613359; the cached record only identifies the original Cell Reports article and does not verify which figure was corrected or whether the correction scope leaves the original conclusions unchanged.
- UniProt curates CLSTN3 ascorbate-uptake and synapse-assembly process rows from PMID:34673103 that are absent from the GOA snapshot; the unresolved point is what direct molecular function CLSTN3 provides in the SLC23A2/SVCT2 complex.
- CLSTN3 also has ten HuRI generic `GO:0005515 protein binding` rows from PMID:32296183. All are removed under the bare-protein-binding policy rather than expanded, because the paper is a high-throughput binary interactome screen and the rows do not identify a CLSTN3 molecular function.
- The current GOA snapshot is missing 16 UniProt-curated CLSTN3 terms, plausibly because many are attached to the Q9BQT9-3 isoform: two SLC23A2/SVCT2 IDA process rows, the CIDEA/CIDEC inhibitor activity, an organelle membrane contact site row, and the CLSTN3beta thermogenesis, S100B-secretion, lipid-storage and lipid-catabolism terms present in the UniProt DR GO block.
