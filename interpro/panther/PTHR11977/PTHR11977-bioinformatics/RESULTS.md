# Intrinsic Phylogenetic, Domain-Architecture, and Ca2+/Headpiece Residue Survey of PANTHER Family PTHR11977

## 1. Scope and Non-Circular Methodology

`analyze.py` inspects `PANTHER:PTHR11977` (*VILLIN / Gelsolin / Scinderin / Advillin / Flightless-I / Supervillin* actin-remodeling superfamily) directly from the local PANTHER 19.0 SQLite release (`.cache/panther_release/PANTHER19.0.sqlite`), without reading GOA annotations, PAINT files, or curated gene reviews. Across **518 leaves** and **830 multiple-sequence alignment (MSA) columns** rooted at `PTN002633351` (`AN0`, `Eukaryota`), every member was profiled for:

1. **Modular domain occupancy** across the six canonical ~100–120-residue gelsolin-like repeats (`G1`–`G6`, mapped from full-length human gelsolin `UniProtKB:P06396` `53..163`, `179..286`, `300..398`, `444..552`, `562..661`, `678..768` to 0-based MSA spans `47..152`, `168..287`, `301..399`, `454..559`, `567..670`, `684..774`), the C-terminal ~60-residue villin headpiece (`VHP`, mapped from human villin-1 `UniProtKB:P09327` `768..827` to MSA span `789..827`), and N-/C-terminal non-gelsolin extensions (anchored at the conserved G1 core beta-strand at `P06396` `Asn84`, MSA col `72`, and G6 end col `774`).
2. **1-based residue conservation across all 16 canonical Ca2+-coordinating positions of human gelsolin (`P06396`, 782 aa; secreted plasma isoform `P06396-1` carries signal peptide `1..27`, so mature plasma/cytoplasmic numbering equals `pos - 27`)**:
   - **G1**: type-II `Asp93` (mature `Asp66`, col `81`), `Glu124` (mature `Glu97`, col `113`), and type-I actin-interface `Asp136` (mature `Asp109`, col `125`).
   - **G2**: type-II / familial amyloidosis of Finnish type (FAF) latch `Asp214` (mature `Asp187`, col `205`), `Glu236` (mature `Glu209`, col `227`), and `Asp286` (mature `Asp259`, col `287`).
   - **G3**: type-II `Asp330` (mature `Asp303`, col `333`) and `Glu354` (mature `Glu327`, col `355`).
   - **G4**: type-II `Asp472` (mature `Asp445`, col `482`), `Glu502` (mature `Glu475`, col `512`), and type-I actin-interface `Asp514` (mature `Asp487`, col `524`).
   - **G5**: type-II `Asp592` (mature `Asp565`, col `597`) and `Glu614` (mature `Glu587`, col `619`).
   - **G6**: type-II C-terminal latch partner `Asp696` (mature `Asp669`, col `701`), `Asp697` (mature `Asp670`, col `702`), and `Glu719` (mature `Glu692`, col `724`).
3. **Villin headpiece (`VHP` / `SVHP`) actin-binding versus autoinhibitory substitutions** anchored on human villin-1 (`P09327`): surface basic F-actin-binding residue `Lys789` (col `807`, corresponding to headpiece `Lys38`) and core aromatic/WLK motif residue `Trp815` (col `827`, corresponding to headpiece `Trp64`).

---

## 2. Family-Wide Modular Architecture Distribution (518 Leaves)

Across all 518 eukaryotic leaves in `survey.tsv`, modular architectures partition cleanly along major duplication and speciation nodes:

