# Non-Circular Sequence and Motif Survey of PANTHER Family `PTHR28540` (BAD)

## 1. Scope and Non-Circularity

- **Inputs read**: `.cache/panther_release/PANTHER19.0.sqlite` (TreeGrafter Newick tree,
  match-state alignment, and full-length PANTHER 19.0 protein sequences),
  `interpro/panther/PTHR28540/PTHR28540-entries.csv` (Swiss-Prot entry identifiers), and
  `.cache/uniprot_seq/` (raw UniProtKB sequence strings to check release-vs-live sequence
  drift). Zero GOA, PAINT, QuickGO, or UniProt functional text annotations were read.
- **Family structure**: `PTHR28540` contains **18 leaves across 16 vertebrate
  (Euteleostomi) species**, all assigned to the single subfamily `PTHR28540:SF1`
  (*BCL2-ASSOCIATED AGONIST OF CELL DEATH*; root speciation node `PANTHER:PTN002822469`
  at `Euteleostomi`, splitting into `Tetrapoda` `PTN009108801` [15 leaves] and
  `Teleostei` `PTN002004004` [3 leaves, including the *Danio rerio* `bada` / `badb`
  duplication pair]).

## 2. Human vs. Murine Numbering Offset & Release-vs-Live Sequence Concordance

- **Critical N-terminal extension offset**: Human `BAD` (`UniProtKB:Q92934`, **168 aa**,
  sequence version 3) and canine `BAD` (`UniProtKB:Q45KI9`, **167 aa**) initiate at
  `MFQIPEFEPS...` (`Q92934` Met1 aligns to mouse `Q61337` Met38 / rat `O35147` Met39).
  Mouse `Bad` (`UniProtKB:Q61337`, **204 aa**) and rat `Bad` (`UniProtKB:O35147`,
  **205 aa**) carry an upstream 37–38 aa N-terminal extension (`MGTPKQPSLAPAHALGLRKSDPGIRSLGSDAGGRRWRP...`),
  shifting every homologous residue by **+37 aa in mouse** and **+38 aa in rat**, whereas
  zebrafish `badb` (`UniProtKB:Q4V925`, **147 aa**) and `bada` (`UniProtKB:A0A8M2B8K5`,
  **145 aa**) have shorter disordered N-termini (**-15 aa** for `badb` and **-12 aa** for
  `bada` relative to human `Q92934` across the Ser99-BH3 core):
  - Distal 14-3-3 site: **Human `Ser75`** = **Mouse `Ser112`** = **Rat `Ser113`** = **Dog `Ser74`** = **Opossum `Ser106`** (`RPRLISYP`; diverged in non-therian vertebrates).
  - Proximal 14-3-3 / Akt site: **Human `Ser99`** = **Mouse `Ser136`** = **Rat `Ser137`** = **Dog `Ser99`** = **Zebrafish `badb` `Ser84`** = **Zebrafish `bada` `Ser87`**.
  - Core BH3 Leu (h2): **Human `Leu114`** = **Mouse `Leu151`** = **Rat `Leu152`** = **Dog `Leu114`** = **Zebrafish `badb` `Leu99`** = **Zebrafish `bada` `Leu102`**.
  - BH3 phospho-switch Ser: **Human `Ser118`** = **Mouse `Ser155`** = **Rat `Ser156`** = **Dog `Ser118`** = **Zebrafish `badb` `Ser103`** = **Zebrafish `bada` `Ser106`**.
  - BH3 salt-bridge Asp: **Human `Asp119`** = **Mouse `Asp156`** = **Rat `Asp157`** = **Dog `Asp119`** = **Zebrafish `badb` `Asp104`** = **Zebrafish `bada` `Asp107`**.
- **PANTHER 19.0 vs. current UniProtKB sequence concordance**:
  - **14 of 18** leaves (including 5 of our 6 curated target proteins: `Q92934`, `Q61337`, `O35147`, `Q45KI9`, `Q4V925`) are 100% identical in sequence and length between PANTHER 19.0 and live UniProtKB.
  - **`DANRE bada` (`UniProtKB:A0A8M2B8K5`, 145 aa)** has a single conservative substitution (`V72M`) in UniProt sequence version 2 (2026-01-28) relative to PANTHER 19.0 sequence version 1, located in the disordered linker upstream of `Ser87`; `Ser87` (`RGRSQSAP`) and the entire BH3 helix (`98-109` `YGRQLRRMSDEF`: `Leu102`, `Ser106`, `Asp107`, `Phe109`) are 100% unchanged.
  - **`BOVIN` (`F1MUT9`) and `PIG` (`A0A287AEF3`)** have updated Ensembl isoform lengths in live UniProtKB (153 aa vs 168 aa, and 168 aa vs 211 aa, respectively), while **`FELCA` (`A0A337SAW2`, 273 aa in PANTHER 19.0)** is now deleted/inactive in live UniProtKB following Ensembl gene-model retirement.

