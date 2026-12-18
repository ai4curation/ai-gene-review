# Research & Curation Notes: mouse `Atp5mf` (`UniProtKB:P56135`)

## 1. Gene Identity & Nomenclature
- **MGI symbol**: `Atp5mf` (`MGI:1927558`, UniProt `P56135`, `ATPK_MOUSE`, 88 aa; legacy symbol `Atp5j2`).
- **Nomenclature disambiguation**: Mouse `Atp5mf` (`Atp5j2`, chromosome 5) encodes mitochondrial F1Fo ATP synthase **Fo membrane subunit f**, distinct from `Atp5pf` (`Atp5j`, coupling factor 6 / F6 of the peripheral stalk).

## 2. Sequence & Structural Conservation (`PANTHER:PTHR13080`, `PTHR13080:SF16`)
- Mouse `P56135` (88 aa, mature chain 2–88 after Met1 removal; transmembrane helix 62–79) aligns 1:1 across the conserved core of human `ATP5MF` (`P56134`, 94 aa, which carries an additional 6-aa N-terminal `GECPAP` insertion corresponding to human splice region 5–10).
- Retains all four family-level functional sites anchored on `P56134`:
  - `Trp23` (`P56134` `Trp29`, `PANTHER:PTHR13080#fh1_wedge_trp29`): matrix `fH1` aromatic wedge residue.
  - `Arg44` and `Lys48` (`P56134` `Arg50` and `Lys54`, `PANTHER:PTHR13080#fh2_cdl3_arg50` / `#fh2_cdl3_lys54`): `fH2` cardiolipin `CDL3`-coordinating basic pair sealing the Fo `a`-subunit interface [PMID:32900941].
  - `His81` (`P56134` `His87`, `PANTHER:PTHR13080#ims_inlet_his87`): IMS C-terminal polar residue (`-K80-H81-E82-R83-R84-R85-K86-Y87-H88`).
- Matrix `Lys16` is an established mitochondrial lysine acetylation site profiled in mouse liver mitochondria (`PMID:23576753`).

## 3. Experimental Mouse Evidence & GOA Audit
- **Direct mouse inner-membrane & mitochondrial proteomics**:
  - Da Cruz et al. 2003 (`PMID:12865426`) purified mouse liver mitochondrial inner membranes using organic-acid membrane-protein extraction and 2D-LC-MS/MS, directly identifying `Atp5mf` in `GO:0005743` (`mitochondrial inner membrane`).
  - Mootha et al. 2003 (`PMID:14651853`) and Pagliarini et al. 2008 (`PMID:18614015`, MitoCarta across 14 mouse tissues) independently establish mitochondrial localization (`GO:0005739`).
  - Qiu et al. 2022 (`PMID:36346745`) imaged `ATP5J2-pHluorin` merged with MitoTracker Red on the mitochondrial inner membrane in mouse MLO-Y4 osteocytes.
- **Spurious `GO:0031965` (`nuclear membrane`) `ISO` row (`REMOVE` + `source_defects`)**:
  - `GO_Central` transferred `GO:0031965` (`nuclear membrane`) via `ISO` (`GO_REF:0000119`) from `UniProtKB:P56134`. Current `P56134` GOA no longer carries `GO:0031965` (a stale high-throughput fractionation contaminant artifact; Complex V subunits are abundant inner-mitochondrial-membrane contaminants in nuclear-envelope preparations). Marked `REMOVE` with `propagation_review` (`root_cause: SOURCE_STALE_OR_MISSING`) and `WRONG_TERM` `source_defects` (`resource: GO_CENTRAL`, `requested_change: DELETE_ROW`).
