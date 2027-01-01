# Curation Notes — mouse `B3gat3` (`UniProtKB:P58158`)

## 2027-01-01 — Batch 94 (`PANTHER:PTHR10896` / `PTHR10896:SF65`) Curation

### 1. Pre-8-Cell Embryonic Cytokinesis & Biochemical Role (`PMID:20164174`, `PMID:24425863`)
- Mouse `B3gat3` (`P58158`, 335 aa, SV 1) is 98% identical to human `B3GAT3` (`O94766`) and conserves every active-site residue (`Cys33`, `Tyr84`, `Asp113`, `Arg156`, `Arg161`, `194-DDD-196`, `Trp243`, `Arg277`, `Glu281`, `Arg310`).
- Izumikawa et al. (`PMID:20164174`) demonstrated that `B3gat3-/-` mouse embryos arrest before the 8-cell stage due to failed cytokinesis resulting from loss of cell-surface chondroitin sulfate proteoglycans (rescued by chondroitinase-sensitive CSPG matrix synthesis rather than HS alone).
- Notably, Koike et al. (`PMID:24425863`) used `B3gat3-/-` (`GlcAT-I-/-`) mouse ESCs directly to demonstrate that `Pxylp1-EGFP` is retained in the ER without `GlcAT-I` (`GO:0090316` `KEEP_AS_NON_CORE`), whereas `GO:0072542` (*protein phosphatase activator activity*) is `REMOVE`d and `GO:0043085` (*positive regulation of catalytic activity*) is `MARK_AS_OVER_ANNOTATED` consistently with human `B3GAT3`.

### 2. Source Defects Caught on MGI Rows
- Row citing `PMID:21771787` on `GO:0006024` (`IDA`): Kouno et al. 2011 studied `B4galt2` and `B3gat1` (`GlcAT-P`, `MGI:MGI:1924148`) in brain HNK-1 synthesis and never mentions `B3gat3` (`MGI:MGI:1919977`), glycosaminoglycan, chondroitin, or heparan (`CONFIRMED` `WRONG_GENE_PRODUCT` / `DELETE_ROW` on MGI).
- Row citing `PMID:11731273` on `GO:0015012` (`ISO`, `full_text_available: false`): Bengtsson et al. 2001 mapped mouse `Itga10` on chromosome 3; calibrated to `PROBABLE` + `CHECK` + `full_text_request` (`FIND_SUPPORT`).
