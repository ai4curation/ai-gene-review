# Non-Circular Sequence & Structural-Motif Survey of `PANTHER:PTHR11693`

## 1. Scope & Non-Circular Methodology

`analyze.py` evaluates **418 unique proteins** across `PANTHER:PTHR11693` (*ATP SYNTHASE GAMMA CHAIN*) using strictly non-circular sequence, phylogenetic-tree, and alignment inputs (`PANTHER19.0.sqlite`, `PTHR11693-entries.csv`, and `.cache/uniprot_seq`; zero GOA or PAINT annotation inputs read):

- **299 PANTHER 19.0 phylogenetic tree leaves** across **131 species** and **12 subfamilies** (`347` alignment columns), anchored on human mitochondrial `ATP5F1C` (`UniProtKB:P36542`, `298 aa`, `SV=1`), *Arabidopsis thaliana* chloroplastic `ATPC1` (`UniProtKB:Q01908`, `373 aa`, `SV=1`), and *Escherichia coli* plasma-membrane `atpG` (`UniProtKB:P0ABA6`, `287 aa`, `SV=1`).
- **119 additional reviewed UniProtKB/Swiss-Prot entries** in `PTHR11693-entries.csv` outside the 299-leaf reference proteome tree (`112` in `PTHR11693:SF22`, `7` in `PTHR11693:SF41`).

All reported positions and motif strings in `survey.tsv` and below are 1-based native ungapped coordinates (`Met1`-inclusive).

---

## 2. Subfamily-Level Architecture & Motif Conservation (299 PANTHER 19.0 Tree Leaves)

Four conserved structural hallmarks of authentic F1/CF1 rotary central-stalk gamma subunits plus the Viridiplantae plastid CD-loop dithiol regulatory switch were quantified across all 12 PANTHER 19.0 subfamilies:

1. **N-terminal coiled-coil DELSEED collar (`collar`)**: `Lys43/Arg` and `Thr45/Ser` (`NIQKITK`, `40-46` in `P36542`), contacting the catalytic `alpha3beta3` DELSEED collar.
2. **Central Rossmann-like alpha/beta core (`rossmann`)**: `[DE][RK]GxG` (`DRGLCG`, `99-104` in `P36542`).
3. **C-terminal coiled-coil catch-loop triad (`catch`)**: `[RK]x[RK]Q` (`Arg277`, `Arg279`, `Gln280` in `NRTRQAVITKELIEIISGA`, `276-294` in `P36542`), forming salt-bridge/hydrogen-bond contacts with the catalytic beta-subunit catch loop.
4. **C-terminal central-bearing tip (`bearing`)**: `[EDQ].{6}[GAS]` (`Glu286` and `Gly293` in `P36542`), penetrating the upper hydrophobic sleeve of the `alpha3beta3` hexamer.
5. **Plastid CD-loop regulatory dithiol (`dithiol`)**: `C.{5}C` motif within the ~40-residue chloroplastic CD-loop insertion (`EICDINGTC`, `247-255` in *Arabidopsis* `ATPC1` `Q01908`; `Cys249-Cys255` = mature `Cys199-Cys205`).

