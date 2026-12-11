# Curation Notes for Mouse Asap1 (`UniProtKB:Q9QWY8`, `PANTHER:PTHR45854:SF2`)

## 1. Gene & Family Identity
- **MGI symbol**: `Asap1` (*ArfGAP with SH3 domain, ankyrin repeat and PH domain 1*; aliases `Def-1`, `Ddef1`, `Pag2`, `s19`).
- **UniProtKB**: `Q9QWY8` (canonical isoform `Asap1a` / `Q9QWY8-1`, 1,147 aa, sequence version 2; splice isoform `Asap1b` is 1,091 aa, `PMID:9819391`).
- **PANTHER subfamily**: `PTHR45854:SF2` (1:1 mammalian ortholog of human `ASAP1` `Q9ULH1`).

## 2. Domain Architecture & Native `Q9QWY8` Residue Coordinates
Mouse `Asap1a` (`Q9QWY8`, 1,147 aa) is the primary experimental protein used in most foundational `ASAP1` biochemical, NMR, X-ray, and mutagenesis studies from the Randazzo laboratory (`PMID:9819391`, `PMID:10734117`, `PMID:16431365`, `PMID:17112341`, `PMID:19017632`):
- **N-BAR domain** (`~35–265`): Acidic phospholipid (`PS`)-binding and Arf1-regulated membrane-tubulating dimer (`PMID:16431365`) with conserved F-actin-bundling lysine cluster **`Lys75`, `Lys76`, `Lys79`** (`PMID:31785555`, `PMID:32444496`, `PMID:35143843`), `RAB11FIP3` and rhodopsin `FR`-motif binding (`PMID:22983554`, `Reactome:R-NUL-5623510`), and `ARHGEF2`/`GEF-H1` podosome binding (`PMID:21352810`).
- **Rodent-included BAR–PH linker exon**: Contains Pyk2 phosphorylation target **`Tyr308`** (`PMID:12771146`), producing a **+15 aa offset** across the PH, Arf-GAP, ANK, and Pro-rich domains of `Q9QWY8` relative to canonical human `Q9ULH1` (`1,129 aa`).
- **PH domain** (`~340–441`): Allosteric `PI(4,5)P2`-binding site (`Lys348`, `Arg360`, `His373` in `Q9QWY8`; secondary weaker affinity for `PI(3,4,5)P3`, `PMID:10734117`).
- **C4-type Zn2+-finger Arf-GAP domain** (`~456–572`): Coordinates `Zn2+` via **`Cys469`, `Cys472`, `Cys489`, `Cys492`** and provides the invariant catalytic arginine finger **`Arg497`** (`kcat ~57 s^-1`, `Km ~2.2 uM` on `Arf1-GTP`; `Arg497` mutation collapses `kcat` with minimal effect on `Km`, `PMID:17112341`).
- **Ankyrin repeats** (`~589–714`), **Src/Pyk2 phosphorylation site `Tyr782`** (`PMID:9819391`, `PMID:12771146`, `PMID:17893324`), **tandem `E/DLPPKP` repeats**, and **C-terminal SH3 domain** (`~1083–1143`).
- **In vivo loss-of-function (`PMID:31246957`)**: Gene-trap `Asap1` disruption in mice causes neonatal growth retardation, delayed ossification, and reduced adiposity due to impaired FAK/Src and PI3K/AKT signaling during mesenchymal progenitor osteogenic and adipogenic differentiation.

## 3. Audit of Existing GOA Rows & Source Defects
- **6 SynGO/MGI dendritic-spine & glutamatergic-synapse rows from `PMID:23050017`** (`GO:0043197` IDA, `GO:0061000` IDA, `GO:0098978` IDA & IMP, `GO:0099175` IDA & IMP): Marked **`MARK_AS_OVER_ANNOTATED`**. Full-text inspection of Jain et al. 2012 (`PMID:23050017`, *PLoS One*, *"Arf4 determines dentate gyrus-mediated pattern separation by regulating dendritic spine development"*) confirms that the study's genetic and loss-of-function experiments (`Arf4+/-` mice and `Arf4` shRNA) targeted **`Arf4`**, whereas `Asap1` was used **solely as an ectopically overexpressed `ASAP1-Flag` tool** in DIV5 cultured hippocampal neurons to deplete endogenous `Arf4-GTP` and decrease spine density; endogenous neuronal `Asap1` synaptic localization and `Asap1` knockdown/knockout were never assayed.
- **`GO:0005547` (`phosphatidylinositol-3,4,5-trisphosphate binding`, `IDA`, `PMID:10734117`)**: Kept as `KEEP_AS_NON_CORE` because `PMID:10734117` demonstrated direct binding to `PI(3,4,5)P3` in vitro, but showed that `PI(4,5)P2` (`GO:0005546`, `ACCEPT`) is the primary physiological allosteric activator of `Asap1`.
- **`Asap1-uniprot.txt`**: Shares the propagated `CC -!- SUBUNIT` typo `"RAP11FIP3"` (for `RAB11FIP3`); recorded as `UNIPROT` `WRONG_STATEMENT`.
