# PANTHER:PTHR13392 (*ATAXIN 1*) — Intrinsic Sequence, Alignment, and Phylogenetic Analysis

## 1. Data Source & Non-Circularity Statement

All results in `survey.tsv` and this report were computed deterministically by `analyze.py` reading **exclusively** `.cache/panther_release/PANTHER19.0.sqlite` (`PantherRelease` tree topology, HMM-based multiple sequence alignment, and full unaligned protein sequences across `51` leaves in `25` species). Zero GOA, PAINT, or UniProt annotation/comment records were read.

**Reference numbering note (`UniProtKB:P54253`, sequence version 2, `815` aa):** Canonical human `ATXN1` (`P54253`) carries a `29`-residue His-interrupted polyglutamine tract at `aa 197-225` (`12Q-H-1Q-H-14Q`), one residue shorter than the `816`-aa `30Q` (`12Q-HQHQ-14Q`) sequence used in classical SCA1 literature. Consequently, every residue C-terminal to `aa 211` is shifted by `-1` on canonical `P54253` relative to `30Q` literature numbering (`Ile580` -> `Ile579`, `Leu588` -> `Leu587`, `Val591` -> `Val590`, `Ser602` -> `Ser601`, `Leu609` -> `Leu608`, `Phe632` -> `Phe631`, `Leu686` -> `Leu685`, `Lys772` -> `Lys771`, `Ser776` -> `Ser775`).

---

## 2. Tree Topology & Clade Architecture (`51` Leaves)

- **Root `AN0` (`PTN000333489`, event `SPECIATION`, taxon `Bilateria`, `51` leaves)**: Basal bilaterian speciation node splitting `5` single-copy invertebrate outgroup sequences (`PTHR13392:SF13`: chordate amphioxus `BRAFL` `A0A9J7LAW6`, echinoderm `STRPU` `A0A7M7TGS5`, priapulid `PRIPA` `A0A2A6CIU0`, and insects `ANOGA` `A7USH4` and `TRICA` `D6WG46`) from the vertebrate stem.
- **Vertebrate 2R duplication `AN3` (`PTN002667577`, event `DUPLICATION`, taxon `unlabeled`, `46` leaves)**: Splits Euteleostomi `ATXN1L` / `BOAT1` (`PTHR13392:SF6`, `AN4` (`PTN002667583`, event `SPECIATION`, taxon `Euteleostomi`, `20` leaves)) from the Euteleostomi `ATXN1` clade (`AN43` (`PTN002667591`, event `SPECIATION`, taxon `Euteleostomi`, `26` leaves)).
- **Nested actinopterygian duplication `AN77` (`PTN004419743`, event `DUPLICATION`, taxon `unlabeled`, `9` leaves) inside `AN43` (`PTN002667591`)**: Within the `ATXN1` (`SF5`) clade, actinopterygian duplication `AN77` splits canonical actinopterygian `SF5` (`AN85` (`PTN002667594`, event `SPECIATION`, taxon `Neopterygii`, `5` leaves), including zebrafish `atxn1b` `E7F6Z5` and `atxn1a` `Q1L966`) from `PTHR13392:SF14` (`AN78` (`PTN007613696`, event `SPECIATION`, taxon `Neopterygii`, `4` leaves): medaka `A0A3B3HZU1`, zebrafish `A0A8M6Z3B8` and `A0A8N7UW40`, spotted gar `W5M766`). Despite carrying the OBO label `ATAXIN-1-LIKE`, `PTHR13392:SF14` is phylogenetically nested inside `ATXN1` (`PTN002667591`) rather than sister to or nested within `ATXN1L` (`SF6`, `PTN002667583`), and sequence motifs below independently confirm its `ATXN1`-lineage origin.

