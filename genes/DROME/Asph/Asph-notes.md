# Asph (`UniProtKB:A0A0B4KFS5`, *Drosophila melanogaster*) — Curation Notes

## Identity & Sequence Architecture
- **Gene / Accession**: `Asph` (`UniProtKB:A0A0B4KFS5`, unreviewed TrEMBL reference-proteome entry, `SV=1`, 991 aa; `CG8421`, `FlyBase:FBgn0034075`; `NCBITaxon:7227` *Drosophila melanogaster*; `PANTHER:PTHR12366:SF29`).
- **Domain architecture (`file:interpro/panther/PTHR12366/PTHR12366-bioinformatics/RESULTS.md`, `Asph-uniprot.txt`)**:
  - N-terminal cytoplasmic region (`1..53`), single-pass endoplasmic reticulum transmembrane helix (`54..72`), acidic disordered luminal linker, luminal TPR repeats (`IPR011990` / `IPR019734`), and C-terminal Fe(II)/2-oxoglutarate-dependent `Asp_Arg_Hydrox` double-stranded beta-helix dioxygenase domain (`826..978`, `IPR007803`). The locus also expresses a shorter non-catalytic 3'-truncated humbug-like transcript (`PMID:10956665`).
  - **100% catalytic-center conservation (`A0A0B4KFS5`, `SV=1`)**: `Ser900`, `His911`, `Gly913`, `Arg920`, `His922`, `Asp954`, `His958`, and `Arg968` match human `Q12797` `S668/H679/G681/R688/H690/D721/H725/R735` across all 8 positions.
  - **Absence of vertebrate junctin and luminal EF-hand-like Ca2+-binding motif**: `A0A0B4KFS5` (like all 12 `SF29` leaves) lacks both striated-muscle junctin splicing and the vertebrate luminal `91-DADGDGDFDVDDAK-104` EF-hand-like Ca2+-binding loop (`RESULTS.md`).

## Audit of FlyBase Gene Summary (`Asph-deep-research-flybase.md`)
- `file:DROME/Asph/Asph-deep-research-flybase.md` states: `"Aspartyl beta-hydroxylase (Asph) encodes a protein predicted to catalyze the oxidative decarboxylation of 2-oxoglutarate in the synthesis of peptidyl-3-hydroxy-L-aspartic acid. It might be involved in neurogenesis since lack of Asph function enhances the expanded htt-fragment-induced eye phenotype."`
- **Assessment (`relevance: MEDIUM`, `correctness: LOW_QUALITY`)**:
  - While the predicted 2-oxoglutarate-dependent peptidyl-aspartate 3-hydroxylase reaction is sound, extrapolating endogenous `neurogenesis` involvement from an ectopic human mutant-Huntingtin polyglutamine eye-degeneration modifier screen is unsubstantiated (`WRONG_STATEMENT`, `cause: SPECULATION_AS_ASSERTION`, `resource: FLYBASE`). Never cite `Asph-deep-research-flybase.md` on positive assertions.

## GO Disposition Summary
- **`ACCEPT` (core)**:
  - `GO:0062101` (`peptidyl-aspartic acid 3-dioxygenase activity`; `IBA` `GO_REF:0000033`, `IEA` `GO_REF:0000120`): intact `IPR007803` dioxygenase domain (`826..978`) and 8/8 active-site conservation (`H911/G913/D954/H958/R968`).
  - `GO:0005783` (`endoplasmic reticulum`; `IBA` `GO_REF:0000033`): conserved single-pass ER transmembrane anchor (`54..72`) and embryo LOPIT endomembrane fractionation (`PMID:19317464`); root organelle kept alongside `NEW` `GO:0005789` per `projects/ORGANELLES.md`.
- **`TOO_GENERAL`**:
  - `GO:0012505` (`endomembrane system`; `HDA` `PMID:19317464`): high-throughput LOPIT organelle-proteomics assignment that is true of an ER membrane protein but uninformative given `GO:0005783` and `GO:0005789`.
- **`REMOVE` (vertebrate SR/ER Ca2+-regulatory over-propagation)**:
  - `GO:0051480` (`regulation of cytosolic calcium ion concentration`; `IBA` `GO_REF:0000033` seeded from rat `RGD:1312000` junctin `PMID:17150191`): PAINT placed `GO:0051480` at Eukaryota root `PTN002644231` rather than vertebrate duplication node `PTN008536958`; removed with `GO_CENTRAL` `OVER_PROPAGATION` source defect.
- **`NEW` (non-redundant)**:
  - `GO:0005789` (`endoplasmic reticulum membrane`; `ISS` from `UniProtKB:Q12797`, `PMID:31659163`): conserved single-pass N-terminal ER transmembrane helix (`54..72`).
  - `GO:0036140` (`[protein]-asparagine 3-dioxygenase activity`; `ISS` from `UniProtKB:Q12797`, `PMID:31659163`): conserved dual EGF-domain peptidyl-Asn 3-dioxygenase active site (`S900/H911/H922/D954/H958/R968`).
  - `GO:0005506` (`iron ion binding`; `ISS` from `UniProtKB:Q12797`, `PMID:31659163`): conserved Fe(II)-coordinating `His911`/`His958` dyad and `Asp954`.
  - `GO:0042264` (`peptidyl-aspartic acid hydroxylation`; `ISS` from `UniProtKB:Q12797`, `PMID:31659163`): core biological process corresponding to `GO:0062101`.
