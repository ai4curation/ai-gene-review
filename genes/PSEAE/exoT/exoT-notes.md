# exoT (Pseudomonas aeruginosa PAO1; UniProtKB:Q9I788) — Curation Notes

## Identity & Bifunctional Domain Architecture
- **Gene / Ordered Locus / Protein**: `exoT` / `PA0044` (`UniProtKB:Q9I788`, `sv=1`, 457 aa; Exoenzyme T) from *Pseudomonas aeruginosa* reference strain PAO1 (`NCBITaxon:208964`).
- **PANTHER Family**: `PTHR10339` (*ADP-RIBOSYLTRANSFERASE*) / subfamily `PTHR10339:SF25` (*SECRETED EXOENZYME S*), paralogous (76% amino acid identity) to `ExoS` (`UniProtKB:G3XDA1` / `PA3841`). Unlike `exoS` and `exoU` (which are variably present in clinical isolates), `exoT` is conserved across nearly all virulent clinical strains of *P. aeruginosa*.
- **Domain Architecture (1-based coordinates on `Q9I788`, `sv=1`)**:
  1. **N-terminal T3SS secretion signal, SpcS chaperone-binding domain (`CBD`, ~aa 23–79, PDB `4JMF`/`6JNP`), and membrane-localization domain (`MLD`)**: Interacts with dimeric class I T3SS chaperone `SpcS` (`Asn65`, `Phe67`, `Trp88` at interface; `PMID:24387107`) to maintain secretion competence prior to type III translocation into the eukaryotic host cell cytoplasm.
  2. **Bacterial Rho-GAP domain (`aa 99–232`, `InterPro:IPR003537` / `PROSITE:PS52059`)**: Contains the catalytic **arginine finger `Arg149`** (`R149K` and `R149G` abolish GAP activity in vitro and in vivo; `PMID:11298647`, `PMID:11895987`, `PMID:12807879`). Acts in vivo as a GTPase-activating protein toward host **RhoA, Rac1, and Cdc42** (and **NOT Ras**!), disassembling actin stress fibers, inhibiting bacterial phagocytosis/internalization, blocking cytokinesis, and triggering mitochondrial intrinsic apoptosis via Bax/Bid, cytochrome c release, and caspase-9/caspase-3 activation (`PMID:26451042`).
  3. **C-terminal cholera-toxin-like `R-S-E` mono-ADP-ribosyltransferase (`mART` / `ADPRT`) domain (`aa 242–418`, `PROSITE:PS51996`) + C-terminal host `14-3-3` binding region (`aa 419–457`, PDB `6GNN`)**:
     - Retains the complete `R-S-EXE` catalytic triad: **`Arg322`** (`321-FRG-323`, UniProt `ACT_SITE 322`), **`Ser346`** (`346-STS-348`, UniProt `ACT_SITE 346`), anterior **`Glu383`**, and invariant catalytic **`Glu385`** (`383-EQE-385`, UniProt `ACT_SITE 385`; `E383D/E385D` double substitution completely abolishes ADPRT activity in vitro and in vivo; `PMID:12807879`, `PMID:14688136`).
     - **Host Cofactor Activation (`PMID:30224724`)**: Latent inside the bacterium (protecting *P. aeruginosa* from self-intoxication) and activated inside the host cytoplasm upon binding host **14-3-3** proteins (e.g. `14-3-3beta` / `YWHAB`, PDB `6GNN`), which chaperone an extensive hydrophobic surface on the mART domain alongside the C-terminal amphipathic motif.
     - **Sharp Substrate Divergence from `ExoS` (`PMID:11298647`, `PMID:12807879`, `PMID:26020630`)**: Whereas promiscuous `ExoS` ADP-ribosylates Ras, Ral, Rab, Rac, and ERM proteins, `ExoT` **does NOT modify or interfere with Ras** (`PMID:11298647`). Instead, `ExoT` selectively mono-ADP-ribosylates host SH2/SH3 adaptor proteins **CrkI and CrkII (`CRK`)** (at `Arg20` in the SH2 domain) and glycolytic **PGK1** (`PMID:12807879`, `PMID:26020630`). Modification of `Crk` disrupts focal adhesions (`p130Cas`–`Crk` interaction) and transforms `Crk` into a cytotoxin that induces **atypical anoikis apoptosis** (`PMID:26020630`).

## Confirmed UniProt `CC:FUNCTION` Defect (`Q9I788`)
- `file:PSEAE/exoT/exoT-uniprot.txt` lines 115–116 state:
  `GTPase-activating protein (GAP) for host Rho GTPases including RhoA, Rac1, Cdc42 and Ras (PubMed:11895987).`
- This is factually wrong on two counts:
  1. `Ras` is not a Rho-family GTPase, and `PMID:11895987` assayed only `RhoA`, `Rac1`, and `Cdc42` (never claiming GAP activity on `Ras`).
  2. `PMID:11298647` (*"Exoenzyme T of Pseudomonas aeruginosa elicits cytotoxicity without interfering with Ras signal transduction"*) explicitly proved that `ExoT` does not interfere with `Ras` signaling.
- Recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defects` entry on `file:PSEAE/exoT/exoT-uniprot.txt` (`slot: CC:FUNCTION`, `requested_change: CHECK`).

## Annotation Review Summary
- All 7 existing annotations (`GO:0005096` `IEA`, `GO:0005576` `EXP` + `IEA`, `GO:0106274` `EXP` x2 + `IEA`, `GO:0141029` `EXP`) are accurate core claims -> `ACCEPT` (with 4 `RETAINED` `residue_claims` on `GO:0106274` `IEA` mapping `P52961` `179:R, 202:S, 238:E, 240:E` -> `Q9I788` `322:R, 346:S, 383:E, 385:E`).
- Added 3 well-supported `NEW` annotations capturing missing core host-pathogen compartments and processes:
  - `GO:0030430` (`host cell cytoplasm`, `IDA`, `PMID:12807879`) — T3SS translocation into host cytosol where ExoT modifies cytosolic CrkI/CrkII and Rho GTPases.
  - `GO:0044083` (`symbiont-mediated perturbation of host Rho small GTPase signal transduction`, `IMP`, `PMID:11895987`) — Arg149-dependent in vivo inactivation of host RhoA, Rac1, and Cdc42.
  - `GO:0052151` (`symbiont-mediated activation of host apoptosis`, `IMP`, `PMID:26020630`) — ADPRT/Crk-driven atypical anoikis and GAP-driven mitochondrial apoptosis (`PMID:26451042`).