| Subfamily | Clade Root PTN (`AN`) | Leaves | Length Range (aa) | Conserved NBA Core (`[E/G][C/S/F]LPPKKR[E/D]`) | N-Terminal PolyQ Locus (`>=4` aa) | Intact C-Terminal `[R/P/S]KRR[W/F][S/T][A/D]P[E/D/I]` Motif | Extreme C-Terminal `I[P/S][Q/H][E/Q][V/L]K...IEG[R/H]S[N/S]` Tail |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `PTHR13392:SF5` | `PTN002667591` (`AN43`) | `22` | `781-890` | 22/22 (100.0%) | 5/22 (22.7%) | 22/22 (100.0%) | 18/22 (81.8%) |
| `PTHR13392:SF14` | `PTN007613696` (`AN78`) | `4` | `448-680` | 3/4 (75.0%) | 0/4 (0.0%) | 4/4 (100.0%) | 0/4 (0.0%) |
| `PTHR13392:SF6` | `PTN002667583` (`AN4`) | `20` | `622-815` | 20/20 (100.0%) | 0/20 (0.0%) | 0/20 (0.0%) | 18/20 (90.0%) |
| `PTHR13392:SF13` | `PTN000333489` (`AN0`) | `5` | `450-974` | 1/5 (20.0%) | 0/5 (0.0%) | 2/5 (40.0%) | 0/5 (0.0%) |

---

## 3. Domain & Motif Evolution Across All `51` Leaves

### 3.1 N-Terminal Boat-Associating (`NBA`) Self-/Hetero-Association Core (`Glu10-Glu18` on `P54253`)
- Across all `51` leaves, `46/51 (90.2%)` carry the conserved N-terminal `[E/G][C/S/F]LPPKKR[E/D]` motif (`aa 10-18` on both human `ATXN1` `P54253` and human `ATXN1L` `P0C7T5`), including `22/22 (100.0%)` of `SF5`, `20/20 (100.0%)` of `SF6`, `3/4 (75.0%)` of `SF14` (absent only in N-terminally truncated `448`-aa `DANRE` `A0A8M6Z3B8`), and `1/5 (20.0%)` of `SF13` (present in cephalochordate `BRAFL` `A0A9J7LAW6` at `aa 132-140`, `ECLPPKKRE`, establishing chordate origin prior to the vertebrate `ATXN1`/`ATXN1L` duplication).
- Position `18` (`col 17`) cleanly differentiates the two vertebrate sister clades: `Glu` (`[E/G][C/S]LPPKKRE`) is fixed in `22/22 (100.0%)` of `SF5`, `3/3` full-length `SF14` members (`A0A3B3HZU1`, `A0A8N7UW40`, `W5M766`), and `BRAFL` `A0A9J7LAW6`, whereas `Asp` (`E[C/F/S]LPPKKRD`) is fixed in `20/20 (100.0%)` of `SF6` (`Asp18` in `P0C7T5`, `P0C7T6`, and `E7FB74`).