| Subfamily | Official PANTHER Label | Leaves | Length (range, med) | MSA Cols | N-Ext (med) | N-Collar | Rossmann | C-Catch | C-Bearing | CD-Loop `C.{5}C` |
| --- | --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `PANTHER:PTHR11693:SF22` | ATP SYNTHASE SUBUNIT GAMMA, MITOCHONDRIAL | 163 | 134–506 (301) | 27–292 | 24 | 138/163 | 139/163 | 150/163 | 153/163 | 0/163 |
| `PANTHER:PTHR11693:SF28` | MYB-LIKE DOMAIN-CONTAINING PROTEIN | 43 | 223–1751 (1249) | 24–319 | 142 | 1/43 | 0/43 | 1/43 | 0/43 | 0/43 |
| `PANTHER:PTHR11693:SF29` | ATP SYNTHASE GAMMA CHAIN, CHLOROPLASTIC-LIKE | 6 | 349–377 (367) | 142–338 | 37 | 5/6 | 4/6 | 6/6 | 5/6 | 0/6 |
| `PANTHER:PTHR11693:SF31` | ATP SYNTHASE SUBUNIT GAMMA, MITOCHONDRIAL | 3 | 298–298 (298) | 274–274 | 24 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 |
| `PANTHER:PTHR11693:SF32` | ATP SYNTHASE SUBUNIT GAMMA | 2 | 299–311 (305) | 235–245 | 18 | 2/2 | 2/2 | 0/2 | 0/2 | 0/2 |
| `PANTHER:PTHR11693:SF33` | F0F1 ATP SYNTHASE SUBUNIT GAMMA | 5 | 342–416 (377) | 295–340 | 48 | 5/5 | 5/5 | 4/5 | 5/5 | 1/5 |
| `PANTHER:PTHR11693:SF36` | ATP SYNTHASE GAMMA CHAIN 2, CHLOROPLASTIC | 6 | 376–386 (380) | 315–340 | 52 | 5/6 | 6/6 | 6/6 | 6/6 | 4/6 |
| `PANTHER:PTHR11693:SF39` | ATP SYNTHASE SUBUNIT GAMMA | 4 | 325–325 (325) | 277–286 | 42 | 4/4 | 4/4 | 4/4 | 4/4 | 0/4 |
| `PANTHER:PTHR11693:SF41` | ATP SYNTHASE GAMMA CHAIN, CHLOROPLASTIC | 50 | 244–1896 (373) | 232–341 | 49 | 48/50 | 50/50 | 50/50 | 49/50 | 41/50 |
| `PANTHER:PTHR11693:SF42` | ATP SYNTHASE GAMMA CHAIN 1, CHLOROPLASTIC | 12 | 372–639 (374) | 312–341 | 48 | 11/12 | 11/12 | 11/12 | 11/12 | 9/12 |
| `PANTHER:PTHR11693:SF43` | AUTOPHAGY-RELATED PROTEIN | 3 | 374–504 (375) | 322–336 | 49 | 3/3 | 3/3 | 3/3 | 2/3 | 3/3 |
| `PANTHER:PTHR11693:SF44` | ATP SYNTHASE SUBUNIT GAMMA | 2 | 257–261 (259) | 218–229 | 39 | 2/2 | 2/2 | 0/2 | 0/2 | 0/2 |

Across the **119 non-tree reviewed Swiss-Prot entries** in `PTHR11693-entries.csv` (`112` bacterial/mitochondrial `SF22`, `7` cyanobacterial/plastid `SF41`), `106/119` conserve the Rossmann `[DE][RK]GxG` core, `110/119` conserve the C-terminal `[RK]x[RK]Q` catch-loop triad, and `117/119` conserve the C-terminal `[EDQ].{6}[GAS]` central-bearing tip (`0/119` carry the eukaryotic plastid `C.{5}C` dithiol).

---

## 3. Clade & Compartment Partitioning Inside Polyphyletic Subfamilies

Combining the PANTHER 19.0 phylogeny with N-terminal presequence properties (`nterm_ext` before the *E. coli* `Met1` alignment column, net `Arg+Lys - Asp-Glu` charge, and `Ser+Thr` hydroxyl fraction in the N-terminal targeting window) cleanly resolves the three cellular compartments and four non-canonical/degenerate lineages merged inside `PTHR11693`:

| Clade Partition | PANTHER Clade Node | Leaves | Med Len | Med N-Ext | Med Net Charge | Med `S+T` Frac | Rossmann | C-Catch | C-Bearing | CD-Loop `C.{5}C` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SF22_Eubacteria_atpG` | `PANTHER:PTN008524255` | 34 | 289 | 1 | +7.0 | 0.156 | 24/34 | 30/34 | 32/34 | 0/34 |
| `SF22_Methanosarcina_HGT` | `PANTHER:PTN000190457` | 1 | 298 | 3 | +1.0 | 0.244 | 0/1 | 1/1 | 1/1 | 0/1 |
| `SF22_Unikont_mito` | `PANTHER:PTN000190383` (excl. `SF31`/`SF32`) | 52 | 297 | 24 | +7.0 | 0.156 | 48/52 | 49/52 | 51/52 | 0/52 |
| `SF31_Unikont_mito` | `PANTHER:PTN002618726` | 3 | 298 | 24 | +7.0 | 0.156 | 3/3 | 3/3 | 3/3 | 0/3 |
| `SF22_Trypanosomatidae_mito` | `PANTHER:PTN000914686` | 2 | 304 | 3 | +9.0 | 0.111 | 0/2 | 2/2 | 0/2 | 0/2 |
| `SF22_Bikont_mito` | `PANTHER:PTN008327502` (excl. `SF39`/`SF44`) | 74 | 324 | 42 | +3.5 | 0.165 | 67/74 | 68/74 | 69/74 | 0/74 |
| `SF39_Bikont_mito` | `PANTHER:PTN007527526` | 4 | 325 | 42 | +3.0 | 0.156 | 4/4 | 4/4 | 4/4 | 0/4 |
| `SF41_Cyanobacteria_atpG` | `PANTHER:PTN002269587` | 2 | 314 | 2 | +9.0 | 0.089 | 2/2 | 2/2 | 2/2 | 0/2 |
| `SF41_Plastid_CF1` | `PANTHER:PTN008327485` (non-Cyano `SF41`) | 48 | 373 | 49 | +2.0 | 0.358 | 48/48 | 48/48 | 47/48 | 41/48 |
| `SF42_Plastid_CF1` | `PANTHER:PTN008524242` (excl. `SF43`) | 12 | 374 | 48 | +2.0 | 0.367 | 11/12 | 11/12 | 11/12 | 9/12 |
| `SF43_Plastid_CF1` | `PANTHER:PTN007527582` | 3 | 375 | 49 | +2.0 | 0.388 | 3/3 | 3/3 | 2/3 | 3/3 |
| `SF36_Plastid_CF1` | `PANTHER:PTN008977877` | 6 | 380 | 52 | +3.5 | 0.314 | 6/6 | 6/6 | 6/6 | 4/6 |
| `SF29_Plastid_CF1` | `PANTHER:PTN004290719` | 6 | 367 | 37 | +2.5 | 0.189 | 4/6 | 6/6 | 5/6 | 0/6 |
| `SF33_Plastid_CF1` | `PANTHER:PTN007527572` | 5 | 377 | 48 | +5.0 | 0.212 | 5/5 | 4/5 | 5/5 | 1/5 |
| `SF28_Embryophyta_Myb_GON4L` | `PANTHER:PTN008524238` | 43 | 1249 | 142 | -20.0 | 0.189 | 0/43 | 1/43 | 0/43 | 0/43 |
| `SF32_Homininae_retrocopy` | `PANTHER:PTN004290549` | 2 | 305 | 18 | +5.0 | 0.155 | 2/2 | 0/2 | 0/2 | 0/2 |
| `SF44_Bikont_mito` | `PANTHER:PTN008524228` | 2 | 259 | 39 | +3.5 | 0.200 | 2/2 | 0/2 | 0/2 | 0/2 |

### Key Structural & Functional Boundaries

1. **Compartment divergence inside `SF22` and `SF41`**:
   - **Prokaryotic leaderless `atpG`**: Both `SF22_Eubacteria_atpG` (`PTN008524255`, `34` leaves; median extension `1 aa`, e.g., *E. coli* `P0ABA6` `287 aa`) and `SF41_Cyanobacteria_atpG` (`PTN002269587`, `2` leaves: *Synechocystis* `P17253` and *Gloeobacter* `Q7NDC0`, `314 aa`, median extension `2 aa`, `0/2` CD-loop dithiol) lack organellar transit peptides and assemble at bacterial plasma/thylakoid membranes.
   - **Mitochondrial F1 gamma (`SF31`, eukaryotic `SF22`, `SF39`)**: Carry basic amphipathic matrix-targeting presequences (`24 aa` median extension with `+7.0` median net positive charge and low `0.156` `Ser+Thr` content in Unikonts; `42 aa` in Bikonts) and universally lack the plastid CD-loop dithiol (`0/133` across `SF31`, `SF22_Unikont_mito`, `SF22_Bikont_mito`, and `SF39`).
   - **Chloroplastic/plastid CF1 gamma (`SF42`, `SF41_Plastid_CF1`, `SF43`, `SF36`, `SF29`, `SF33`)**: Carry `37–52 aa` hydroxylated stromal transit peptides (`Ser+Thr` fraction `0.314–0.388` in canonical `SF41_Plastid_CF1`, `SF42`, `SF43`, and `SF36` vs `0.156` in Unikont mitochondrial gamma).
2. **Evolution of the chloroplastic CD-loop dithiol switch (`ATPC1` vs `ATPC2`-like clades)**:
   - Canonical photosynthetic Viridiplantae `CF1` gamma clades (`SF41_Plastid_CF1` `41/48`, `SF42` `9/12`, `SF43` `3/3`) conserve the `C.{5}C` regulatory dithiol inside the 57-residue CD-loop span (`EICDINGTC` at `247–255` in *Arabidopsis* `ATPC1` `Q01908`, with neutral `Thr/Val/Asn/Ile` at position `254` immediately preceding `Cys255`).
   - Angiosperm secondary plastid `ATPC2`-like paralogs either functionally remodel the local electrostatic environment around a retained dithiol or lose one or both cysteines to remain active in the dark or in non-photosynthetic root plastids: `SF36` retains `C.{5}C` in `4/6` leaves (*Arabidopsis* `ATPC2` `Q01909` `ESCDVKGEC` at `258–266` retains `Cys260`/`Cys266` while substituting `Thr254 -> Glu265` immediately before the second Cys to render the enzyme dark-active/redox-insensitive, whereas *Spinacia* `A0A9R0HXP2` and *Eucalyptus* `A0A059BMA6` lose a Cys), Solanaceae `SF29` loses the dithiol in `6/6` leaves (`0/6`), and eurosid `SF33` loses it in `4/5` leaves (`1/5`).
3. **Non-homologous, pseudogenic, chimeric, and truncated clades requiring PAINT pruning**:
   - **`PANTHER:PTHR11693:SF28` (`PTN008524238`, 43 Embryophyta leaves; median `1,249 aa`, net N-terminal charge `-20.0`)**: Spurious co-clustered nuclear Myb-like / GON-4-like transcriptional regulators (`0/43` Rossmann `[DE][RK]GxG`, `0/43` C-terminal bearing, `0/43` CD-loop dithiol; e.g., *Amborella* `W1PHG6` `1,672 aa`, *Setaria* `K3XUV3` `1,218 aa`, *Sorghum* `C5XAM6` `1,229 aa`).
   - **`PANTHER:PTHR11693:SF32` (`PTN004290549`, 2 Homininae leaves: chimpanzee `A0A2I3RML4` `311 aa`, gorilla `A0A2I2Z8F4` `299 aa`)**: Processed-pseudogene / frameshifted retrocopy predictions carrying `Arg277 -> Cys` (`259:C` and `247:C`, `0/2` catch-loop) and replacing the entire C-terminal central-bearing alpha-helix (`Glu286–Ala298`) with a divergent Cys-rich hydrophobic tail (`DSGLMKIKFHPQTRGKEGKFSQLILFLACCCLCQKKVFLHCFNY`, `0/2` bearing).
   - **`PANTHER:PTHR11693:SF43` (`PTN007527582`, 3 *Brassica* leaves)**: Nested inside `SF42`; `A0A078DQX4` (`374 aa`) and `M4EL44` (`375 aa`) are intact chloroplastic `ATPC1` orthologs (`2/3` bearing), whereas *Brassica rapa* `M4DPR2` (`504 aa`) is a chimeric gene-model fusion replacing the C-terminal bearing tip (`Glu361–Val373`) with an `ATG8` ubiquitin-like domain (`0/1` bearing), explaining PANTHER's misleading `AUTOPHAGY-RELATED PROTEIN` subfamily label.
   - **`PANTHER:PTHR11693:SF44` (`PTN008524228`, 2 angiosperm leaves: `W1PH90` `261 aa`, `A0A078HLL7` `257 aa`)**: C-terminally truncated mitochondrial gamma predictions missing the entire C-terminal catch-loop and central-bearing helix (`0/2` catch, `0/2` bearing).

---

## 4. Exact Coordinates Across the 6 Reviewed Target Proteins & Controls

| Protein | Species | Subfamily (Tree / UniProt) | Length (SV) | N-Collar (`K43/T45`) | Rossmann (`99-104`) | CD-Loop Span / Motif | C-Catch (`R277/R279/Q280`) | C-Bearing (`E286/G293`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `UniProtKB:P36542` (`ATP5F1C`) | *Homo sapiens* | `SF31` / `SF22` | 298 (1) | `43:K`, `45:T` | `99-104: DRGLCG` | `21 aa` (none) | `277:R`, `279:R`, `280:Q` | `286:E`, `293:G` |
| `UniProtKB:Q91VR2` (`Atp5f1c`) | *Mus musculus* | `SF22` / `SF22` | 298 (1) | `43:K`, `45:T` | `99-104: DRGLCG` | `21 aa` (none) | `277:R`, `279:R`, `280:Q` | `286:E`, `293:G` |
| `UniProtKB:O01666` (`ATPsyngamma`) | *Drosophila melanogaster* | `SF22` / `SF22` | 297 (2) | `44:K`, `46:T` | `101-106: DRGLCG` | `21 aa` (none) | `276:R`, `278:R`, `279:Q` | `285:E`, `292:G` |
| `UniProtKB:P38077` (`ATP3`) | *Saccharomyces cerevisiae* | `SF22` / `SF22` | 311 (1) | `51:K`, `53:T` | `113-118: DKGLCG` | `22 aa` (none) | `290:R`, `292:R`, `293:Q` | `299:E`, `306:G` |
| `UniProtKB:Q01908` (`ATPC1`) | *Arabidopsis thaliana* | `SF42` / `SF42` | 373 (1) | `68:K`, `70:T` | `135-140: DRGLCG` | `57 aa` (`247-255: EICDINGTC`) | `352:R`, `354:R`, `355:Q` | `361:E`, `368:G` |
| `UniProtKB:P0ABA6` (`atpG`) | *Escherichia coli* K-12 | `SF22` / `SF22` | 287 (1) | `19:K`, `21:T` | `84-89: DRGLCG` | `25 aa` (none; `206:Y`, `208:Y`) | `267:K`, `269:R`, `270:Q` | `276:E`, `283:G` |
| `UniProtKB:Q01909` (`ATPC2`) | *Arabidopsis thaliana* | `SF36` | 386 (1) | `78:K`, `80:T` | `145-150: DKGLCG` | `57 aa` (`258-266: ESCDVKGEC`) | `363:R`, `365:R`, `366:Q` | `372:E`, `379:G` |
| `UniProtKB:P17253` (`atpG`) | *Synechocystis* sp. PCC 6803 | `SF41` | 314 (1) | `19:K`, `21:T` | `86-91: DRGLCG` | `52 aa` (none; `APDDE`) | `294:K`, `296:R`, `297:Q` | `303:E`, `310:G` |
| `UniProtKB:A0A2I3RML4` | *Pan troglodytes* | `SF32` | 311 (1) | `43:K`, `45:T` | `81-86: DRGLCG` | `21 aa` (none) | `259:C`, `261:R`, `262:Q` | `-` (frameshifted) |
| `UniProtKB:W1PHG6` | *Amborella trichopoda* | `SF28` | 1672 (1) | `242:D`, `244:E` | `366-371: NHG.HG` | `0 aa` (unaligned) | `805:R`, `-`, `-` | `1007:E`, `-` |
