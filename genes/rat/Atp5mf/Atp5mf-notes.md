# Research & Curation Notes: rat `Atp5mf` (`UniProtKB:D3ZAF6`)

## 1. Gene Identity & Reference-Level Check on `PMID:10887193`
- **RGD symbol**: `Atp5mf` (`RGD:1596067`, UniProt `D3ZAF6`, `ATPK_RAT`, 88 aa; legacy symbol `Atp5j2`, chromosome 12).
- **Direct rat Complex V proteomics (`PMID:17575325`)**: Meyer et al. 2007 (`PMID:17575325`) purified monomeric and dimeric mammalian F1Fo ATP synthase from rat, mouse, human, and bovine mitochondria by digitonin blue-native/clear-native PAGE and MALDI-TOF/ESI-MS/MS, directly identifying rat subunit f (`D3ZAF6`, recorded in `Atp5mf-uniprot.txt` `CC:SUBUNIT` under `PubMed:17575325`).
- **QuickGO reference-level check on `PMID:10887193` (`Ko et al. 2000`)**:
  - RGD attached `GO:0045259` (`IDA`, `PMID:10887193`, 2008-04-17) to `RGD:1596067` (`Atp5mf`, Fo membrane subunit f). Only the abstract of `PMID:10887193` is cached locally (`full_text_available: false`).
  - Querying QuickGO by `reference=PMID:10887193` returns **14 RGD `IDA` rows across all 12 nuclear-encoded rat F1Fo ATP synthase subunits** (`Atp5f1a`, `Atp5f1b`, `Atp5f1c`, `Atp5f1d`, `Atp5f1e`, `Atp5pb`, `Atp5pd`, `Atp5pf` `P21571`, `Atp5po`, `Atp5me`, `Atp5mf` `D3ZAF6`, and `Atp5mg`), confirming that RGD intentionally annotated the full nuclear subunit inventory from the N-terminal sequence and mass-spectral characterization of rat liver mitochondrial `F(0)F(1)` in `PMID:10887193` rather than confusing `Atp5mf` with `Atp5pf` (`F6`). `GO:0045259` (`IDA`, `PMID:10887193`) is therefore `ACCEPT` without a `source_defects` entry, with `correctness: UNVERIFIED` recorded in `reference_review` because only the abstract of `PMID:10887193` is cached locally.

## 2. Sequence & Structural Conservation (`PANTHER:PTHR13080`, `PTHR13080:SF16`)
- Rat `D3ZAF6` (88 aa, 96.6% identical to mouse `P56135`; Ser3 phosphorylation mapped across rat organs in `PMID:22673903`) retains all four anchor functional sites of human `P56134`:
  - `Trp23` (`P56134` `Trp29`, `#fh1_wedge_trp29`),
  - `Arg44` and `Lys48` (`P56134` `Arg50` and `Lys54`, `#fh2_cdl3_arg50` / `#fh2_cdl3_lys54`),
  - `His81` (`P56134` `His87`, `#ims_inlet_his87`), plus transmembrane helix 62–79.
