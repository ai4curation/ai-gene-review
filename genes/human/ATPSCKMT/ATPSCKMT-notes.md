# Curation Notes: human ATPSCKMT (UniProtKB:Q6P4H8)

## Identity & Family Placement
- **HGNC Symbol**: `ATPSCKMT` (aliases: `FAM173B`, `JS-2`; `HGNC:27029`; `UniProtKB:Q6P4H8`, sequence version 2, 233 aa).
- **PANTHER 19.0 Subfamily**: `PANTHER:PTHR13610:SF8` (*ATP SYNTHASE SUBUNIT C LYSINE N-METHYLTRANSFERASE*), clade `PANTHER:PTN002670746` (`Euteleostomi`), leaf `PTN002491913`.
- **Isoforms**: Canonical `Q6P4H8-1` (233 aa) retains the complete seven-beta-strand (`7BS`) fold; `Q6P4H8-2` (`VSP_044724`, missing aa 149–165) deletes the entire `β4` substrate-pocket strand (`157-VVIFGVP-163`, including `Gly161`).

## Key Experimental Evidence
1. **Direct Substrate & Complex V Function (`PMID:30530489`, Małecki et al. 2019 *JBC*)**:
   - Mature human Fo subunit c (`ATP5MC1`, `ATP5MC2`, `ATP5MC3`, which encode identical mature polypeptides) is exclusively trimethylated at matrix-facing `Lys-43` in wild-type HAP1 and HeLa cells, unmethylated in `ATPSCKMT` (`FAM173B`) knockout cells, and restored to full trimethylation by wild-type `ATPSCKMT` (or *C. elegans* `Y39A1A.21`) but not by Motif Post-I mutant `E117A`.
   - Recombinant `Δ55-ATPSCKMT` (but not `E117A`) directly methylates unmethylated endogenous `ATPSc` in `ATPSCKMT`-KO mitoplast extracts in vitro in the presence of `[3H]-SAM`.
   - Residues 56–90 (`preMT` cassette, `Pfam:PF27912` `ATPSCKMT_N`) act as an autonomous, non-cleavable mitochondrial targeting sequence retained alongside the N-terminal transmembrane helix (aa 38–58) in mature mitoplast-membrane-associated `ATPSCKMT`.
   - Loss of `ATPSCKMT` causes accumulation of low-molecular-weight `ATPSc` assembly intermediates, ~50% reduction in OxPhos ATP generation, and >50% reduction in basal and ATP-synthesis-linked respiration, all rescued by wild-type—but not `E117A`—`ATPSCKMT`.
2. **Crista Localization & Sensory-Neuron Chronic Pain Phenotype (`PMID:29444090`, Willemen et al. 2018 *PLoS Biol*; `PMID:37944527`, Willemen et al. 2023 *Cell Rep Med*)**:
   - Immunogold EM localizes `ATPSCKMT` predominantly to mitochondrial cristae (`GO:0030061`).
   - Recombinant `ATPSCKMT` methylates poly-L-lysine (not poly-L-arginine or histones) in vitro; Motif I `D94A` and Motif Post-I `E117A` abolish activity.
   - HSV-mediated sensory-neuron expression of wild-type human `ATPSCKMT`—but not `D94A` or `E117A`—hyperpolarizes mitochondria, elevates mitochondrial superoxide/ROS, activates spinal cord microglia/macrophages, and converts transient inflammatory hyperalgesia into persistent pain. Per the participation test, `GO:1904058` (`positive regulation of sensory perception of pain`) is `KEEP_AS_NON_CORE` because `ATPSCKMT` acts enzymatically in sensory-neuron mitochondria rather than participating directly in nociceptive signal transduction.
3. **Lack of Transforming Activity (`PMID:16328025`) & High-Throughput Studies (`PMID:32296183`, `PMID:34800366`)**:
   - `JS-2` (`ATPSCKMT`) overexpression lacks transforming capacity in NIH 3T3 cells (no foci formation or soft-agar colony growth; `PMID:16328025`).
   - MitoCoP confirms endogenous mitochondrial residence (`PMID:34800366`, `ACCEPT` on `GO:0005739`).
   - HuRI Y2H hit with nuclear homeobox protein `MEOX2` (`Q6FHY5`, `PMID:32296183`) is `REMOVE` on bare `GO:0005515`.

## Provider Audit (`ATPSCKMT-deep-research-affinage.md`)
- Narrative and dated findings accurately synthesize `PMID:30530489`, `PMID:29444090`, `PMID:37944527`, and `PMID:16328025` without paralog swap (`ANTKMT` vs `ATPSCKMT`).
- Logged `MISSING_STATEMENT` defect on `AFFINAGE` `slot: mechanism_profile.partners` because `partners` is `*(none)*` despite `ATP5MC1`/`ATP5MC2`/`ATP5MC3` being the established direct substrates.
