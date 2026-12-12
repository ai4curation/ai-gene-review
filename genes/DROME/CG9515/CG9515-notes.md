# Curation Notes for Drosophila melanogaster CG9515 (UniProtKB:Q86BM0)

## 1. Gene Identity, Official Symbol Resolution, and UniProt `GN` Defect
- **Official FlyBase Gene**: `CG9515` (`FlyBase:FBgn0032077`, annotation ID `CG9515`; `UniProtKB:Q86BM0`, `SV=1`, 209 aa; `NCBI Taxon:7227`).
- **UniProt `GN Name=` Defect**: `UniProtKB:Q86BM0` (`file:DROME/CG9515/CG9515-uniprot.txt`) is an unreviewed TrEMBL entry (`PE=2: Evidence at transcript level`) whose `GN` line imports the Berkeley Drosophila Genome Project (BDGP) testis cDNA clone identifier `gh06087` (`Name=gh06087 {ECO:0000313|EMBL:AAO41175.1}; ORFNames=CG9515-RB, FI02011p`) instead of the official FlyBase gene symbol `CG9515` (`DR   FlyBase; FBgn0032077; CG9515.`). We curate this gene under its official FlyBase symbol `CG9515` and record a `WRONG_STATEMENT` source defect against `UNIPROT` (`slot: GN`).
- **MOD Gene Description Check**: Running `mod_description_deep_research DROME CG9515` confirmed `no_curated: 1` (Alliance/FlyBase currently serves no hand-written curator summary for `FBgn0032077`).

## 2. Domain Architecture and Active-Site Conservation in PANTHER:PTHR43213:SF5
- **Single-Domain Maf Architecture**: `CG9515` is a 209-residue single-domain Maf protein (`InterPro:IPR003697` / `IPR029001`, `PANTHER:PTHR43213:SF5`) lacking any C-terminal methyltransferase (`ASMT`-like) domain (`file:interpro/panther/PTHR43213/PTHR43213-bioinformatics/member_architectures.tsv`). This confirms that the C-terminal `ASMT`-like fusion of human `ASMTL` arose in jawed vertebrates and is absent from insects and other invertebrates.
- **Complete Conservation of Both Catalytic and Pyrimidine-Specificity Motifs**:
  1. **`PANTHER:PTHR43213#maf_catalytic_core` (6/6 retained)**: `Ser18` (GS-loop phosphate ligand; human `ASMTL` `Ser19`), `Arg23` (`ASMTL` `Arg24`), `Glu43` (`ASMTL` `Glu44`), `Lys64` (`ASMTL` `Lys65`), `Asp87` (general-base/metal-coordinating aspartate; `ASMTL` `Asp88`), and `Lys99` (`ASMTL` `Lys100`), plus `Ser20` (`ASMTL` `Ser21`).
  2. **`PANTHER:PTHR43213#sf5_pyrimidine_specificity_triad` (3/3 retained)**: `Arg22` (`ASMTL` `Arg23`), `Thr88` (`ASMTL` `Thr89`), and `Gln170` (`ASMTL` `Gln179`).
- Because `CG9515` retains 100% of the `YhdE`/`SF5` catalytic hexad and `R-T-Q` pyrimidine nucleobase-recognition pocket characterized in human `ASMTL`, *S. cerevisiae* `YOR111W`, *B. subtilis* `Maf`, and *E. coli* `YhdE` (`PMID:24210219`), both existing `GO:0047429` (`nucleoside triphosphate diphosphatase activity`, `IBA` from `PANTHER:PTN000202055` and `IEA` from `InterPro:IPR003697`/`ARBA:ARBA00091093`) annotations are strongly supported and accepted as core function.

## 3. Literature Search and Knowledge Gaps (`BP_DARK`, `CC_DARK`)
- Literature searches for `CG9515`, `FBgn0032077`, `Q86BM0`, `FI02011p`, and `GH06087` identified only high-throughput BDGP full-length cDNA sequencing entries (`AY119194` / `BT100353`) and no targeted biochemical, genetic, or subcellular localization studies in *Drosophila melanogaster*. Both the *in vivo* biological process (`BP_DARK`) and experimentally verified subcellular compartment (`CC_DARK`) of `CG9515` remain uncharacterized knowledge gaps.
