# Research & Curation Notes: *Drosophila melanogaster* `ATPsynF` (`UniProtKB:Q9W141`)

## 1. Gene Identity & MOD Description Check
- **FlyBase symbol**: `ATPsynF` (`FBgn0035032`, `CG4692`, UniProt `Q9W141`, `ATPK_DROME`, 107 aa, chromosome 2R).
- **Nomenclature disambiguation**: In *Drosophila melanogaster*, `ATPsynF` (`CG4692`) encodes mitochondrial **Fo membrane subunit f**, distinct from `ATPsynCF6` (`CG4412`), which encodes peripheral-stalk **coupling factor 6 (F6)** [source: PMID:18315839 "VF0/F1 ATP synthase13Alpha (CG3612), Beta (CG11154), Gamma (CG7610), Delta (CG2968), Epsilon (CG9032), B (CG8189), D (CG6030), E (CG3321), F (CG4692), G (CG6105), Coupling factor 6 (CG4412), Lipid-binding protein (CG1746), OSCP (CG4307)."].
- **MOD description status**: Running `mod_description_deep_research DROME ATPsynF` confirmed `no_curated: 1` (FlyBase serves no hand-written curated gene summary for `FBgn0035032`).

## 2. Sequence, Isoform & Structural Conservation (`PANTHER:PTHR13080`, `PTHR13080:SF20`)
- Canonical isoform A (`Q9W141-1`, 107 aa) belongs to protostome/ecdysozoan subfamily `PTHR13080:SF20` and retains all four family-level functional sites anchored on human `P56134`:
  - `Trp42` (`P56134` `Trp29`, `PANTHER:PTHR13080#fh1_wedge_trp29`),
  - `Arg63` and `Lys67` (`P56134` `Arg50` and `Lys54`, `#fh2_cdl3_arg50` / `#fh2_cdl3_lys54`),
  - Single-pass transmembrane alpha-helix (residues 78–97, Kyte-Doolittle score 1.85),
  - IMS C-terminal motif `-K99-H100-H101-R102-N103-Y104-K105-Y106-H107` retaining `His100` (`P56134` `His87`, `#ims_inlet_his87`).
- Alternative isoform B (`Q9W141-2`, `VSP_026521`, 134 aa, from head cDNA `BT030456`) replaces C-terminal residues 105–107 (`KYH`) with a 30-aa extension (`NTTKGRCPVVLHLQQILHFPQGVREAGNHH`), preserving `Trp42`, `Arg63`, `Lys67`, the transmembrane helix, and `His100`.

## 3. Literature & GOA Audit
- **Subcellular proteomics (`PMID:19317464`)**: Tan et al. 2009 LOPIT quantitative organelle proteomics in *Drosophila* embryos directly maps `ATPsynF` (`CG4692`) to mitochondria (`GO:0005739`).
- **Comparative OXPHOS & Complex V studies (`PMID:15693940`, `PMID:18315839`, `PMID:25550160`, `PMID:30628672`)**: Establish `ATPsynF` (`CG4692`) as the single-copy nuclear gene encoding *Drosophila* inner-membrane Complex V Fo subunit f.
- **Propagated over-annotation (`GO:1902600` `proton transmembrane transport`, `ISS GO_REF:0000110` from `UniProtKB:P56134`)**: Marked `MARK_AS_OVER_ANNOTATED` (consistent with human `P56134` and `PTHR13080-review.yaml`) with `WRONG_TERM` `source_defects` (`resource: FLYBASE`, `requested_change: DELETE_ROW`), because subunit f is a non-channel Fo wedge and cardiolipin-sealing subunit rather than the proton-translocating `a`-subunit/c-ring hemichannel rotor.