### 3.2 Polymorphic N-Terminal Polyglutamine (`polyQ`) Locus (`MSA cols 174..180`, `aa 197-225` on `P54253`)
- In the PANTHER HMM alignment, the human `ATXN1` polyQ repeat (`aa 197-225`, `12Q-H-1Q-H-14Q`) resides in the low-complexity linker between `Gln189` (`col 174`, `SLSQTPGHKAE`) and `Pro231` (`col 180`, `HLSRAPGL`).
- **`PTHR13392:SF5` (`22` leaves)**: Only `5/22 (22.7%)` `SF5` proteins carry an expanded polyQ tract (`>=8` residues; also matching `5/22 (22.7%)` with `>=4` residues) at this homologous locus: the `4` catarrhine primates (`HUMAN` `P54253` `12Q-H-1Q-H-14Q` [`29` aa, `197-225`], `PANTR` `H2RCB0` `10Q-H-1Q-H-10Q` [`23` aa, `197-219`], `GORGO` `G3QNH4` `12Q-H-8Q` [`21` aa, `197-217`], `MACMU` `A0A5F7ZE11` `12Q` [`12` aa, `197-208`]) and carnivore `CANLF` `A0A8I3S8P0` (`8Q` [`8` aa, `198-205`]). Another `4/22 (18.2%)` `SF5` members carry only a short `2Q`-`3Q` motif at this locus — `HORSE` `A0A5F5PJ64` (`3Q`, `198-200`), `MOUSE` `Atxn1` (`P54254`, `2Q` at `Gln199-Gln200` preceded by `PPP`), `RAT` `Atxn1` (`Q63540`, `2Q` at `Gln199-Gln200` preceded by `PPP`), and `FELCA` `M3WEU9` (`2Q`, `197-198`). The remaining `13/22 (59.1%)` `SF5` members lack even a di-glutamine (`<2Q`) at this locus — including ungulates `BOVIN` `E1BDF7` and `PIG` `F1RUJ3` (which replace polyQ with an `8P` octaproline run `PPPPPPPPQHL`), marsupial `MONDO` `F7BE53`, monotreme `ORNAN` `A0A6I8NNW7` (which lacks N-terminal-locus polyQ but carries a separate `12Q` run downstream at `aa 281-292`), sauropsids `CHICK` `A0A8V0Y890` and `ANOCA` `G1KCC2`, amphibians `XENLA` `A0A1L8FSD1`/`A0A8J1KY62`, and all `5/5` actinopterygian `SF5` members (`ORYLA` `H2LWB1` and `H2MCK6`, `DANRE` `atxn1a` `Q1L966` and `atxn1b` `E7F6Z5`, and `LEPOC` `W5M4V9`).
- **`PTHR13392:SF6` (`20` leaves) and `PTHR13392:SF14` (`4` leaves)**: `0/20 (0.0%)` `SF6` proteins and `0/4 (0.0%)` `SF14` proteins carry a polyQ tract (`>=4` residues) at the N-terminal `ATXN1` locus (`20/20` `SF6` and `4/4` `SF14` lack an N-terminal polyQ expansion; two teleost `SF6` sequences, `DANRE` `E7FB74` `aa 419-423` and `ORYLA` `A0A3B3HIU4` `aa 650-654`, contain a short `5Q` run elsewhere in disordered linkers).
- **`PTHR13392:SF13` (`5` leaves)**: `0/5 (0.0%)` carry a polyQ tract (`>=4` residues) at the vertebrate `col 174..180` locus (`2/5`, `BRAFL` `A0A9J7LAW6` and `STRPU` `A0A7M7TGS5`, have a `2Q` dipeptide), although mosquito `ANOGA` `A7USH4` independently evolved low-complexity polyQ stretches (`maxQ=26` at `aa 241-266`) in lineage-specific disordered regions.

