# PTHR10598 (SET1/ASH2 histone methyltransferase complex subunit ASH2): domain-architecture and functional-site survey

Script: `member_survey.py` (this folder); output table: `member_architectures.tsv`.

## Question

`PTHR10598-entries.csv` records 12 reviewed Swiss-Prot proteins in PANTHER family `PTHR10598`, whereas PANTHER 19.0 reference-proteome membership (`panther-members-19.0.tsv`) indexes 18 UniProtKB accessions; their union comprises **23 eukaryotic proteins**, all classified in the single subfamily `PTHR10598:SF0` (`SET1_ASH2 HISTONE METHYLTRANSFERASE COMPLEX SUBUNIT ASH2`). Because PAINT node `PTN000063846` (`Eukaryota`) propagates both `GO:0048188` (`Set1C/COMPASS complex`) and `GO:0000976` (`transcription cis-regulatory region binding`, seeded solely from human `UniProtKB:Q9UBL3`), this survey tests three family-wide hypotheses across all 23 members:

1. Whether **any** `PTHR10598` member carries an intrinsic catalytic SET methyltransferase domain (`IPR001214` / `IPR046341` / `PF00856`);
2. Whether the N-terminal atypical PHD zinc finger (`IPR049455` / `IPR001965` / `IPR019786`) + forkhead-like winged-helix (`WH`) DNA-binding domain (`IPR053835` / `PF21198`) and its DNA-contacting basic residues (`Lys193`, `Lys225`, `Lys229` in canonical human `Q9UBL3` `SV=1`, corresponding to `Lys99`, `Lys131`, `Lys135` in 534-aa isoform `Q9UBL3-3`) are conserved family-wide or restricted to specific clades;
3. Whether the C-terminal `B30.2/SPRY` domain (`IPR003877` / `IPR001870` / `IPR043136`) and its `RBBP5`/`Swd1`-binding basic pocket (`Tyr407`, `Arg437`, `Gln448`, `Arg461` in `Q9UBL3` `SV=1`, corresponding to `Tyr313`, `Arg343`, `Gln354`, `Arg367` in `Q9UBL3-3` and `Trp119`, `Arg183`, `Glu194`, `Arg207` in *S. cerevisiae* `BRE2` `P43132` `SV=2`) are intact across all 23 members without C-terminal SPRY truncations.

## Summary of Findings (`member_architectures.tsv`)

1. **Zero catalytic SET domains across the entire family (`0/23` members)**:
   - Every surveyed protein (`23/23`) has `has_set_domain=False`. No `PTHR10598` member possesses an S-adenosylmethionine-binding or catalytic SET methyltransferase fold (`IPR001214`/`IPR046341`). Thus, all COMPASS/MLL H3K4 methyltransferase catalysis depends on the partner SET-domain subunit (`SETD1A`/`SETD1B`/`KMT2A`–`KMT2D`, `Set1`, `Trx`, `Trr`, `SET-2`, `ATX1`/`SDG14`/`SDG16`), while `PTHR10598` subunits act strictly as non-catalytic allosteric activators (`GO:0008047` `enzyme activator activity`).

2. **Universal C-terminal `B30.2/SPRY` module and invariant `RBBP5`/`Swd1`-binding arginine dyad (`23/23` members)**:
   - All 23 proteins (`12` reviewed, `11` unreviewed; `non_ter=none` in `23/23`) carry an intact C-terminal `B30.2/SPRY` domain (`has_spry_ipr003877=True`).
   - Across all 23 proteins—spanning Metazoa, Taphrinomycotina (*S. pombe* `O60070`), Saccharomycotina (*S. cerevisiae* `P43132`, *Candida albicans* `Q5AK56`), Pezizomycotina (*Aspergillus* `Q4WEY5`, `Q5AQN1`, `Q2U741`; *Colletotrichum* `H1V216`), Viridiplantae (*Arabidopsis* `Q9C8J7` `TRO`/`ASH2R`; *Populus* `A0A2K1Z316`, `A0A2K2C3N5`), and Amoebozoa (*Dictyostelium* `Q55AQ4`)—both basic-pocket arginines that cradle the acidic `RBBP5`/`Swd1` ASH2L-binding motif (`ABM`) are **100% invariant (`23/23`)**:
     - Human `Q9UBL3` (`SV=1`): `R437` and `R461` (`Y407/R437/Q448/R461`)
     - Mouse `Q91X20` (`SV=1`): `R432` and `R456` (`Y402/R432/Q443/R456`)
     - *Drosophila* `Q94545` (`SV=2`): `R365` and `R389` (`Y335/R365/Q376/R389`)
     - *C. elegans* `G5EFZ3` (`SV=1`): `R355` and `R379` (`Y325/R355/Q366/R379`)
     - *S. pombe* `O60070` (`SV=1`): `R408` and `R432` (`F376/R408/D419/R432`)
     - *S. cerevisiae* `P43132` (`SV=2`): `R183` and `R207` (`W119/R183/E194/R207`)
     - *Candida albicans* `Q5AK56` (`SV=1`): `R186` and `R210` (`W156/R186/E197/R210`)
     - *Arabidopsis thaliana* `Q9C8J7` (`SV=1`): `R329` and `R353` (`Y299/R329/Q340/R353`)
     - *Dictyostelium discoideum* `Q55AQ4` (`SV=1`): `R823` and `R847` (`Y735/R823/Q834/R847`)
   - Unreviewed *Bos taurus* `E1BEP4` (614 aa) diverges in its extreme C-terminal splice tail downstream of `SPRY:361..585` (lacking the canonical `DPY30`-binding SDI helix), and land-plant `TRO`/`ASH2R` (`Q9C8J7`, `A0A2K1Z316`, `A0A2K2C3N5`) naturally function in three-subunit `ASH2R–RBL–WDR5a` COMPASS-like subcomplexes without a `DPY30` subunit (`PMID:21423667`), whereas their `B30.2/SPRY` `RBBP5`/`RBL`-binding activation core remains completely intact.

