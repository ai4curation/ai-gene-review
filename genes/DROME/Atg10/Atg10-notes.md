# Curation Notes: Drosophila melanogaster `Atg10` (`UniProtKB:Q4V6A8`)

## Subfamily & PANTHER Release Context
- `Atg10` (`CG12821`, `FB:FBgn0040780`, `UniProtKB:Q4V6A8`, SV 1, 172 aa) is leaf `PTN002292713` of **`PANTHER:PTHR12866:SF5`** (*AUTOPHAGY-RELATED 10, ISOFORM B*) in PANTHER 19.0 PAINT, receiving 5 root `PTN000305307` `IBA` annotations (`GO:0000045`, `GO:0000407`, `GO:0019787`, `GO:0044804`, `GO:0061723`). (In UniProt 2026_05, InterPro's updated HMM scan reassigned `Q4V6A8` `DR PANTHER` to `PTHR14957:SF1`, where chordate and *S. cerevisiae* `ATG10` sit.)
- `ai-gene-review mod-description-deep-research DROME Atg10` returned `no_curated` (Alliance/FlyBase currently serves no hand-written gene synopsis for `FBgn0040780`).

## Sequence & Catalytic Verification
- `Q4V6A8` conserves the autophagy-E2 catalytic cysteine **`Cys129`** (`126-LHPCRTA-132`) on `PANTHER:PTHR12866#atg3_atg10_catalytic_cys`, while lacking all three `ATG3`-specific lipid-conjugation features: it has a short 57-aa pre-`beta3` span (no ~85-aa flexible region), no N-terminal curvature-sensing amphipathic helix, and **`Ile110`** (`107-LHQILTQ-113`, `LOST` on `PANTHER:PTHR12866#atg3_allosteric_thr`).
- FlyBi all-by-all Y2H (`PMID:37061542`) independently detects direct binary binding between `Atg10` (`Q4V6A8`) and `Atg5` (`Q9VFB3`).
- Both `GO:0019787` (`IBA` and `IEA`) rows are refined via `MODIFY` to **`GO:0061651` `Atg12 conjugating enzyme activity`**.
- Both selective-cargo `IBA` rows propagated across the pre-Eukaryota `ATG3`/`ATG10` duplication root `PTN000305307` from single paralogous `ATG3` seeds (`GO:0044804` `nucleophagy` from yeast `ATG3` `SGD:S000005290` and `GO:0061723` `glycophagy` from *Drosophila* `Atg3` `FB:FBgn0036813`) are marked `REMOVE` (`PROPAGATION_BAD` / `WRONG_ORTHOLOG_OR_PARALOG`), matching `PANTHER:PTHR14957` and `PANTHER:PTHR12866` (`TOO_DEEP` -> `MOVE_IBD` into `PTN000305308`).