### 3.3 Central `AXH` OB-Fold Domain & Crystallographic `CIC`-Binding Pocket (`Ser562-Gly693` on `P54253`)
- All `51/51 (100.0%)` family members retain the central `AXH` domain (`aa 562-693` on `P54253`, `aa 457-588` on `P0C7T5`, `aa 538-669` on `P54254`, `aa 455-586` on `P0C7T6`, `aa 518-649` on `Q1L966`, `aa 554-685` on `E7F6Z5`, `aa 483-615` on `E7FB74`).
- **Primary `CIC`-binding hydrophobic pocket (`Val590`, `Ser601`, `Leu685` on `P54253`; `Val591`, `Ser602`, `Leu686` in `30Q` literature)**:
  - `Val590` (`col 523`): `Val` in `50/51 (98.0%)` leaves (`22/22` `SF5`, `4/4` `SF14`, `20/20` `SF6`, `4/5` `SF13`; conservative `Ile` in `TRICA` `D6WG46`).
  - `Ser601` (`col 534`): `Ser` in `22/22 (100.0%)` `SF5`, `20/20 (100.0%)` `SF6`, `3/4 (75.0%)` `SF14` (`Cys` in `DANRE` `A0A8M6Z3B8`), and `2/5` `SF13` (`STRPU` `A0A7M7TGS5` and `TRICA` `D6WG46`; `Met`/`Cys`/`Thr` in the remaining `3` `SF13` leaves).
  - `Leu685` (`col 618`): `Leu` in `22/22 (100.0%)` `SF5`, `4/4 (100.0%)` `SF14`, `5/5 (100.0%)` `SF13`, and `1/20` `SF6` (`LEPOC` `W5MA31`), with conservative branched aliphatic `Ile` (`17/20`, including `Ile580` in human `P0C7T5` and `Ile578` in mouse `P0C7T6`) or `Val` (`1/20`, `Val607` in zebrafish `E7FB74`) in `18/20` `SF6` leaves (only C-terminally divergent `ANOCA` `H9GQA1` has `Pro`). Thus `50/51 (98.0%)` leaves preserve a bulky branched hydrophobic residue (`Leu`/`Ile`/`Val`) at `col 618` and simultaneously retain `Val`/`Ile` at `col 523`.
  - Deep core and `2:2` heterotetramerization contacts: `Phe651` (`col 584`), `Trp657` (`col 590`), and `Leu671` (`col 604`) are strictly invariant (`51/51`, `100.0%`) across the entire family; `Leu587` (`col 520`, `L588D` heterotetramerization site) is `Leu` in `49/51 (96.1%)` leaves (`22/22` `SF5`, `4/4` `SF14`, `20/20` `SF6`, `3/5` `SF13`); `Ile579` (`col 512`) is `Ile`/`Leu`/`Val` in `49/51 (96.1%)` leaves (`Ile` in `22/22` `SF5` and `20/20` `SF6`, `Leu` in `4/4` `SF14`).

| Site (`30Q` Lit) | `P54253` Pos | MSA Col | All `51` Leaves | `SF5` (`n=22`) | `SF14` (`n=4`) | `SF6` (`n=20`) | `SF13` (`n=5`) | Structural / Mutagenesis Role |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| `Ile579` (lit `Ile580`) | `579` | `512` | `I`:43, `L`:5, `V`:1, `K`:1, `M`:1 | `I`:22 | `L`:4 | `I`:20 | `V`:1, `I`:1, `K`:1, `M`:1, `L`:1 | AXH beta1 CIC parallel beta-sheet & 2:2 core |
| `Ile580` (lit `Ile581`) | `580` | `513` | `I`:50, `V`:1 | `I`:22 | `I`:3, `V`:1 | `I`:20 | `I`:5 | AXH beta1 CIC parallel beta-sheet & Leu40 pocket |
| `Leu587` (lit `Leu588`) | `587` | `520` | `L`:49, `K`:2 | `L`:22 | `L`:4 | `L`:20 | `L`:3, `K`:2 | AXH 2:2 heterotetramer core (L588D disrupts 2:2) |
| `Val590` (lit `Val591`) | `590` | `523` | `V`:50, `I`:1 | `V`:22 | `V`:4 | `V`:20 | `V`:4, `I`:1 | AXH alpha1 primary CIC pocket (V591A+S602D/L686E) |
| `Ser601` (lit `Ser602`) | `601` | `534` | `S`:47, `C`:2, `M`:1, `T`:1 | `S`:22 | `S`:3, `C`:1 | `S`:20 | `S`:2, `M`:1, `C`:1, `T`:1 | AXH alpha1 primary CIC groove (V591A+S602D) |
| `Leu608` (lit `Leu609`) | `608` | `541` | `L`:45, `F`:3, `H`:1, `M`:1, `V`:1 | `L`:22 | `F`:3, `L`:1 | `L`:20 | `L`:2, `H`:1, `M`:1, `V`:1 | AXH beta3 CIC Trp37 groove |
| `Phe631` (lit `Phe632`) | `631` | `564` | `F`:45, `V`:3, `L`:2, `-`:1 | `F`:22 | `V`:3, `L`:1 | `F`:20 | `F`:3, `-`:1, `L`:1 | AXH secondary patch contacting CIC aa 21-24 |
| `Val644` (lit `Val645`) | `644` | `577` | `V`:46, `S`:2, `A`:1, `C`:1, `T`:1 | `V`:22 | `V`:4 | `V`:20 | `S`:2, `A`:1, `C`:1, `T`:1 | AXH secondary patch contacting CIC aa 21-24 |
| `Phe651` (lit `Phe652`) | `651` | `584` | `F`:51 | `F`:22 | `F`:4 | `F`:20 | `F`:5 | AXH beta6 deep core pocket for CIC Leu40 |
| `Trp657` (lit `Trp658`) | `657` | `590` | `W`:51 | `W`:22 | `W`:4 | `W`:20 | `W`:5 | AXH beta7 deep core pocket for CIC Leu40 |
| `Leu671` (lit `Leu672`) | `671` | `604` | `L`:51 | `L`:22 | `L`:4 | `L`:20 | `L`:5 | AXH beta8 deep core pocket for CIC Leu40 |
| `Leu685` (lit `Leu686`) | `685` | `618` | `L`:32, `I`:17, `P`:1, `V`:1 | `L`:22 | `L`:4 | `I`:17, `P`:1, `V`:1, `L`:1 | `L`:5 | AXH beta9 primary CIC pocket (V591A/S602D+L686E) |
| `Lys771` (lit `Lys772`) | `771` | `706` | `K`:26, `Q`:16, `-`:5, `V`:3, `D`:1 | `K`:22 | `-`:3, `K`:1 | `Q`:16, `V`:3, `-`:1 | `K`:3, `D`:1, `-`:1 | C-terminal NLS essential basic residue (K772T) |
| `Ser775` (lit `Ser776`) | `775` | `710` | `S`:32, `P`:11, `-`:5, `T`:1, `A`:1, `D`:1 | `S`:22 | `-`:3, `S`:1 | `P`:11, `S`:7, `T`:1, `-`:1 | `S`:2, `A`:1, `D`:1, `-`:1 | C-terminal 14-3-3/RBM17 phospho-acceptor (S776A) |