- **`6G+VHP` (276 leaves, 53.3%)**: Ancestral eukaryotic six-repeat core plus C-terminal villin headpiece, retained across vertebrate villin-1 (`SF35`), advillin (`SF33`), villin-like (`SF30`), insect Quail (`SF57`), basal metazoans, *Dictyostelium* protovillin (`SF31`), and angiosperm Group I/II/III villins (`PTN000240365`).
- **`6G` lacking VHP (83 leaves, 16.0%)**: Six-repeat core without a C-terminal headpiece, characteristic of vertebrate gelsolin (`SF29`), scinderin/adseverin (`SF78`/`SF27`/`SF135`), ecdysozoan gelsolins (`SF123`), and sporadic headpiece-truncated plant/amoebal models.
- **`3G` N-terminal half-gelsolins lacking G4–G6 and VHP (54 leaves, 10.4%)**: Independently evolved or basal three-domain architectures, notably the basal unikont severin/fragmin clade (`PTN008531886`, `20/21` leaves `3G`, including *Dictyostelium* `sevA` `P10733`) and the vertebrate macrophage-capping protein `CAPG` clade (`PTN008334357`, `21/21` leaves `3G`, including human `CAPG` `P40121`).
- **`LRR+6G` Flightless-I architecture (36 leaves, 6.9%)**: `36/36` leaves of the metazoan-choanoflagellate Flightless-I clade (`PTN000944520`, human `FLII` `Q13045`, *Drosophila* `fliI` `Q24020`, *C. elegans* `fli-1` `P34268`) pair an N-terminal ~400-residue 16-leucine-rich-repeat (LRR) module (`pre_g1_ext_len` ~`514–525` aa to the G1 core beta-strand) with a 6-G-domain C-terminal core lacking VHP.
- **`N_EXT+DEG_6G+SVHP` / `DEG_6G+SVHP_FRAGMENT` Supervillin architecture (40 leaves, 7.7%)**: The eumetazoan supervillin clade (`PTN000944458`, human `SVIL` `O95425` 2214 aa, `SF45` plus teleost paralogs `SF86`/`SF87`/`SF119`/`SF136`) combines a large ~830–1140-aa N-terminal myosin II / F-actin / membrane-binding extension (`28` full-length models; `12` N-terminally incomplete proteome models) with degenerate C-terminal gelsolin repeats and a divergent supervillin headpiece (`SVHP`).
- **4-domain and multi-domain fusion variants (29 leaves, 5.6%)**: Includes ecdysozoan 4-domain gelsolin-like proteins (`4G`, e.g., *C. elegans* `gsnl-1` `Q21253`), opisthokont `DUF4045` fusions (`PTN008987603`, `SF133`, 6 leaves), and *Dictyostelium* villidin/kinase fusions (`PTN000944588`, e.g., `Q8WQ85` `SF125`, `Q551I6` `SF38`).

Notably, PANTHER 19.0 reuses subfamily ID `PTHR11977:SF51` (`PROTEIN FLIGHTLESS-1 HOMOLOG`, 119 leaves total, MRCA `PTN002633351`) paraphyletically across four unrelated branches: the true metazoan-choanoflagellate `LRR+6G` Flightless-I clade (`PTN000944520`, 36 leaves), 60 angiosperm Group II `6G+VHP` villins inside `PTN000240369` (including *Arabidopsis* `VLN2` `O81644`), 9 amoebal leaves, and 2 fungal/basal leaves.

---

## 3. Clade-by-Clade Ca2+ Site and Headpiece Conservation

