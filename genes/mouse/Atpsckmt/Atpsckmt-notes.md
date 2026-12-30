# Curation Notes: mouse Atpsckmt (UniProtKB:Q9D1Z3)

## Identity & Family Placement
- **MGI Symbol**: `Atpsckmt` (alias: `Fam173b`; `MGI:1915323`; `UniProtKB:Q9D1Z3`, sequence version 1, 247 aa).
- **PANTHER 19.0 Subfamily**: `PANTHER:PTHR13610:SF8` (*ATP SYNTHASE SUBUNIT C LYSINE N-METHYLTRANSFERASE*), one-to-one ortholog of human `ATPSCKMT` (`Q6P4H8`, 85.0% identity over 187 aligned columns), leaf `PTN000341048`.
- **Conserved Catalytic & Pocket Residues**:
  - Motif I SAM-binding loop: `88-VDIGSGDGRIVI-99` (`Asp89`, `Gly91`, corresponding to human `Q6P4H8` `Asp94`, `Gly96`).
  - Motif Post-I ribose-diol glutamate: `109-VGYELNPWL-117` (`Glu112`, corresponding to human `Q6P4H8` `Glu117`).
  - `β4` substrate-channel motif: `152-VVIFGVP-158` (`Gly156`, corresponding to human `Q6P4H8` `Gly161`).

## Key Experimental & Annotation Decisions
1. **Direct Mouse Knockout Evidence (`PMID:30530489`)**:
   - CRISPR/Cas9 disruption of `Fam173b` in mouse Neu2A neuroblastoma cells completely abolishes endogenous `Lys-43` trimethylation of mitochondrial ATP synthase subunit c and reduces basal and ATP-synthesis-linked oxygen consumption.
   - `GO:0016279`, `GO:0018023`, `GO:1905273`, and `GO:1905706` are all `ACCEPT`.
   - `GO:0018022` (`peptidyl-lysine methylation`, `ISO` from `UniProtKB:Q6P4H8`) is refined (`MODIFY`) to `GO:0018023` (`peptidyl-lysine trimethylation`), which both donor `Q6P4H8` and mouse `Atpsckmt` already carry.
2. **Subcellular Localization (`PMID:29444090`, `PMID:30530489`)**:
   - Endogenous `mFam173b` localizes to mitochondria in primary mouse sensory neurons (`PMID:29444090`), and immunogold EM in mouse N2A cells shows predominant localization in mitochondrial cristae (`GO:0030061` -> `ACCEPT`; root `GO:0005739` -> `ACCEPT`; intermediate `GO:0031966` `mitochondrial membrane` -> `TOO_GENERAL`, consistent with human `ATPSCKMT`).
3. **Sensory Perception of Pain (`GO:1904058`, `PMID:29444090`, `PMID:37944527`)**:
   - Intrathecal `mFam173b` antisense knockdown (`PMID:29444090`) and `Atpsckmt+/-` haploinsufficiency (`PMID:37944527`) attenuate persistent inflammatory hyperalgesia and hyperalgesic priming in mice, and catalytic mutants `D94A` (`Asp89`) and `E117A` (`Glu112`) fail to prolong hyperalgesia. Consistently adjudicated `KEEP_AS_NON_CORE` alongside human `ATPSCKMT`.