### 3.4 C-Terminal Bipartite NLS (`Lys771`) & Akt/PKA `14-3-3`/`RBM17` Phospho-Motif (`Ser775`) vs `SF6` Divergence
- **Strict conservation across `SF5` (`22/22`) and `SF14` (`4/4`), plus basal chordate/deuterostome outgroups (`2/5` `SF13`)**:
  - Every `SF5` member (`22/22`, `100.0%`) carries the invariant `9`-residue motif `RKRRWSAPE` (`Arg770-Lys771-Arg772-Arg773-Trp774-Ser775-Ala776-Pro777-Glu778` on `P54253`; `Lys747`/`Ser751` on mouse `P54254`; `Lys737`/`Ser741` on zebrafish `atxn1a` `Q1L966`; `Lys784`/`Ser788` on zebrafish `atxn1b` `E7F6Z5`).
  - Crucially, scanning full unaligned C-termini reveals that **`4/4 (100.0%)` of `SF14` also retain this `ATXN1`-type NLS + phospho-acceptor motif**, even though `3/4` `SF14` leaves leave it in an unaligned lowercase insertion outside MSA columns `705-713`: medaka `A0A3B3HZU1` has aligned `RKRRWSAPD` (`aa 648-656`), zebrafish `A0A8N7UW40` has unaligned `RKRRWSAPE` (`aa 517-525`), spotted gar `W5M766` has unaligned `RKRRWSAPE` (`aa 551-559`), and zebrafish `A0A8M6Z3B8` has unaligned `RKRRFTAPE` (`aa 428-436`). Conversely, `0/4 (0.0%)` `SF14` leaves retain the conserved extreme C-terminal `I[P/S]QEVK...IEGRSN` tail (`18/22 (81.8%)` of `SF5` and `18/20 (90.0%)` of `SF6` retain it, absent in `SF5`/`SF6` only where Ensembl/TrEMBL models use alternative C-terminal exons), defining `SF14` as an actinopterygian `ATXN1`-derived paralog clade that lost the extreme C-terminal tail rather than an `ATXN1L` (`SF6`) ortholog.
  - Basal deuterostome `SF13` members amphioxus `BRAFL` `A0A9J7LAW6` (`RKRRWSAPE`, `aa 933-941`, `Lys934`/`Ser938`) and sea urchin `STRPU` `A0A7M7TGS5` (`PKRRWSDPI`, `aa 877-885`, `Lys878`/`Ser882`) already possess both the basic cluster and `Trp-Ser` phospho-site, demonstrating that `RKRRWSAPE` predates the vertebrate `ATXN1`/`ATXN1L` duplication and was **secondarily eroded in `SF6` (`ATXN1L`)**.
