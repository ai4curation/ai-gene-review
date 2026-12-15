# Research & Curation Notes: rat `Atp5mf` (`UniProtKB:D3ZAF6`)

## 1. Gene Identity & Critical F6 Homonym Collision (`PMID:10887193`)
- **RGD symbol**: `Atp5mf` (`RGD:1596067`, UniProt `D3ZAF6`, `ATPK_RAT`, 88 aa; legacy symbol `Atp5j2`, chromosome 12).
- **Direct rat Complex V proteomics (`PMID:17575325`)**: Meyer et al. 2007 (`PMID:17575325`) purified monomeric and dimeric mammalian F1Fo ATP synthase from rat, mouse, human, and bovine mitochondria by digitonin blue-native/clear-native PAGE and MALDI-TOF/ESI-MS/MS, directly identifying rat subunit f (`D3ZAF6`, recorded in `Atp5mf-uniprot.txt` `CC:SUBUNIT` under `PubMed:17575325`).
- **Confirmed `SYMBOL_COLLISION` on `PMID:10887193` (`Atp5mf` vs `Atp5pf`/F6)**:
  - RGD attached `GO:0045259` (`IDA`, `PMID:10887193`, 2008-04-17) to `RGD:1596067` (`Atp5mf`, Fo membrane subunit f).
  - Inspection of Pedersen et al. 2000 (`PMID:10887193`, *"Mitochondrial F(0)F(1) ATP synthase. Subunit regions on the F1 motor shielded by F(0), Functional significance, and evidence for an involvement of the unique F(0) subunit F(6)"*) proves that `PMID:10887193` investigates **coupling factor 6 (`F6`)**, encoded in rat by **`Atp5pf`** (`RGD:621376`, legacy `Atp5j`, `UniProtKB:P21571`), NOT membrane subunit f (`Atp5mf` / `Atp5j2`)!
  - Because rat `Atp5mf` genuinely IS part of `GO:0045259` (proven by `PMID:17575325`), action consistency keeps `GO:0045259` as `ACCEPT` (supported by `PMID:17575325`), while recording a `CONFIRMED` `WRONG_GENE_PRODUCT` `source_defects` (`resource: RGD`, `slot: DB_Object_ID`, `requested_change: REPOINT`, `asserted_value: RGD:1596067`, `corrected_value: RGD:621376`) and marking `PMID:10887193` `correctness: MISCITED` (`relevance: NONE`).

## 2. Sequence & Structural Conservation (`PANTHER:PTHR13080`, `PTHR13080:SF16`)
- Rat `D3ZAF6` (88 aa, 96.6% identical to mouse `P56135`; Ser3 phosphorylation mapped across rat organs in `PMID:22673903`) retains all four anchor functional sites of human `P56134`:
  - `Trp23` (`P56134` `Trp29`, `#fh1_wedge_trp29`),
  - `Arg44` and `Lys48` (`P56134` `Arg50` and `Lys54`, `#fh2_cdl3_arg50` / `#fh2_cdl3_lys54`),
  - `His81` (`P56134` `His87`, `#ims_inlet_his87`), plus transmembrane helix 62–79.