3. **Sharp Domain-Architecture Split Inside `PTHR10598:SF0`: Secondary Loss of the N-terminal `PHD + WH` DNA-Binding Module in `9/23` Members**:
   - **Retained (`14/23` members; `has_phd=True`, `has_wh_ipr053835=True`, `pre_spry_wh_ident_pct` 31.5%–100.0%)**:
     - All **12 metazoan** members (`Q9UBL3`, `A0AA41T7Z4`, `Q91X20`, `D3ZTV7`, `E1BEP4`, `A0A8V0Z4L1`, `F7B5C3`, `A0A1L8GRN8`, `A0A1L8H2D5`, `F1RAW8`, `Q94545`, `G5EFZ3`), basal fission yeast *S. pombe* `O60070`, and amoebozoan *Dictyostelium* `Q55AQ4` retain the coupled N-terminal `PHD` + `ASH2L-like_WH` (`IPR053835`) fold upstream of `SPRY` (`pre_spry_len` = 269–745 aa).
     - Within these 14 `WH`-containing proteins, all 10 vertebrates and *Drosophila* `Q94545` (`K129/R161/K165`) retain basic `Lys`/`Arg` side chains across the DNA-binding surface (`Lys193`, `Lys225`, `Lys229` in `Q9UBL3`), whereas *C. elegans* `G5EFZ3` (`L123/P153/K157`), *S. pombe* `O60070` (`K151/S182/A186`), and *Dictyostelium* `Q55AQ4` (`K532/K676/E680`) substitute one or both α5 recognition-helix lysines (`Lys225`/`Lys229`).
   - **Absent (`9/23` members; `has_phd=False`, `has_wh_ipr053835=False`, `wh_sites_k193_k225_k229=no_WH_domain`, `pre_spry_wh_ident_pct` 14.4%–23.4%)**:
     - **Saccharomycotina (`2` entries)**: *S. cerevisiae* `BRE2` (`P43132`, `pre_spry_len=69` aa—physically shorter than a single WH fold; `B30.2/SPRY:70..295`) and *Candida albicans* `ASH2` (`Q5AK56`, `pre_spry_len=109` aa; `B30.2/SPRY:110..292`).
     - **Pezizomycotina (`4` entries)**: *Aspergillus fumigatus* `Q4WEY5`, *A. nidulans* `Q5AQN1`, *A. oryzae* `Q2U741` (`pre_spry_len=156` aa, disordered low-complexity N-termini), and *Colletotrichum higginsianum* `H1V216` (`pre_spry_len=159` aa).
     - **Viridiplantae (`3` entries)**: *Arabidopsis thaliana* `TRO`/`ASH2R` (`Q9C8J7`, `pre_spry_len=252` aa composed of disordered regions `1..100`, `112..199`, `213..246`) and *Populus trichocarpa* `A0A2K1Z316` (`pre_spry_len=212` aa) and `A0A2K2C3N5` (`pre_spry_len=208` aa).
   - Consequently, `GO:0003677` (`DNA binding`) is **not** `FAMILY_WIDE`, and PAINT's eukaryotic root placement (`PTN000063846`) of `GO:0000976` (`transcription cis-regulatory region binding`) over-propagates a metazoan `WH`-dependent activity onto `WH`-less budding/filamentous fungi and land plants.

## Methods and Reproducibility

- **Dynamic Membership Discovery (Zero Hardcoded Tables)**: `member_survey.py` dynamically unions `interpro/panther/PTHR10598/PTHR10598-entries.csv` (12 reviewed entries) with `.cache/panther/panther-members-19.0.tsv` (18 reference-proteome entries), falling back to any existing `member_architectures.tsv` if `.cache/` is absent.
- **Sequence & Feature Parsing**: Local `genes/*/*/*-uniprot.txt` records are discovered automatically by scanning `AC` lines; remaining UniProtKB flatfiles are retrieved from `https://rest.uniprot.org/uniprotkb/{acc}.txt` and cached only in gitignored `.cache/uniprot_txt/`.
- **Pairwise Structural-Window Alignment**: Using Biopython (`Bio.Align.PairwiseAligner`, `BLOSUM62`, gap open `-10.0`, gap extend `-0.5`, semi-global `target_end_gap_score=0.0`), human `Q9UBL3` (`SV=1`) winged-helix residues `161..271` are aligned strictly within each member's pre-SPRY N-terminal segment (`1..spry_start-1`), and `Q9UBL3` SPRY core residues `380..583` are aligned within the C-terminal SPRY region (`spry_start-20..end`).
- **Command to Reproduce**:
  ```bash
  CDPATH= PYTHONPATH=src:packages/aigr-benchmark/src \
    UV_PROJECT_ENVIRONMENT=/Users/cjm/repos/ai-gene-review/.venv \
    UV_PYTHON=/Users/cjm/repos/ai-gene-review/.venv/bin/python \
    UV_NO_SYNC=1 UV_FROZEN=1 PYTHONDONTWRITEBYTECODE=1 \
    /Users/cjm/repos/ai-gene-review/.venv/bin/python \
    interpro/panther/PTHR10598/PTHR10598-bioinformatics/member_survey.py
  ```