- **Stepwise erosion of `Lys771` (NLS) and `Ser775` (phospho-site) in `PTHR13392:SF6` (`ATXN1L`, `20` leaves)**:
  - **Complete loss of `Lys771` (`col 706`) across `SF6`**: `0/20 (0.0%)` `SF6` proteins retain a basic `Lys` or `Arg` at `col 706` (`16/20` carry `Gln`, including `Gln645` in human `P0C7T5`, `Gln643` in mouse `P0C7T6`, and `Gln715` in zebrafish `E7FB74`; `3/20` *Xenopus* sequences carry `Val`; `1/20` `ANOCA` `H9GQA1` is gapped). This accounts for the predominantly cytoplasmic localization of overexpressed `ATXN1L`/`atxn1l` when `ATXN1` levels are limiting and its `ATXN1`-dependent nuclear co-import.
  - **Actinopterygian/amphibian retention vs amniote loss of `Ser775` (`col 710`) within `SF6`**: All `3` actinopterygian `SF6` proteins (`DANRE` `E7FB74` `Ser719` in `SQRRWSAPG`, `ORYLA` `A0A3B3HIU4` `Ser769` in `SQRRWSSPG`, `LEPOC` `W5MA31` `Ser637` in `AQRRWSAPG`) retain the `R-X-R-X-X-S` kinase consensus (`[S/A]QRRWS[A/S]PG`), and `3` *Xenopus* `SF6` proteins (`B1WBC1`, `A0A1L8GKS0`, `A0A6I8PQD3`) plus `BOVIN` `G3N319` (`AQACWSAPS`, lacking upstream `Arg`) have `Ser` (`7/20`, `35.0%`). By contrast, `11/20 (55.0%)` `SF6` leaves — including human `ATXN1L` (`P0C7T5`, `Pro649` in `AQACWPAPS`), mouse `Atxn1l` (`P0C7T6`, `Pro647` in `AQACWPAPS`), and rat `Atxn1l` (`D3ZBC4`, `Pro639` in `AQACWPAPS`) — substitute `Ser` -> `Pro` (`CHICK` `R4GIP3` has `Thr650` in `SQHSWTAPG`; `ANOCA` `H9GQA1` is gapped), eliminating both the `14-3-3` phosphoserine motif and `RBM17` phospho-dependent binding in mammalian `ATXN1L`.

---

## 4. Exact Coordinates on Key Family Members

