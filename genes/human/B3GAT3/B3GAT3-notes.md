# Curation Notes — human `B3GAT3` (`UniProtKB:O94766`)

## 2027-01-01 — Batch 94 (`PANTHER:PTHR10896` / `PTHR10896:SF65`) Curation

### 1. Catalytic Architecture, Linkeropathies, & Non-Canonical Trisaccharide Bypass
- Human `B3GAT3` (`O94766`, 335 aa, SV 2; N-terminal transmembrane helix `8..28`, interchain disulfide `Cys33`) is the family reference protein for `PANTHER:PTHR10896` (`PDB:1FGG`, `PDB:1KWS`, `PDB:3CU0`).
- Donor `UDP-GlcA` recognition uses `Tyr84` and `Asp113` (uridine ring), `Arg156` and `Arg161` (diphosphate), `194-DDD-196` (`Asp194`/`Asp195` ribose + `Asp196` `Mn2+`), and `Arg310` (`GlcA` C6 carboxylate; `PMID:10946001`, `PMID:16815917`). Acceptor `Galbeta1-3Galbeta1-4Xyl-O-Ser` specificity uses catalytic general base `Glu281` together with `Glu227`, `Arg247`, `Asp252`, `Arg277`, and Gal1-stacking `Trp243` (`PMID:17567734`).
- Hypomorphic human `B3GAT3` mutations (`p.Arg277Gln` in `PMID:21763480`, `p.Pro140Leu` in `PMID:25893793`, `p.Leu224Gln` in `PMID:27871226`, and pseudodiastrophic dysplasia alleles in `PMID:31988067`) impair CS, DS, and HS proteoglycan assembly (`GO:0006024`, `GO:0050650`, `GO:0050651`, `GO:0015012` `ACCEPT`; `GO:0005975` `MODIFY` -> `GO:0120532` + `GO:0006024`).
- Recent biochemical and zebrafish/human linkeropathy studies (`PMID:33363150`, `PMID:41316887`) also demonstrate that dimeric `B3GAT3` slowly glucuronylates `Galbeta1-4Xyl-O-Ser` to form a non-canonical `GlcAbeta1-3Galbeta1-4Xyl` trisaccharide linker when `B3GALT6` is deficient.

### 2. Resolution of `PXYLP1` (`PMID:24425863`), Reactome, & Affinage Defects
- Full text of `PMID:24425863` proves that `PXYLP1` (`XYLP`) is a **carbohydrate** 2-phosphoxylose phosphatase (not a protein phosphatase -> `GO:0072542` `REMOVE` with `WRONG_TERM` `source_defects`), and that 16-fold stimulation of `PXYLP1` by `B3GAT3` requires `UDP-GlcUA` and is abolished in catalytically dead `B3GAT3 E281A`, demonstrating sequential substrate completion rather than direct enzyme activation (`GO:0043085` `MARK_AS_OVER_ANNOTATED`). By contrast, `B3GAT3` genuinely promotes ER-to-Golgi trafficking of `PXYLP1` (`GO:0090316` `KEEP_AS_NON_CORE`).
- `Reactome:R-HSA-1889955` and `Reactome:R-HSA-3560802` carry `WRONG_STATEMENT` `source_defects` for erroneously claiming `B3GAT1` and `B3GAT2` share tetrasaccharide linker synthesis; `B3GAT3-deep-research-affinage.md` carries a `CONFIRMED` `WRONG_TERM` defect for `GO:0140096`.
