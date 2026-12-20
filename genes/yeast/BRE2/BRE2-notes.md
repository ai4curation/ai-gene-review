# Curation Notes: Saccharomyces cerevisiae BRE2 (`UniProtKB:P43132`)

## Identity & Nomenclature
- **UniProtKB**: `P43132` (`BRE2_YEAST`, `SV=2`, 505 aa).
- **SGD**: `S000004005`, symbol `BRE2`, UniProt `GN` synonym `CPS60`, ordered locus name `YLR015W`.
- **PANTHER**: `PANTHER:PTHR10598` / `PANTHER:PTHR10598:SF0`; lacks the N-terminal `PHD + WH` DNA-binding module (`pre_spry_len=69` aa, `B30.2/SPRY:70..295`, recorded as an explicit `member_exceptions` entry for winged-helix DNA binding in `PTHR10598-review.yaml`), while conserving the `B30.2/SPRY` `Swd1p`-coordinating arginine dyad (`W119/R183/E194/R207`) and C-terminal `Sdc1p`-binding SDI helix.
- **MOD Description Audit (`BRE2-deep-research-sgd.md`)**: Assessed as `relevance: HIGH`, `correctness: VERIFIED` (concise, accurate SGD summary attributing H3K4 methylation to COMPASS and noting the C-terminal SDI domain).

## Summary of Annotation Decisions
- **ACCEPT**: All 23 `GO:0048188` (`Set1C/COMPASS complex`) rows, `GO:0005634` (`nucleus`), `GO:0000781` (`chromosome, telomeric region`), and `GO:0031509` (`subtelomeric heterochromatin formation`).
- **KEEP_AS_NON_CORE**: `GO:0000723` (`telomere maintenance`, `IMP PMID:11742990`).
- **MARK_AS_OVER_ANNOTATED**: All 4 `contributes_to GO:0042800` (`histone H3K4 methyltransferase activity`) rows (`IDA PMID:11742990`, `IMP PMID:11752412`, `IDA PMID:11805083`, `IMP PMID:11805083`, `assigned_by=SGD`) with `PROBABLE` `SGD` `source_defects` (`CHECK` -> `GO:0008047` `enzyme activator activity`), because isolated Set1p catalyzes basal H3K4 monomethylation independently (so GO's `contributes_to` criterion is not met; cf. `projects/SDH_GP2TERM_CONTRIBUTES_TO.md`) while Bre2p/Cps60 allosterically activates Set1p (`PMID:30100186`, `PMID:31922488`).
- **REMOVE**:
  - `GO:0000976` (`transcription cis-regulatory region binding`, `IBA GO_REF:0000033`) because Bre2p lacks the `IPR053835` winged-helix DNA-binding domain (`BRE2-phylo.yaml`).
  - All 11 bare `GO:0005515` (`protein binding`) rows.
- **NEW**: `GO:0008047` (`enzyme activator activity`, `IDA PMID:30100186`) and `GO:0006338` (`chromatin remodeling`, `IDA PMID:31922488`; note `GO:0051568` `histone H3-K4 methylation` and `GO:0016570` `histone modification` were obsoleted in GO as molecular functions).