## 3. Summary of Functional Motif Conservation

- **BH3 amphipathic helix & BH3 phospho-switch (`Q92934` `Y110..F121`, core `L114-R115-R116-M117-S118-D119-E120-F121`)**: **18/18 (100%) intact** across all 18 Euteleostomi members. Remarkably, the 8-residue core octapeptide **`LRRMSDEF`** (`Leu114`–`Phe121` in human `Q92934`) is **18/18 (100%) strictly invariant** across bony fishes, amphibians, monotremes, marsupials, and placental mammals.
- **Proximal 14-3-3 / survival-kinase site (`Q92934` `Ser99` in `RGRSRS99AP`)**: **18/18 (100%) retained** as an `R-[G/S/P]-R-S-x-S-A-P` phospho-acceptor motif (`Ser99`, `Ala100`, `Pro101`, and the `-5` and `-3` arginines are 18/18 invariant).
- **Distal 14-3-3 site (`Q92934` `Ser75` in `RSRHSS75YP`)**: **10/18 strictly canonical (`R-x-R-x-x-S-[Y/F]-P`)**, conserved across **Theria** (9/10 Eutheria plus marsupial *Monodelphis domestica* `A0A5F8GA49` `106:S` `RPRLISYP`, with bovine `F1MUT9` carrying `75:S` `RSRHSSYR`). In non-therian vertebrates—monotreme *Ornithorhynchus anatinus* (`A0A6I8NVP2` `82:S` `RAKEPSGR`), amphibians (*Xenopus* `RLRTESAS` / `RLRIESAT`), and teleosts (*Oryzias* `RTRLNSES`, *Danio* `bada` `QVYTVSRW`, *Danio* `badb` `RQRNLSMN`)—the canonical `+1` aromatic / `+2` proline mode-I 14-3-3 clamp is absent across the entire N-terminus, demonstrating that the proximal `Ser99` (`Ser84`/`Ser87` in *Danio*) + `Ser118` (`Ser103`/`Ser106` in *Danio*) pair represents the ancestral Euteleostomi phospho-regulatory module while the distal `Ser75`/`Ser112` site was elaborated in Theria.
- **Absence of C-terminal transmembrane tail anchor**: **18/18 (100%) lack a hydrophobic TM segment** (maximum 19-aa Kyte-Doolittle hydropathy across the C-terminal 35 aa ranges from `-0.947` to `+0.411`, and full-protein max 19-aa window is `+0.442`, far below the `+1.600` single-pass TM threshold), confirming that every `PTHR28540` member is a soluble, non-tail-anchored BH3-only sensitizer.

## 4. Per-Member Motif Table