| UniProtKB | Taxon & Gene | Subfamily | Length | NBA Core (`pos`) | PolyQ Locus (`range`) | `AXH` Span | `Val590` / `Ser601` / `Leu685` Eq. | `Lys771` / `Ser775` Eq. (`C-term motif`) |
| :--- | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| `P54253` | HUMAN ATXN1 | `PTHR13392:SF5` | `815` | `ECLPPKKRE` (10) | `12Q-H-1Q-H-14Q` (197-225) | `562-693` | `V590` / `S601` / `L685` | `K771` / `S775` (`RKRRWSAPE` (770)) |
| `P54254` | MOUSE Atxn1 | `PTHR13392:SF5` | `791` | `ECLPPKKRE` (10) | `2Q` (199-200) | `538-669` | `V566` / `S577` / `L661` | `K747` / `S751` (`RKRRWSAPE` (746)) |
| `Q63540` | RAT Atxn1 | `PTHR13392:SF5` | `789` | `ECLPPKKRE` (10) | `2Q` (199-200) | `536-667` | `V564` / `S575` / `L659` | `K745` / `S749` (`RKRRWSAPE` (744)) |
| `Q1L966` | DANRE atxn1a | `PTHR13392:SF5` | `781` | `ECLPPKKRE` (10) | `0Q` (n/a) | `518-649` | `V546` / `S557` / `L641` | `K737` / `S741` (`RKRRWSAPE` (736)) |
| `E7F6Z5` | DANRE atxn1b | `PTHR13392:SF5` | `827` | `ECLPPKKRE` (10) | `0Q` (n/a) | `554-685` | `V582` / `S593` / `L677` | `K784` / `S788` (`RKRRWSAPE` (783)) |
| `A0A3B3HZU1` | ORYLA SF14 | `PTHR13392:SF14` | `680` | `ECLPPKKRE` (10) | `0Q` (n/a) | `449-580` | `V477` / `S488` / `L572` | `K649` / `S653` (`RKRRWSAPD` (648)) |
| `A0A8N7UW40` | DANRE zmp:0000000926 (SF14) | `PTHR13392:SF14` | `546` | `ECLPPKKRE` (10) | `0Q` (n/a) | `356-487` | `V384` / `S395` / `L479` | `-` / `-` (`RKRRWSAPE` (517)) |
| `A0A8M6Z3B8` | DANRE LOC101886356 (SF14) | `PTHR13392:SF14` | `448` | `---------` (n/a) | `unmapped` (n/a) | `263-394` | `V291` / `C302` / `L386` | `-` / `-` (`RKRRFTAPE` (428)) |
| `P0C7T5` | HUMAN ATXN1L | `PTHR13392:SF6` | `689` | `ECLPPKKRD` (10) | `0Q` (n/a) | `457-588` | `V485` / `S496` / `I580` | `Q645` / `P649` (MSA `AQACWPAPS`) |
| `P0C7T6` | MOUSE Atxn1l | `PTHR13392:SF6` | `687` | `ECLPPKKRD` (10) | `0Q` (n/a) | `455-586` | `V483` / `S494` / `I578` | `Q643` / `P647` (MSA `AQACWPAPS`) |
| `D3ZBC4` | RAT Atxn1l | `PTHR13392:SF6` | `679` | `ECLPPKKRD` (10) | `0Q` (n/a) | `447-578` | `V475` / `S486` / `I570` | `Q635` / `P639` (MSA `AQACWPAPS`) |
| `E7FB74` | DANRE atxn1l | `PTHR13392:SF6` | `765` | `ECLPPKKRD` (10) | `0Q` (n/a) | `483-615` | `V511` / `S522` / `V607` | `Q715` / `S719` (MSA `SQRRWSAPG`) |
| `A0A9J7LAW6` | BRAFL SF13 | `PTHR13392:SF13` | `974` | `ECLPPKKRE` (132) | `2Q` (315-316) | `548-681` | `V576` / `M587` / `L673` | `K934` / `S938` (`RKRRWSAPE` (933)) |
| `A0A7M7TGS5` | STRPU SF13 | `PTHR13392:SF13` | `925` | `PSPPPVVKQ` (n/a) | `2Q` (212-213) | `636-772` | `V664` / `S675` / `L759` | `K878` / `S882` (`PKRRWSDPI` (877)) |
| `A7USH4` | ANOGA SF13 | `PTHR13392:SF13` | `933` | `PSGPPYPRH` (n/a) | `0Q` (n/a) | `619-761` | `V647` / `T658` / `L753` | `K884` / `D888` (MSA `SKRRPDSQR`) |
