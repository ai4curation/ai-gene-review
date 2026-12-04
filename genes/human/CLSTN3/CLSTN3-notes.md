# CLSTN3 notes

## 2026-12-04

- Seeded with `just fetch-gene human CLSTN3`; the GOA file has 29 data rows and is not header-only.
- `just deep-research-falcon human CLSTN3 --fallback perplexity-lite` could not create a provider report because the Falcon and Perplexity providers were unavailable in this runtime. This review uses the cached UniProt flat file, GOA, PANTHER/PAINT data, and cached PMIDs.
- GOA has two direct UniProt rows for `GO:0042043 neurexin family protein binding` and `GO:0098632 cell-cell adhesion mediator activity` that cite PMID:33101212. That paper measures CLSTN3beta expression in brown adipose tissue and does not assay neurexin binding; direct CLSTN3-neurexin binding is disputed between PMID:25352602 and PMID:24613359 but is curated in UniProt from PMID:25352602, so the neurexin-binding row is kept as non-core, the mediator row is kept on PAINT support, and both `source_defects` ask UniProt to check the PMID.
- PMID:39110596 is a 2024 erratum for PMID:24613359 that corrects a duplicated Figure 3A E16/E18 CST-1 image without changing the original paper's conclusions; it does not weaken the synapsin-clustering, calsyntenin-adhesion or neurexin-binding assays used here.
- UniProt curates a possible CLSTN3 role in ascorbate uptake through SLC23A2/SVCT2 from PMID:34673103; the GOA snapshot has no row for this putative transporter-regulatory function, so the review leaves it as a question rather than adding a new term.
- CLSTN3 also has ten HuRI generic `GO:0005515 protein binding` rows from PMID:32296183. All are removed under the bare-protein-binding policy rather than expanded, because the paper is a high-throughput binary interactome screen and the rows do not identify a CLSTN3 molecular function.
- The CLSTN3beta lipid-droplet/ER pool is retained as non-core by similarity to mouse; the current GOA snapshot does not yet carry the CLSTN3beta thermogenesis, S100B-secretion, lipid-storage, or lipid-catabolism process rows present in the UniProt DR GO block.
