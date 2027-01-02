# PANTHER:PTHR14432 Bioinformatics Survey (`AZI2`/`NAP1` and `TBKBP1`/`SINTBAD`)

## Overview & Methodology

`analyze.py` performs a deterministic, 100% non-circular phylogenetic and sequence-motif survey of **`PANTHER:PTHR14432`** (*PROSAPIP2 PROTEIN/5-AZACYTIDINE INDUCED GENE 2*), reading **only** `.cache/panther_release/PANTHER19.0.sqlite` (zero GOA, zero PAINT, zero UniProt flat files, and no access to `PTHR14432-review.yaml`). Per-leaf results for all 38 PANTHER 19.0 tree leaves are written to `survey.tsv`.

## Tree Topology & Subfamily Partition

- **Family root**: `PANTHER:PTN000374256` (`AN0`, `DUPLICATION` prior to `Euteleostomi`), uniting **38 vertebrate leaves** across **20 species** (543 alignment match columns) that partition cleanly into two monophyletic `Euteleostomi` speciation clades with zero orphan leaves:
  1. **`PANTHER:PTHR14432:SF6`** (*5-AZACYTIDINE-INDUCED PROTEIN 2*, `AZI2`/`NAP1`; clade root `PANTHER:PTN002683569` / `AN1`, `SPECIATION` at `Euteleostomi`): **20 leaves across 20 vertebrate species** (`327–406 aa`; human `AZI2` `Q9H6S1` = `392 aa`, mouse `Azi2` `Q9QYP6` = `405 aa`, rat `Azi2` `Q4KMA0` = `404 aa`, zebrafish `azi2` `Q6NZS7` = `327 aa`).
  2. **`PANTHER:PTHR14432:SF2`** (*TANK-BINDING KINASE 1-BINDING PROTEIN 1*, `TBKBP1`/`SINTBAD`; clade root `PANTHER:PTN002683575` / `AN40`, `SPECIATION` at `Euteleostomi`): **18 leaves across 17 vertebrate species** (`567–707 aa`, including the *Xenopus laevis* allotetraploid homeolog pair `tbkbp1.L` `A0A1L8ES15` and `tbkbp1.S` `A0A1L8EKS3` under `PTN009018963` / `AN68`; human `TBKBP1` `A7MCY6` = `615 aa`, mouse `Tbkbp1` `A2A9T0` = `611 aa`, rat `Tbkbp1` `Q6DG50` = `613 aa`, zebrafish `tbkbp1` `AN73` `A0A8M2B2L1` = `632 aa`).

## Family-Wide Conservation of Non-Catalytic Scaffolding Motifs

1. **Absence of protein kinase catalytic motifs (`0/38` leaves)**:
   - None of the 38 leaves in `PANTHER:PTHR14432` contain a canonical protein kinase catalytic-loop `[HY]RD[LI]K..N` signature (`0/38` hits), confirming that all family members are non-catalytic coiled-coil signaling adaptors rather than protein kinases.
2. **N-terminal FIP200-Interacting Region (`FIR`) di-aliphatic motif (`38/38` leaves, `100%`)**:
   - Anchored on human `TBKBP1` (`A7MCY6` `I11`, `L12`) and human `AZI2` (`Q9H6S1` `I11`, `L12`) at 0-based MSA columns `10` and `11`, the N-terminal di-aliphatic motif is conserved across **20/20 `SF6` leaves** (`100%` `I-L`) and **18/18 `SF2` leaves** (`I-L` in 12/18, `I-I` in 3 *Xenopus* leaves, `L-L` in 2 actinopterygian leaves `DANRE` and `LEPOC`, and `V-L` in platypus `K7EEK6`).