| Clade Node | Lineage / Subfamilies | Leaves | Dominant Architecture | G1 Ca2+ 3/3 | G2 Ca2+ 3/3 | G4 Ca2+ 3/3 | G6 Ca2+ 3/3 | Mean Acidic Ca2+ Sites (of 16) |
|---|---|---:|---|---:|---:|---:|---:|---:|
| `PTN002633431` | Vertebrate `GSN` (`SF29`) | 27 | `6G` (26/27) | 26/27 | 26/27 | 27/27 | 27/27 | 15.7 |
| `PTN002633418` | Vertebrate `SCIN` (`SF78`/`SF27`/`SF135`) | 28 | `6G` (28/28) | 27/28 | 24/28 | 26/28 | 28/28 | 15.6 |
| `PTN008334357` | Vertebrate `CAPG` (`SF127`) | 21 | `3G` (21/21) | 4/21 | 21/21 | 0/21 | 0/21 | 7.2 |
| `PTN002633461` | Vertebrate `VIL1` (`SF35`) | 23 | `6G+VHP` (22/23) | 23/23 | 7/23* | 22/23 | 19/23 | 14.8 |
| `PTN002633446` | Vertebrate `AVIL` (`SF33`) | 20 | `6G+VHP` (18/20) | 20/20 | 18/20 | 18/20 | 3/20* | 14.6 |
| `PTN002633454` | Vertebrate `VILL` (`SF30`) | 20 | `6G+VHP` (20/20) | 9/20 | 7/20 | 8/20 | 8/20 | 11.1 |
| `PTN008531932` | Insect Quail (`SF57`) | 3 | `6G+VHP` (3/3) | 1/3 | 0/3 | 1/3 | 1/3 | 8.7 |
| `PTN000944458` | Eumetazoan `SVIL` (`SF45` + paralogs) | 40 | `N_EXT+DEG_6G+SVHP` | 1/40 | 32/40 | 28/40 | 0/40 | 8.5 |
| `PTN000944520` | Metazoa-Choanoflagellida `FLII` (`SF51`) | 36 | `LRR+6G` (36/36) | 0/36 | 0/36 | 0/36 | 35/36 | 7.7 |
| `PTN008531886` | Unikont Severin (`SF130`/`SF137`) | 21 | `3G` (20/21) | 19/21 | 6/21* | 1/21 | 0/21 | 7.2 |
| `PTN000240366` | Angiosperm Villin Group I (`VLN1`, `SF25`) | 38 | `6G+VHP` (23/38) | 0/38 | 8/38 | 0/38 | 0/38 | 9.1 |
| `PTN000240369` | Angiosperm Villin Group II (`VLN2`/`VLN3`) | 89 | `6G+VHP` (80/89) | 84/89 | 86/89 | 0/89* | 83/89 | 12.3 |
| `PTN000240374` | Angiosperm Villin Group III (`VLN4`/`VLN5`) | 89 | `6G+VHP` (83/89) | 86/89 | 52/89 | 0/89* | 2/89 | 11.0 |

*(\*In `VIL1` `SF35`, the core G2 dyad `Asp164`/`Glu186` is conserved in `23/23` leaves while peripheral `g2_d286` is `Thr243` in amniotes; in `AVIL` `SF33`, `g6_d696` is `Thr644` while `Asp645`/`Glu667` are conserved; in Group II/III plant villins, G4 type-II `Asp`/`Glu` dyads are conserved while type-I `g4_d514` is neutral `Ser`/`Thr`/`Val`.)*

---

## 4. Mechanistic Subfamily Findings Linking Sequence Divergence to Biochemical Function

1. **Canonical Ca2+-Activated Actin Severing + Capping Paralogs (`GSN`, `SCIN`, `VIL1`, `AVIL`)**:
   - Human `GSN` (`P06396`: `16/16` acidic sites) and `SCIN` (`Q9Y6U3`: `16/16` acidic sites: `D44/E74/D86`, `D164/E186/D237`, `E281/E305`, `D423/E449/D461`, `D539/E562`, `D643/D644/E666`) retain every type-I and type-II Ca2+ site across G1–G6, enabling micromolar-Ca2+ release of the G2–G6 latch (`GSN` `Asp214`/`Glu236`/`Asp286` paired with G6 `Asp696`/`Asp697`/`Glu719`), F-actin severing, and barbed-end capping without bundling (no VHP).
   - Human `VIL1` (`P09327`: `15/16` acidic sites, VHP `Lys789`/`Trp815`) and `AVIL` (`O75366`: `15/16` acidic sites, VHP `Lys781`/`Trp807`) combine intact G1/G2/G4/G6 Ca2+ coordination with a basic C-terminal VHP, conferring Ca2+-regulated severing and barbed-end capping plus low-Ca2+ F-actin bundling.

2. **3-Domain `CAPG` (`PTN008334357`) vs 3-Domain `Severin` (`PTN008531886`)**:
   - Both clades lack G4–G6 (`3G`), but *Dictyostelium* severin (`P10733`) retains the complete G1 Ca2+ triad (`D70/E100/D112`, `19/21` clade leaves `3/3`) and severs actin filaments, whereas human `CAPG` (`P40121`) substitutes the G1 type-I actin-interface aspartate with **`Asn85`** (`D46/E73/N85`; `17/21` `SF127` leaves lack the full G1 triad while `21/21` retain the G2 triad `D164/E186/E237`), matching `CAPG`'s reversible Ca2+-dependent barbed-end capping **without** filament severing.

