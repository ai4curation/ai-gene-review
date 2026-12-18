# Curation Notes for Human `ATG9A` (`UniProtKB:Q7Z3C6`)

## 1. Protein Identity, Subfamily & Isoform Architecture

- **Accession & Nomenclature**: `UniProtKB:Q7Z3C6` (`SV=3`, canonical `Q7Z3C6-1` = `839 aa`), HGNC symbol `ATG9A` (`HGNC:22408`; aliases `APG9L1`, `mAtg9`).
- **PANTHER 19.0 Placement**: `PANTHER:PTHR13038` (`APG9 AUTOPHAGY 9`), subfamily `PANTHER:PTHR13038:SF13` (`AUTOPHAGY-RELATED PROTEIN 9A`), leaf `PTN002490437` (`19` steps below Eukaryota root `PTN000315580`, sister to vertebrate `ATG9B` `SF14` across vertebrate duplication node `PTN000315586`).
- **Homotrimeric 4-TM + 2-Reentrant Scramblase Architecture**:
  - Cryo-EM structures (`PDB:6WQZ`, `PDB:6WR4` at `2.9 Å` [PMID:32610138]; `PDB:7JLO` [PMID:33106659]) superseded earlier 6-transmembrane hydropathy predictions [PMID:16940348]. Each protomer of the domain-swapped homotrimer contains **four full-span transmembrane alpha-helices** (`TM1` `62-MLIGEIFELMQFLFVVAFTTFLV-84`, `TM2` `129-NGSLITILVIAGVFWIHRLIKFIYNI-154`, `TM3` `372-LLTLLAKNGAFFAGSILAVLIALTIY-397`, `TM4` `407-VLTTVTLLGVTVTVCRSF-424`) and **two proline-kinked membrane-reentrant hairpins** (`Reentrant_H1` `291-LWIGIANFLLCPLILIWQILYAFFSYAEVLKREPGALG-328` kinked at `Pro302` plus amphipathic lateral helix `320-LKREPGALG-328`; `Reentrant_H2` `471-YKAVFILEELLSPIVTPLILIF-492` kinked at `Pro483`/`Pro487`), leaving both the N-terminus (`1..61`) and C-terminal helical platform/tail (`493..839`) cytosolic.
  - Key functional coordinates verified on `Q7Z3C6` (`SV=3`):
    - `8-YQRLE-12` (`Tyr8`): cytosolic N-terminal tyrosine-based sorting signal bound by the AP-4 `μ4` subunit (`AP4M1`) for export of ATG9A vesicles from the trans-Golgi network [PMID:29180427, PMID:30262884].
    - `Cys155` / `Cys156`: cytosolic S-palmitoylation sites immediately following `TM2` coordinating TGN-to-phagophore trafficking [PMID:40394978].
    - `Asn265` (`263-FLNEW-267`) and `321-KRE-323` (`320-LKREPGALG-328`): lateral-portal cytosolic opening residues (`N265W` impairs autophagy [PMID:32610138]; `K321L/R322L/E323L` reduces scramblase activity [PMID:33106659]).
    - `398-DED-400` (`396-IYDED-400`): electronegative luminal pore-mouth acidic patch between `TM3` and `TM4`.
    - `Thr412`, `Gly415`, `Thr419`, `Arg422` (`TM4` `407-VLTTVTLLGVTVTVCRSF-424`): central/lateral lipid-headgroup translocation groove (`T419W` + `321-LLL-323` and `M4` mutant `T412W/L413F/G415W/T419W` reduce dithionite-assayed phospholipid scrambling and yield smaller autophagosomes [PMID:33106659]; `R422W` occludes the central-to-lateral pore junction and abrogates rescue in `ATG9A`-KO cells [PMID:32610138]).
    - `515-VGDTC-519` (`Gly516`): conserved C-terminal platform turn required for ER-to-Golgi export [PMID:27663665].
    - `711-LYM-713`: C-terminal tripeptide supporting intra-Golgi sorting [PMID:27316455]; extreme C-terminal HORMA dimer-interacting region (`HDIR`) engages `ATG13`–`ATG101` during mitophagy initiation [PMID:36791199].
