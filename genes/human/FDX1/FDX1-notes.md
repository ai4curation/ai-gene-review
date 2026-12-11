# FDX1 notes

## 2026-11-28

- Deep research via `just deep-research-falcon human FDX1 --fallback perplexity-lite` was unavailable in this runtime; only `claude_code` was installed as a deep-research provider, so this review used the cached UniProt record, GOA seed, PTHR23426 PAINT files, Reactome records, and cached literature.
- The human FDX1 Swiss-Prot entry places the protein in the mitochondrial matrix and describes its core role as electron transfer from adrenodoxin reductase to CYP11A1.
- PMID:2969697 cloned human placental ferredoxin/adrenodoxin and described it as a precursor of the mitochondrial cytochrome P450 electron-transfer protein.
- PMID:1863359 states the steroidogenic FDX1 role succinctly: adrenodoxin receives electrons from adrenodoxin reductase and transfers them to P450scc.
- PMID:21636783 resolved the structural basis for the adrenodoxin-CYP11A1 relay and supports the cholesterol-to-pregnenolone/C21-steroid hormone biosynthesis call.
- PMID:28001042 reconstituted both human ferredoxins with the ISC machinery in vitro and showed that FDX1 can donate electrons for Fe-S cluster assembly, but less efficiently than FDX2.
- PMID:37453661 establishes the missing non-steroidogenic FDX1 role: FDX1 loss abolishes protein lipoylation, FDX1 binds LIAS directly, and FDX1 is required for LIAS-GCSH engagement.
- PMID:31133756 and PMID:35298263 link FDX1 to Cu(II) reduction and cuproptosis; the current review mentions the role in the biological description but leaves GO annotation to the existing cuproptosis module rather than adding a new BP row.
- PMID:20547883 is the paralog-split control: FDX1 is the efficient mitochondrial P450/steroidogenic ferredoxin, whereas FDX2 is the ISC/heme A ferredoxin.
- PAINT PTN000603547 supports the eukaryotic mitochondrial branch, and PTN002511924 supports the family-wide electron-transfer activity and broad electron transport chain rows.
