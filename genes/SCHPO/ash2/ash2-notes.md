# Curation Notes: Schizosaccharomyces pombe ash2 (`UniProtKB:O60070`)

## Identity & Nomenclature
- **UniProtKB**: `O60070` (`ASH2_SCHPO`, `SV=1`, 652 aa).
- **PomBase**: `SPBC13G1.08c`, symbol `ash2`, UniProt `GN` `ORFNames=SPBC13G1.08c`.
- **PANTHER**: `PANTHER:PTHR10598` / `PANTHER:PTHR10598:SF0`; basal Taphrinomycotina member (`PANTHER:PTN008501936`) that retains the ancestral opisthokont N-terminal `PHD + WH` fold (`pre_spry_len=329` aa; `K151/S182/A186` at the winged-helix positions) lost in sister Pezizomycotina-Saccharomycotina clade `PANTHER:PTN000063887`, while conserving the `B30.2/SPRY` `Swd1`-binding arginine dyad (`F376/R408/D419/R432`).
- **MOD Description**: Not generated for `SCHPO` per `AGENTS.md` (`projects/MOD_DESCRIPTIONS.md` covers only WormBase, FlyBase, and SGD).

## Summary of Annotation Decisions
- **ACCEPT**: `GO:0048188` (`Set1C/COMPASS complex`), `GO:0048189` (`Lid2 complex`, `IDA PMID:12488447`), `GO:0005634` (`nucleus`), `GO:0000785` (`chromatin`), `GO:0000781` (`chromosome, telomeric region`), `GO:0045815` (`transcription initiation-coupled chromatin remodeling`), and `GO:0031509` (`subtelomeric heterochromatin formation`).
- **TOO_GENERAL**: `GO:0005694` (`chromosome`, `IEA GO_REF:0000117`).
- **KEEP_AS_NON_CORE**: `GO:0045814` (`negative regulation of gene expression, epigenetic`, `IMP PMID:25252312`, supported by Set1C-dependent repression at `mat` and subtelomeres in `PMID:25356590`).
- **REMOVE**: `GO:0000976` (`transcription cis-regulatory region binding`, `IBA GO_REF:0000033`).
- **NEW**: `GO:0008047` (`enzyme activator activity`, `ISS PMID:30100186`, `supporting_entities: ["UniProtKB:P43132", "UniProtKB:Q9UBL3"]`).
