# Curation Notes for Caenorhabditis elegans dod-18 (UniProtKB:Q18851)

## 1. Gene Identity and Domain Architecture in PANTHER:PTHR43213:SF5
- **Gene / Protein**: `dod-18` (*Downstream Of DAF-16 (regulated by DAF-16) 18*; `WB:WBGene00008316`, cosmid `C54G4.6`, `CE03165`; `UniProtKB:Q18851`, `SV=2`, 197 aa; `NCBITaxon:6239`).
- **Single-Domain Maf Architecture**: `DOD-18` is a 197-residue standalone Maf protein (`InterPro:IPR003697` / `IPR029001`, `PANTHER:PTHR43213:SF5`) with no C-terminal methyltransferase (`ASMT`-like) domain (`file:interpro/panther/PTHR43213/PTHR43213-bioinformatics/member_architectures.tsv`).

## 2. Active-Site Conservation vs Nucleobase-Pocket Divergence
- **Intact Maf Triphosphate-Cleavage Core (`PANTHER:PTHR43213#maf_catalytic_core`, 6/6 retained)**:
  - `Ser10` (human `ASMTL` `Ser19`), `Arg15` (`ASMTL` `Arg24`), `Glu36` (`ASMTL` `Glu44`), `Lys55` (`ASMTL` `Lys65`), `Asp77` (`ASMTL` `Asp88`, catalytic general base and metal ligand), and `Lys89` (`ASMTL` `Lys100`), plus `Ser12` (`ASMTL` `Ser21`).
  - This confirms that `DOD-18` is a catalytically competent divalent-metal-dependent nucleoside triphosphate diphosphatase (`GO:0047429`, accepted on both `IBA` `PTN000202055` and `IEA` `GO_REF:0000120` rows).
- **Remodeled Nucleobase-Recognition Triad (`PANTHER:PTHR43213#sf5_pyrimidine_specificity_triad`, 2/3 lost/substituted)**:
  - Canonical `PTHR43213:SF5` enzymes (`ASMTL`, `YOR111W`, `CG9515`, `B. subtilis` `Maf`, `E. coli` `YhdE`) carry the `R-T-Q` pyrimidine-selectivity triad (`Arg23`, `Thr89`, `Gln179` in `ASMTL`), whereas `DOD-18` retains only `Thr78` (`ASMTL` `Thr89`) and replaces the gate arginine with `Asn14` (`R23N`) and the C-terminal pyrimidine hydrogen-bonding glutamine with `Gly162` (`Q179G`), yielding an `N14-T78-G162` pocket (`file:worm/dod-18/dod-18-phylo.yaml`).
  - Consequently, `DOD-18` is appropriately annotated at genus-level `GO:0047429` (`nucleoside triphosphate diphosphatase activity`) and explicitly excepted from narrower `dTTP`/`UTP` child terms (`GO:0036218`, `GO:0036221`) in `PTHR43213-review.yaml` until its substrate profile is directly assayed.

## 3. Literature Context: DAF-2 / DAF-16 Insulin/IGF-1 Signaling Target (`PMID:12845331`)
- Murphy et al. 2003 (`PMID:12845331`, *Nature* 424:277–283) identified `dod-18` (`C54G4.6`) by microarray profiling as a Class II *daf-16*-repressed target gene (downregulated in long-lived *daf-2* mutants and upregulated upon *daf-16* loss) whose RNAi knockdown moderately extended *C. elegans* adult lifespan.
- However, `dod-18` was one of dozens of metabolic/housekeeping transcripts shifted downstream of `DAF-16`, and no follow-up study has tested whether `dod-18(RNAi)` lifespan extension is reproducible in clean null alleles or how nucleotide pool sanitation connects mechanistically to longevity. Per `AGENTS.md` over-annotation policy against indirect pleiotropic RNAi phenotypes, we do NOT propose `determination of adult lifespan` as a core biological process, instead documenting the unresolved physiological pathway and endogenous substrate as a `BP_DARK` knowledge gap.

## 4. Audit of `dod-18-deep-research-wormbase.md`
- **Source**: `WB:WBGene00008316` (`file:worm/dod-18/dod-18-deep-research-wormbase.md`).
- **Assessment (`DISPUTED`)**: WormBase's uncited, undated legacy description accurately traces `dod-18`'s regulation by `daf-2`/`daf-16` (`PMID:12845331`) and N-terminal orthology to human `ASMTL` and *B. subtilis* `Maf` (`PMID:9736779`, `PMID:10841541`), but contains an outdated biochemical claim written shortly after the 2000 `B. subtilis` `Maf` structure (`PMID:10841541`) and before Tchigvintsev et al. 2013 (`PMID:24210219`): *"while the specific biochemical function ofMaf-like proteins is unknown, the tertiary structure of B. subtilis Mafis consistent with its binding nucleic acid."* In fact, Maf proteins are divalent-metal-dependent canonical and modified nucleoside triphosphate diphosphatases (`GO:0047429`), not nucleic-acid-binding proteins (`PMID:24210219`). Recorded as an `OUTDATED_STATEMENT` defect against `WORMBASE` (`slot: MOD_provided_gene_description`, `requested_change: CHECK`).