- **Alternative Splice Isoforms**:
  - `Q7Z3C6-2` (`778 aa`, missing `1..61`): retains all 6 membrane-embedded segments (`TM1` starts at `Met62`), `TM4` (`Arg422`), and `Gly516`, but lacks the `8-YQRLE-12` AP-4 sorting signal (`Cys155`/`Cys156` remain intact).
  - `Q7Z3C6-3` (`528 aa`, replacing `455..528` and missing `529..839`): lacks `Reentrant_H2` (`471..492`), `515-VGDTC-519` (`Gly516`), and the entire C-terminal ATG2A/ATG13-ATG101 interaction platform.

## 2. Audit of `ATG9A-deep-research-affinage.md`

- **Strengths**: Accurately synthesizes 53 primary citations covering homotrimeric phospholipid scramblase activity (`PMID:33106659`, `PMID:32610138`), 3:1 `ATG9A` trimer:`ATG2A` coupling (`PMID:36347259`), `HDIR` binding to `ATG13`–`ATG101` (`PMID:36791199`), AP-4–`RUSC2` TGN export (`PMID:29180427`, `PMID:30262884`), `SNX4`/`SNX18`/retromer endosomal recycling (`PMID:29437695`, `PMID:32513819`, `PMID:33468622`), `IQGAP1`–`ESCRT-III` plasma membrane repair and autophagosome closure (`PMID:34257406`, `PMID:39745851`), `PI4K2A`/`ARFIP2` lysosomal repair (`PMID:40460835`), and exact human residue numbers (`Gly516` in `V515-C519`, `Leu340`–`Leu354`, `L711YM713`, `Cys155`/`Cys156`).
- **Source Defects Recorded**:
  1. `WRONG_TERM` in `Affinage mechanism profile`: asserts `GO:0140096 catalytic activity, acting on a protein` as an intrinsic molecular activity of `ATG9A` while omitting `GO:0017128` (`phospholipid scramblase activity`) in favor of coarse `goslim_generic` `GO:0005215 transporter activity` and `GO:0008289 lipid binding`. `ATG9A` has no enzymatic activity on protein substrates (partner kinases/ubiquitin ligases `ULK1`, `PI4KB`, `TRAF6`, and `MARCH9` act on or with `ATG9A`).
  2. `WRONG_STATEMENT` in `Dated findings`: lists `PMID:20124090` (Tamura et al., *J Histochem Cytochem* **2010**, immunohistochemical localization of mouse `Atg9a` in mouse brain Purkinje cells) under publication year `2020`.

## 3. Key Annotation Decisions

- **Core Molecular Function & Biological Process**: `GO:0017128` (`phospholipid scramblase activity`, `IDA`/`IBA`) and `GO:0000045` (`autophagosome assembly`, `IDA`/`IMP`) plus `GO:0034497` (`protein localization to phagophore assembly site`, `IBA`) are `ACCEPT`, backed by structured `residue_claims` referencing `PANTHER:PTHR13038#arg422_tm4_pore_junction`, `#gly415_tm4_lateral_pore_groove`, `#thr419_tm4_vertical_pore_lining`, and `#gly516_cterm_platform_export_motif`.
- **Negated `GO:0000421` (`NOT located_in autophagosome membrane`, `IDA`, `PMID:22456507`)**: `ACCEPT` — Orsi et al. (`PMID:22456507`) demonstrated by CLEM and immuno-EM that mammalian `ATG9A` vesicles interact dynamically and transiently with phagophores and autophagosomes without integrating stably into closed autophagosome membranes.
- **Over-Propagated Yeast NVJ Process (`GO:0034727` `piecemeal microautophagy of the nucleus`, `IBA`)**: `MARK_AS_OVER_ANNOTATED`, quoting `ATG9A-phylo.yaml` and `PMID:18701704`, harmonized with `PTHR13038-review.yaml` (`TOO_DEEP` -> `MOVE_IBD` to `PTN000315655`, `Saccharomycetaceae`) and `human/ATG9B` / `worm/atg-9`.
- **Erroneous Inter-Ontology Inference (`GO:0017121` `plasma membrane phospholipid scrambling`, `IEA` `GO_REF:0000108`)**: `MARK_AS_OVER_ANNOTATED` (harmonized with `human/ATG9B` and `PTHR13038-review.yaml` `NOT_APPLICABLE`).
- **10 `GO:0005515` (`protein binding`, `IPI`) Rows**: `REMOVE` per `protein_binding_policy.py` (uninformative root binding term).
