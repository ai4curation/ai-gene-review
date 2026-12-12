# Curation Notes: Drosophila melanogaster ash2 (`UniProtKB:Q94545`)

## Identity & Nomenclature
- **UniProtKB**: `Q94545` (`ASH2_DROME`, `SV=2`, 556 aa; isoforms `Q94545-1` and `Q94545-2`).
- **FlyBase**: `FBgn0000139`, symbol `ash2`, UniProt `GN` `ORFNames=CG6677`.
- **PANTHER**: `PANTHER:PTHR10598` / `PANTHER:PTHR10598:SF0`; retains both the N-terminal PHD + winged-helix module (`K129/R161/K165`) and C-terminal `B30.2/SPRY` basic pocket (`Y335/R365/Q376/R389`).
- **MOD Description Audit (`ash2-deep-research-flybase.md`)**: Assessed as `relevance: HIGH`, `correctness: VERIFIED` (concise, accurate two-sentence summary of H3K4 methyltransferase complex membership and trithorax homeotic/patterning phenotypes; uncited).

## Summary of Annotation Decisions
- **ACCEPT**: `GO:0048188` (`Set1C/COMPASS complex`), `GO:0044665` (`MLL1/2 complex`), `GO:0044666` (`MLL3/4 complex`), `GO:0003677` (`DNA binding`, `IDA PMID:21310711`), `GO:0003713` (`transcription coactivator activity`, `IMP PMID:23197473`), `GO:0019899` (`enzyme binding` with `UniProtKB:P20659` and `UniProtKB:Q8IRW8`, `PMID:23197473`), `GO:0005634` (`nucleus`), `GO:0005694` (`chromosome`), `GO:0005700` (`polytene chromosome`), `GO:0005703` (`polytene chromosome puff`), `GO:0045815` (`transcription initiation-coupled chromatin remodeling`), `GO:0045944` (`positive regulation of transcription by RNA polymerase II`), `GO:0032968` (`positive regulation of transcription elongation by RNA polymerase II`).
- **TOO_GENERAL**: `GO:0006338` (`chromatin remodeling`), `GO:0006357` (`regulation of transcription by RNA polymerase II`), `GO:0010628` (`positive regulation of gene expression`).
- **KEEP_AS_NON_CORE**: Developmental and hormonal phenotypes `GO:0007420` (`brain development`), `GO:0007444` (`imaginal disc development`), `GO:0035209` (`pupal development`), `GO:0002168` (`instar larval development`), `GO:0035075` (`response to ecdysone`), `GO:0048813` (`dendrite morphogenesis`), `GO:0007474` (`imaginal disc-derived wing vein specification`), `GO:0007476` (`imaginal disc-derived wing morphogenesis`).
- **MARK_AS_OVER_ANNOTATED**: `GO:0000976` (`transcription cis-regulatory region binding`, `IBA GO_REF:0000033`) and `GO:0010629` (`negative regulation of gene expression`, `IMP PMID:12626737` whole-larva microarray secondary upregulation).
- **REMOVE**: All 5 bare `GO:0005515` (`protein binding`) rows.
- **NEW**: `GO:0008047` (`enzyme activator activity`, `ISS PMID:26886794`, `supporting_entities: ["UniProtKB:Q9UBL3"]`).
