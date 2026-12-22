# asph (`UniProtKB:A0A8M2BAF4`, *Danio rerio*) — Curation Notes

## Identity & Sequence Architecture
- **Gene / Accession**: `asph` (`UniProtKB:A0A8M2BAF4`, unreviewed TrEMBL reference-proteome entry, `SV=1`, 475 aa; `ZFIN:ZDB-GENE-031112-5`; `NCBITaxon:7955` *Danio rerio*; `PANTHER:PTHR12366:SF32`).
- **Subfunctionalized non-catalytic `SF32` paralog architecture (`file:interpro/panther/PTHR12366/PTHR12366-bioinformatics/RESULTS.md`)**:
  - Following the pre-Euteleostomi vertebrate duplication `PANTHER:PTN008536958`, `PTHR12366:SF32` (`PANTHER:PTN008536959`: *Danio rerio* `A0A8M2BAF4`, *Oryzias latipes* `A0A3B3H6K5`, *Xenopus laevis* `A0A8J1L2N8`) lost the C-terminal TPR and dioxygenase exons and subfunctionalized into a dedicated non-catalytic junctate/humbug-like ER/SR Ca2+-regulatory membrane paralog (while bony vertebrates retained catalytic `ASPH` in `SF33`).
  - `A0A8M2BAF4` (475 aa) preserves the N-terminal cytoplasmic tail, single-pass type II ER/SR transmembrane helix (`37..61`), `IPR007943` (`Asp_b-hydroxylase/Triadin_N`, `25..106`), luminal EF-hand-like acidic Ca2+-binding motif (`89-DADGDGDFDVEDAK-102`, conserving all five Ca2+-ligating positions `Asp89`, `Asp91`, `Asp93`, `Asp95`, and `Asp100`), and an acidic disordered luminal domain (`144..475`).
  - It **completely lacks** TPR repeats (`IPR011990`) and the C-terminal `IPR007803` (`Asp_Arg_Hydrox`) dioxygenase domain (random-background full-sequence alignment score `30.0` against human `Q12797` `560..758`, lacking all eight catalytic positions `-/-/-/-/-/-/-/-`; `0/11` UniProtKB entries of `ZDB-GENE-031112-5` on Chromosome 2 contain `IPR007803`), whereas zebrafish retains a separate full-length catalytic `PTHR12366:SF33` co-ortholog `unm_hu7910` on Chromosome 7 (`ZFIN:ZDB-GENE-120727-22`, `GeneID:559236`, `UniProtKB:A0A2R8QJF6`, 600 aa, conserving `S510/H521/G523/R530/H532/D563/H567/R577`, omitted from PANTHER 19.0's Ensembl-centric reference-proteome tree; `RESULTS.md`).

## GO Disposition Summary
- **`REMOVE` (catalytic over-propagation onto dioxygenase-less `SF32` paralog)**:
  - `GO:0062101` (`peptidyl-aspartic acid 3-dioxygenase activity`; `IBA` `GO_REF:0000033` from `PANTHER:PTN002644231`): PAINT propagates `GO:0062101` across vertebrate duplication `PTN008536958` without an IRD block on `SF32` clade `PTN008536959`; recorded `GO_CENTRAL` `OVER_PROPAGATION` source defect.
  - `GO:0062101` (`peptidyl-aspartic acid 3-dioxygenase activity`; `IEA` `GO_REF:0000002` via `InterPro:IPR039038`): family-level `IPR039038` matches `A0A8M2BAF4` via N-terminal `IPR007943` despite absence of `IPR007803`; recorded `INTERPRO` `SCOPE_OVER_REACH` source defect.
- **`ACCEPT` (core)**:
  - `GO:0005783` (`endoplasmic reticulum`; `IBA` `GO_REF:0000033`): conserved type II ER/SR transmembrane anchor (`37..61`); root organelle retained alongside `NEW` `GO:0005789` per `projects/ORGANELLES.md`.
  - `GO:0051480` (`regulation of cytosolic calcium ion concentration`; `IBA` `GO_REF:0000033`): retained vertebrate ER/SR luminal Ca2+-sensing module (`89-DADGDGDFDVEDAK-102` + acidic luminal tail, homologous to mammalian junctate `PMID:11007777`, `PMID:22586105`).
- **`TOO_GENERAL`**:
  - `GO:0012505` (`endomembrane system`; `IEA` `GO_REF:0000044`) and `GO:0016020` (`membrane`; `IEA` `GO_REF:0000120`): true umbrella terms entailed by `GO:0005783` and `GO:0005789`.
- **`NEW` (non-redundant)**:
  - `GO:0005789` (`endoplasmic reticulum membrane`; `ISS` from `UniProtKB:Q12797`, `PMID:11007777`): conserved N-terminal single-pass ER transmembrane helix (`37..61`).
  - `GO:0005509` (`calcium ion binding`; `ISS` from `UniProtKB:Q12797`, `PMID:22586105`): conserved 14-residue luminal EF-hand-like Ca2+-binding loop (`89-DADGDGDFDVEDAK-102`).
