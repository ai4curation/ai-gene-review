# E2F6 curation notes

## 2026-12-12

- Provider deep research was unavailable in this runtime, so no `E2F6-deep-research-{provider}.md` file was created. This pass used the cached PMIDs, UniProt, `E2F6-phylo.yaml`, Reactome records, and the already reviewed human E2F family files as context.
- E2F6 is the pocket-protein-independent repressor E2F. Trimarchi et al. showed E2F-6 has E2F-like dimerization and DNA-binding properties but is not regulated by pRB, p107 or p130 and cannot activate transcription [PMID:9501179, "it is not regulated by pRB, p107, or p130, and it is unable to activate transcription"]. Cartwright et al. likewise showed nuclear E2F-6 forms DP heterodimers, binds E2F recognition sites and inhibits E2F-dependent promoters [PMID:9704927, "E2F-6 is a nuclear protein that can form heterodimers with the DP proteins"].
- The PANTHER IBA rows inherited from the E2F root are sound for the shared E2F DNA-binding and transcription-regulator-complex functions, but the broad Pol II regulation row is less informative than the direct `GO:0000122` repressor annotation.
- E2F6 Polycomb biology is represented by stable Reactome E2F6.com-1 and PRC1.6/PRC1L4 records, including the E2F6:TFDP1:MGA:MAX core and CBX3/PCGF6/L3MBTL2/RING1/RNF2 assemblies. The cached MLL1/MOF paper did not expose the E2F6-containing MLL1-complex evidence, so that one row remains `UNDECIDED`.
- The large `GO:0005515 protein binding` block was split by partner. Rows for DP-family partners were refined to `GO:0046982` protein heterodimerization activity with E2F6-specific UniProt support, while non-DP rows from HuRI, BioPlex, Polycomb AP-MS and related screens were not treated as false interactions; they simply do not assert a specific E2F6 molecular activity.
