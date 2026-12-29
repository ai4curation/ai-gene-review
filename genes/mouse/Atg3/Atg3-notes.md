# Curation Notes: Mus musculus `Atg3` (`UniProtKB:Q9CPX6`)

## Summary of Experimental Characterization
- Mouse `Atg3` (`MGI:1915091`, `Q9CPX6`, SV 1, 314 aa; 97% identical to human `Q9NT62`) is one of the primary mammalian experimental models for `PTHR12866:SF2`: `Atg3-/-` mice completely lack LC3/GABARAP lipidation, accumulate unclosed isolation membranes, and die within 1 day of birth (`PMID:18768753`), while `PMID:24747438` defined the N-terminal curvature-sensing amphipathic helix (`residues 4-19`) and `PMID:20723759` / `PMID:25686249` discovered autocatalytic `ATG12` conjugation onto `Lys243` (`241-VKKTVTI-247`).

## Key Curation Decisions
1. **Stale MGI `ISO` `GO:0000153` (`cytoplasmic ubiquitin ligase complex`) -> `REMOVE` + `source_defects`**: Projected from a retired human `Q9NT62` annotation; `Atg3` is a soluble E2-like enzyme for Atg8-PE lipidation, not a ubiquitin ligase complex subunit.
2. **`GO:0019776` (`Atg8-family ligase activity`, `IMP | PMID:20723759`) -> `MODIFY` to `GO:0141046`**, whereas **`GO:0019777` (`Atg12 transferase activity`, `IDA | PMID:20723759`) -> `KEEP_AS_NON_CORE`** (captures genuine `Lys243` `ATG12~ATG3` auto-conjugation).
3. **Downstream `Atg3-/-` MEF phenotypes (`GO:0050765` negative regulation of phagocytosis in `PMID:24035364`, `GO:1902017` regulation of cilium assembly in `PMID:24089205`, `GO:0043653` in `PMID:20723759`) -> `MARK_AS_OVER_ANNOTATED`**, and **`NEW` `GO:0006501` (`C-terminal protein lipidation`, `IMP | PMID:18768753`)** added.