3. **Central TBK1/IKKepsilon-Binding Domain (`TBD`) amphipathic four-helix-bundle interface (`38/38` leaves, `100%`)**:
   - Anchored on human `TBKBP1` (`A7MCY6`: `Y298`, `L301`, `L308`, `Q315`, `L319`) and human `AZI2` (`Q9H6S1`: `Y223`, `L226`, `L233`, `Q240`, `L244`; mouse `Azi2` `Q9QYP6`: `Y236`, `L239`, `L246`, `Q253`, `L257`) at 0-based MSA columns `290`, `293`, `300`, `307`, and `311`, the TBK1-CTD binding helix core is intact across **38/38 (`100%`)** family members:
     - `col 290` (`TBKBP1` `Y298` / `AZI2` `Y223`): `Y` in `36/38` leaves and conservative `F` in the two *Xenopus* `SF6` leaves (`A0A1L8FRF3` `F225`, `F6RX86` `F227`).
     - `col 293` (`TBKBP1` `L301` / `AZI2` `L226`): `L` in `37/38` leaves and conservative `V226` in zebrafish `azi2` (`Q6NZS7`).
     - `col 300` (`TBKBP1` `L308` / `AZI2` `L233`): **invariant `L` in `38/38` (`100%`)** leaves.
     - `col 307` (`TBKBP1` `Q315` / `AZI2` `Q240`): **invariant `Q` in `38/38` (`100%`)** leaves.
     - `col 311` (`TBKBP1` `L319` / `AZI2` `L244`): `L` in `35/38` leaves (including `18/18` `SF2` leaves and `17/17` tetrapod `SF6` leaves) and conservative hydrophobic `I243`/`M244`/`V257` in the three ray-finned fish `SF6` leaves (`H2LL74`, `Q6NZS7`, `W5M313`).

## Subfamily Divergence: Proline-Rich Linker and C-Terminal `UBZ1` Zinc Finger

| Subfamily | Clade Root | Leaves | Length Range (aa) | Post-TBD Tail (aa) | Post-TBD Proline Fraction | Intact C2H2 `UBZ1` (`C..C.{15}H...H`) |
| --- | --- | ---: | --- | --- | --- | ---: |
| `PANTHER:PTHR14432:SF6` (`AZI2`/`NAP1`) | `PTN002683569` (`AN1`) | 20 | 327–406 | 83–153 | 0.0743–0.1081 (tetrapods); 0.1687–0.1840 (teleosts/gar) | `0/20` (`0%`) |
| `PANTHER:PTHR14432:SF2` (`TBKBP1`/`SINTBAD`) | `PTN002683575` (`AN40`) | 18 | 567–707 | 259–368 | 0.1168–0.2245 | `17/18` (`94.4%`) |

- **`SF2`-specific C-terminal `UBZ1` zinc finger (`MSA cols 513, 516, 532, 536`)**:
  - Anchored on human `TBKBP1` (`UniProtKB:A7MCY6`: `C586`, `C589`, `H605`, `H609` within `586-CPLCQLGFPVGYPDDALIKHIDSH-609`), **17/18 (`94.4%`)** `PANTHER:PTHR14432:SF2` leaves from ray-finned fishes (`DANRE` `AN73` `C603, C606, H622, H626`; spotted gar `W5N737` `C567, C570, H586, H590`) through amphibians, reptiles, birds, monotremes, and placental mammals (`MOUSE` `A2A9T0` `C582, C585, H601, H605`; `RAT` `Q6DG50` `C584, C587, H603, H607`) retain all four Zn2+-coordinating `C2H2` residues.
  - The sole `SF2` exception (`AN59`, horse `A0A9L0TK39`, `ENSECAG00000016107.4`, `616 aa`) displays an arginine/proline-rich C-terminal frameshift/exon-prediction artifact (`550-GPGVARRLRPRRARAVLAVHQREWRPAPLHTRPRGSGPVASPASLGRALGLLPALPRPFGVTWGLHH-616`), whereas its Laurasiatheria sisters (`BOVIN` `E1BM04`, `FELCA` `A0A337SEY5`, `CANLF` `A0A8I3RYR7`) all carry canonical `CPLCQLGFPVGYPDDALIKHIDSH`.
  - Conversely, **0/20 (`0%`)** `PANTHER:PTHR14432:SF6` (`AZI2`/`NAP1`) proteins possess either the ~280-aa proline-rich C-terminal extension or any `C2H2` zinc-finger motif (`-` at MSA columns `513, 516, 532, 536` and `NONE` on full-sequence scan), confining `UBZ1`-mediated zinc coordination (`GO:0008270`) and any `UBZ1`-dependent ubiquitin recognition strictly to `PANTHER:PTHR14432:SF2`.
