# Curation Notes: Caenorhabditis elegans ash-2 (`UniProtKB:G5EFZ3`)

## Identity & Nomenclature
- **UniProtKB**: `G5EFZ3` (`ASH2_CAEEL`, `SV=1`, 570 aa).
- **WormBase**: `WBGene00012458` (`Y17G7B.2a` / `CE19035`), symbol `ash-2`, UniProt `GN` `ORFNames=Y17G7B.2`.
- **PANTHER**: `PANTHER:PTHR10598` / `PANTHER:PTHR10598:SF0`; retains the `B30.2/SPRY` RBBP-5-binding pocket (`Y325/R355/Q366/R379`) and `PHD+WH` fold, but substitutes two of the three vertebrate winged-helix basic residues (`L123/P153/K157`).
- **MOD Description Audit (`ash-2-deep-research-wormbase.md`)**: Assessed as `relevance: HIGH`, `correctness: VERIFIED` (accurate, uncited WormBase summary covering COMPASS H3K4me3 function, germline lifespan regulation, embryonic/fertility phenotypes, and nuclear localization).

## Summary of Annotation Decisions
- **ACCEPT**: `GO:0048188` (`Set1C/COMPASS complex`, `IBA` and `IEA`) and `GO:0005634` (`nucleus`, `IEA` and `IDA PMID:20555324`).
- **KEEP_AS_NON_CORE**: `GO:0008340` (`determination of adult lifespan`, `IMP PMID:20555324`) and `GO:0012501` (`programmed cell death`, `IMP PMID:27472063`).
- **REMOVE**: `GO:0000976` (`transcription cis-regulatory region binding`, `IBA GO_REF:0000033`).
- **NEW**: `GO:0008047` (`enzyme activator activity`, `ISS PMID:26886794`, `supporting_entities: ["UniProtKB:Q9UBL3"]`) and `GO:0006338` (`chromatin remodeling`, `IMP PMID:20555324`; note `GO:0051568` `histone H3-K4 methylation` and `GO:0016570` `histone modification` were obsoleted in GO as molecular functions).