| Leaf | Org | Acc | Symbol | Len | Cov | Ident | Ser75 equiv (win) | Ser99 equiv (win) | BH3 (`Y110..F121` equiv) | C-term KD19 |
|---|---|---|---|---:|---:|---:|---|---|---|---:|
| `AN9` | `HUMAN` | `Q92934` | `BAD` | 168 | 1.00 | 1.00 | `75:S` (`RSRHSSYP`, CONSERVED_1433) | `99:S` (`RGRSRSAP`) | `110-121` `YGRELRRMSDEF` | -0.72 |
| `AN10` | `PANTR` | `A0A2I3TX80` | `-` | 168 | 1.00 | 1.00 | `75:S` (`RSRHSSYP`, CONSERVED_1433) | `99:S` (`RGRSRSAP`) | `110-121` `YGRELRRMSDEF` | -0.72 |
| `AN11` | `GORGO` | `G3R974` | `-` | 168 | 1.00 | 1.00 | `75:S` (`RSRHSSYP`, CONSERVED_1433) | `99:S` (`RGRSRSAP`) | `110-121` `YGRELRRMSDEF` | -0.72 |
| `AN12` | `MACMU` | `A0A1D5QBW1` | `-` | 167 | 1.00 | 0.97 | `75:S` (`RSRHSSYP`, CONSERVED_1433) | `99:S` (`RGRSRSAP`) | `110-121` `YGRELRRMSDEF` | -0.72 |
| `AN14` | `MOUSE` | `Q61337` | `Bad` | 204 | 0.97 | 0.82 | `112:S` (`RSRHSSYP`, CONSERVED_1433) | `136:S` (`RGRSRSAP`) | `147-158` `YGRELRRMSDEF` | -0.45 |
| `AN15` | `RAT` | `O35147` | `Bad` | 205 | 0.97 | 0.82 | `113:S` (`RSRHSSYP`, CONSERVED_1433) | `137:S` (`RGRSRSAP`) | `148-159` `YGRELRRMSDEF` | -0.47 |
| `AN18` | `BOVIN` | `F1MUT9` | `-` | 168 | 1.00 | 0.81 | `75:S` (`RSRHSSYR`, PHOSPHO_DIVERGENT_FLANK) | `100:S` (`RGRSRSAP`) | `111-122` `YGRELRRMSDEF` | -0.55 |
| `AN19` | `PIG` | `A0A287AEF3` | `-` | 211 | 0.99 | 0.80 | `117:S` (`RSRHSSYP`, CONSERVED_1433) | `142:S` (`RGRSLSAP`) | `153-164` `YGRELRRMSDEF` | -0.95 |
| `AN21` | `FELCA` | `A0A337SAW2` | `-` | 273 | 1.00 | 0.86 | `180:S` (`RSRHSSYP`, CONSERVED_1433) | `205:S` (`RGRSRSAP`) | `216-227` `YGRELRRMSDEF` | -0.74 |
| `AN22` | `CANLF` | `Q45KI9` | `-` | 167 | 0.99 | 0.83 | `74:S` (`RSRHSSFP`, CONSERVED_1433) | `99:S` (`RGRSSSAP`) | `110-121` `YGRELRRMSDEF` | -0.67 |
| `AN23` | `MONDO` | `A0A5F8GA49` | `-` | 212 | 0.92 | 0.62 | `106:S` (`RPRLISYP`, CONSERVED_1433) | `144:S` (`RSRSSSAP`) | `155-166` `YGSELRRMSDEF` | -0.67 |
| `AN24` | `ORNAN` | `A0A6I8NVP2` | `-` | 169 | 0.94 | 0.57 | `82:S` (`RAKEPSGR`, PHOSPHO_DIVERGENT_FLANK) | `106:S` (`RGRSHSAP`) | `117-128` `YGRELRRMSDEF` | -0.47 |
| `AN27` | `XENLA` | `A0A1L8GJQ1` | `-` | 151 | 0.90 | 0.41 | `60:S` (`RLRTESAS`, PHOSPHO_DIVERGENT_FLANK) | `82:S` (`RSRSRSAP`) | `92-103` `YGRELRRMSDEF` | 0.41 |
| `AN28` | `XENLA` | `A0A8J1KH49` | `-` | 200 | 0.90 | 0.40 | `109:S` (`RLRIESAT`, PHOSPHO_DIVERGENT_FLANK) | `131:S` (`RSRSRSAP`) | `141-152` `YGRELRRMSDEF` | 0.34 |
| `AN29` | `XENTR` | `A0A803JZA9` | `-` | 151 | 0.90 | 0.40 | `60:S` (`RLRTESAS`, PHOSPHO_DIVERGENT_FLANK) | `82:S` (`RSRSRSAP`) | `92-103` `YGRELRRMSDEF` | 0.24 |
| `AN31` | `ORYLA` | `A0A3B3HDU2` | `-` | 164 | 0.92 | 0.34 | `58:S` (`RTRLNSES`, PHOSPHO_DIVERGENT_FLANK) | `92:S` (`RGRSKSAP`) | `103-114` `YGQQLRRMSDEF` | -0.42 |
| `AN33` | `DANRE` | `A0A8M2B8K5` | `-` | 145 | 0.83 | 0.31 | `59:S` (`QVYTVSRW`, PHOSPHO_DIVERGENT_FLANK) | `87:S` (`RGRSQSAP`) | `98-109` `YGRQLRRMSDEF` | -0.93 |
| `AN34` | `DANRE` | `Q4V925` | `-` | 147 | 0.88 | 0.43 | `56:S` (`RQRNLSMN`, PHOSPHO_DIVERGENT_FLANK) | `84:S` (`RPRSRSAP`) | `95-106` `YGQQLRRMSDEF` | -0.08 |