3. **Clade-Wide Loss of G1–G5 Ca2+ Coordination in `Flightless-I` (`PTN000944520`)**:
   - Every single leaf (`0/36` G1, `0/36` G2, `0/36` G4) of the metazoan-choanoflagellate Flightless-I clade has lost G1–G5 Ca2+ binding while retaining only the C-terminal G6 triad (`35/36`: `D1193/D1194/E1216` in human `FLII` `Q13045`; `D1181/D1182/E1204` in *Drosophila* `fliI` `Q24020`). In G1, the type-II glutamate and type-I aspartate are replaced by basic residues (`D526/K557/R569` in `FLII`, `D524/K555/R567` in `fliI`), and the G2 dyad is hydrophobic/polar (`F646/S668` in `FLII`, `H646/L668` in `fliI`). This clade-wide remodeling explains why Flightless-I caps actin barbed ends in a **Ca2+-insensitive** manner and lacks actin filament severing.

4. **Degenerate Gelsolin Core + `Leu2176`-Inactivated Headpiece (`SVHP`) in `Supervillin` (`PTN000944458`)**:
   - Across `40` eumetazoan supervillins, the C-terminal gelsolin repeats have lost the G1 (`1/40`; `T1210` in human `SVIL` `O95425`) and G6 (`0/40`; `P2042/Q2043` in `SVIL`) Ca2+ sites, eliminating Ca2+-activated severing and barbed-end capping. Simultaneously, at the headpiece F-actin-binding position (`VIL1` `Lys789`, MSA col `807`), **`60/60`** aligned vertebrate `VIL1`/`AVIL`/`VILL` leaves carry a basic residue (`48` `Lys`, `12` `Arg`), whereas **`37/37`** aligned supervillin-clade leaves carry a hydrophobic residue (`36` `Leu`, `1` `Met`; **`Leu2176`** in human `SVIL`), natively abolishing headpiece F-actin binding and shifting F-actin/myosin-II crosslinking entirely to the N-terminal extension (`aa 1–830`).

5. **Gnathostome-to-Placental Ca2+-Site Erosion in `VILL` (`PTN002633454`, `PTHR11977:SF30`)**:
   - Non-placental gnathostome `VILL` orthologs — including spotted gar (`W5MU23`), zebrafish (`A0A8M9P642`), medaka (`A0A3B3I315`, `Odvill`), *Xenopus* (`Q6GL36`, `Q6GMC0`, `Q7ZX68`), *Anolis* (`G1KE69`), and chicken (`A0A8V1A0T5`) — retain **`15–16/16`** canonical Ca2+ sites (`3/3` in G1, G2, and G4) plus a basic VHP (`Arg843` in medaka), explaining how teleost `VILL` functionally substitutes for the percomorph loss of `VIL1`.
   - By contrast, **`11/11` placental mammalian `VILL` orthologs** (including human `VILL` `O15195` and mouse `Vill` `Q91YD6`) lost **`8–10/16` Ca2+ sites**, including **complete loss of the G1 Ca2+ triad** (`0/11`: `His39/Ala72/Gln84` in human `O15195`; `Cys41/Ala74/Gln86` in mouse `Q91YD6`), loss of G4 `Asp472` (`Asn418`), and loss of G6 `Asp696`/`Glu719` (`Tyr640/-`, total `6–8/16` acidic sites), while preserving the C-terminal VHP (`Arg818`/`Tyr839`–`Trp840` in human `O15195`).

6. **Divergent Ca2+-Insensitive Group I (`VLN1`) vs Ca2+-Activated Group II/III (`VLN2`–`VLN5`) Angiosperm Villins (`PTN000240365`)**:
   - All `38/38` Group I plant villins (`PTN000240366`, `PTHR11977:SF25`, *Arabidopsis* `VLN1` `O81643`) lack intact G1 (`0/38`; `Asn46/Asp77/Asp89` in `AtVLN1`, plus `Lys281` in G3, `Tyr545` in G5, `Ser670` in G6), whereas Group II (`PTN000240369`, `AtVLN2` `O81644`, `AtVLN3` `O81645`: `84/89` G1 `3/3`, `86/89` G2 `3/3`, `83/89` G6 `3/3`) and Group III (`PTN000240374`, `AtVLN4` `O65570`, `AtVLN5` `Q9LVC6`: `86/89` G1 `3/3`) conserve the G1/G2 Ca2+ sites required for Ca2+-stimulated actin severing and barbed-end capping.
