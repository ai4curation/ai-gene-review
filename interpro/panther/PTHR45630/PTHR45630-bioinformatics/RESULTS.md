# PANTHER:PTHR45630 (P5-Type ATPases: P5A ER Helix Dislocases and P5B Polyamine Transporters) — Bioinformatics & Structural Motif Survey

## 1. Non-Circularity & Reproducibility Statement

All sequence, motif, domain-span, and phylogenetic analyses in this report were generated reproducibly by `analyze_pthr45630.py` (`member_architectures.tsv`, `survey_summary.json`) using **zero `*-goa.tsv` files**. Inputs are restricted to:
1. `interpro/panther/PTHR45630/PTHR45630-entries.csv` (25 reviewed UniProtKB entries) plus 4 additional PAINT seed / reference proteomes (`F1MAA4`, `Q54X63`, `Q8I461`, `Q59Q34`).
2. Canonical sequences and exact sequence versions (`SV`) parsed from `DT   ..., sequence version N.` in local `genes/<org>/<gene>/<gene>-uniprot.txt` files (`Q9HD20`, `Q9NQ11`, `Q9H7F0`, `Q4VNC1`, `Q4VNC0`, `P39986`, `Q21286`) and UniProtKB records.
3. The PANTHER 19.0 release tree, family multiple sequence alignment (MSA), and full-length leaf sequences (`322` leaves across `99` species and `17` subfamilies).

---

## 2. Root Tree Topology (`PTN001944130`) and Subfamily Architecture

The family root `PTN001944130` (`AN0`) is a pre-eukaryotic duplication node (`322` leaves, `99` species, `17` subfamilies) that splits into four primary eukaryotic branches:

| Root Branch `PTN` | Clade Identity | Leaves / Species | Subfamilies Covered | Signature TM4 Motif | Post-P-Domain Span (`GDGxND` to TM6) |
| --- | --- | --- | --- | --- | --- |
| `PTN000643319` | **P5A** ER transmembrane-helix dislocases | 116 leaves / 99 spp. | `SF7` (113), `SF13` (*Brassica*, 3) | `PPELP` / `PP[ED]LP` (`PSELP` in *S. pombe* `cta4`) + `Glu` at +4 (`E446`/`E450` in `SPF1`) | **150–223 aa** (contains P5A luminal/cytosolic α-helical **arm domain**) |
| `PTN000643503` | **P5B** endolysosomal / vacuolar / apical polyamine pumps + divergent vertebrate paralogs | 182 leaves / 57 spp. | `SF8` (83), `SF12` (21), `SF1` (19), `SF2` (19), `SF4` (18), `SF17` (6), `SF14` (3), `SF18` (3), `SF5` (2), `SF9` (2), `SF15` (2), `SF16` (2), `SF19` (2) | Canonical P5B: `PPALP` (`SF1`, `SF2`, `SF5`, `SF8`, `SF9`, `SF12`, `SF14`, `SF15`, `SF16`); specialized `SF4` (`ATP13A5`): **`PPVLP`** (12/18 `V`, 6/18 `A`) | **83 aa** across all reviewed P5B proteins (no arm domain) |
| `PTN005215773` | Divergent SAR / plant P5-ATPase branch (`FLP12` / `ATPase2`) | 20 leaves / 7 spp. | `SF11` (20) | `PVWTP` / `P[VL][WL]TP` (`L`: 13, `W`: 1, `-`: 6 at MSA col 429) | **84 aa** in *P. falciparum* `ATPase2` (`Q8I461`) |
| `PTN001185378` | Basal stramenopile / choanoflagellate P5A-like branch | 4 leaves / 3 spp. | `SF6` (4) | `PP[ED]LP` (`E`: 3, `D`: 1 at MSA col 429; `Q`/`S` at col 433) | Uncharacterized |

Within vertebrate P5B (`PTN000643536`, duplication after Craniata-Tunicata before Euteleostomi, 90 leaves), Euteleostomi `ATP13A2` (`PTHR45630:SF2`, `PTN002899996`, 19 leaves) diverges from the `ATP13A3/4/5` sister branch (`PTN008692612`, 71 leaves), which duplicates in Tetrapoda (`PTN008692613`, 67 leaves) into `ATP13A3` (`SF12`, `PTN000643583` [17 tetrapod leaves] + `PTN002899915` [4 fish leaves] = 21 leaves) and `ATP13A4/5` (`PTN000643537`, 50 leaves). In Amniota (`PTN002899892`, 34 leaves), a further duplication separates `ATP13A4` (`PTHR45630:SF1`, `PTN000643558`, 16 amniote leaves; plus 3 *Xenopus* `SF1` leaves at `PTN009179539`) from `ATP13A5` (`PTHR45630:SF4`, `PTN000643539`, 18 amniote leaves).

---

## 3. Universal P-Type Catalytic Machinery Across Reviewed Entries and Isoform Offsets

Every reviewed entry in `PTHR45630-entries.csv` (25/25) and all 4 extra PAINT seed entries conserve the P-domain `DKTGT[LI]T` transient aspartyl-phosphate site (MSA col 470, 0-based) and the C-terminal P-domain `GDGxND` Mg2+-binding hinge (MSA col 814):

| Accession (`SV`, Length) | Gene (`Subfamily`) | A-Domain `[TS]GES` | P-Domain `DKTGT` Asp | TM4 `PPxLP` Motif (Central Residue) | P5A Cradle +4 (`SPF1` `E450` col) | P5B Polyamine Channel (`W251 / D254 / Y256` ; `E456 / D463` ; `D960 / F963 / D967`) | `GDGxND` -> TM6 Span |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `Q9HD20` (`SV 2`, 1204 aa) | Human `ATP13A1` (`SF7`) | `TGES@353` | **`Asp533`** | `PPELP@490` (`Glu492`) | `Glu496` | `W257 / D260 / Y262` ; `K476 / L483` ; `D1014 / A1017 / G1021` | 151 aa |
| `Q9EPE9` (`SV 2`, 1200 aa) | Mouse `Atp13a1` (`SF7`) | `TGES@350` | **`Asp530`** | `PPELP@487` (`Glu489`) | `Glu493` | `W254 / D257 / Y259` ; `K473 / L480` ; `D1010 / A1013 / G1017` | 150 aa |
| `P39986` (`SV 1`, 1215 aa) | Yeast `SPF1` (`SF7`) | `SGES@308` | **`Asp487`** | `PPELP@444` (`Glu446`) | `Glu450` | `W212 / D215 / F217` ; `K430 / L437` ; `D1018 / A1021 / G1025` | 203 aa |
| `O14072` (`SV 1`, 1211 aa) | *S. pombe* `cta4` (`SF7`) | `SGES@308` | **`Asp485`** | `PSELP@442` (`Glu444`) | `Glu448` | `W212 / D215 / Y217` ; `K428 / M435` ; `D1020 / Y1023 / G1027` | 197 aa |
| `P90747` (`SV 3`, 1178 aa) | *C. elegans* `catp-8` (`SF7`) | `TGES@302` | **`Asp483`** | `PPELP@440` (`Glu442`) | `Glu446` | `W206 / E209 / M211` ; `K426 / L433` ; `D995 / A998 / G1002` | 174 aa |
| `Q9LT02` (`SV 1`, 1179 aa) | *A. thaliana* `PDR2` (`SF7`) | `TGES@314` | **`Asp491`** | `PPELP@448` (`Glu450`) | `Glu454` | `W213 / D216 / F218` ; `K434 / L441` ; `D977 / A980 / G984` | 166 aa |
| `Q4WYP6` (`SV 1`, 1303 aa) | *A. fumigatus* `spfA` (`SF7`) | `SGES@314` | **`Asp505`** | `PPELP@462` (`Glu464`) | `Glu468` | `W218 / D221 / Y223` ; `K448 / L455` ; `D1084 / V1087 / G1091` | 223 aa |
| `Q9NQ11` (`SV 2`, 1180 aa) | Human `ATP13A2` (`SF2`) | `TGES@346` | **`Asp513`** | `PPALP@470` (`Ala472`) | `Ala476` | **`W251 / D254 / Y256` ; `E456 / D463` ; `D960 / F963 / D967`** | 83 aa |
| `Q9CTG6` (`SV 3`, 1169 aa) | Mouse `Atp13a2` (`SF2`) | `TGES@341` | **`Asp508`** | `PPALP@465` (`Ala467`) | `Ala471` | `W246 / D249 / Y251` ; `E451 / D458` ; `D949 / F952 / D956` | 83 aa |
| `Q9H7F0` (`SV 4`, 1226 aa) | Human `ATP13A3` (`SF12`) | `TGES@323` | **`Asp498`** | `PPALP@455` (`Ala457`) | `Ala461` | **`W226 / D229 / Y231` ; `V441 / D448` ; `D965 / F968 / D972`** | 83 aa |
| `Q5XF89` (`SV 1`, 1219 aa) | Mouse `Atp13a3` (`SF12`) | `TGES@319` | **`Asp494`** | `PPALP@451` (`Ala453`) | `Ala457` | `W222 / D225 / Y227` ; `E437 / D444` ; `D961 / F964 / D968` | 83 aa |
| `Q4VNC1` (`SV 3`, 1196 aa) | Human `ATP13A4` (`SF1`) | `TGES@314` | **`Asp486`** | `PPALP@443` (`Ala445`) | `Ala449` | **`W217 / E220 / Y222` ; `E429 / D436` ; `N930 / F933 / D937`** | 83 aa |
| `Q5XF90` (`SV 1`, 1193 aa) | Mouse `Atp13a4` (`SF1`) | `TGES@315` | **`Asp487`** | `PPALP@444` (`Ala446`) | `Ala450` | `W218 / E221 / Y223` ; `E430 / D437` ; `N931 / F934 / D938` | 83 aa |
| `Q4VNC0` (`SV 1`, 1218 aa) | Human `ATP13A5` (`SF4`) | `TGES@314` | **`Asp486`** | **`PPVLP@443` (`Val445`)** | `Ala449` | **`W218 / Q221 / Y223` ; `D429 / I436` ; `N932 / Y935 / D939`** | 83 aa |
| `Q3TYU2` (`SV 2`, 1216 aa) | Mouse `Atp13a5` (`SF4`) | `TGES@314` | **`Asp486`** | **`PPVLP@443` (`Val445`)** | `Ala449` | **`W218 / Q221 / Y223` ; `E429 / I436` ; `N930 / Y933 / D937`** | 83 aa |
| `Q21286` (`SV 5`, 1174 aa) | *C. elegans* `catp-5` (`SF9`) | `TGES@303` | **`Asp474`** | `PPALP@431` (`Ala433`) | `Ala437` | **`W209 / D212 / Y214` ; `H417 / D424` ; `D936 / F939 / D943`** | 83 aa |
| `Q27533` (`SV 3`, 1267 aa) | *C. elegans* `catp-6` (`SF8`) | `TGES@307` | **`Asp476`** | `PPALP@433` (`Ala435`) | `Ala439` | `W213 / D216 / Y218` ; `R419 / D426` ; `D973 / F976 / D980` | 83 aa |
| `Q12697` (`SV 1`, 1472 aa) | Yeast `YPK9` (`SF8`) | `TGES@604` | **`Asp781`** | `PPALP@738` (`Ala740`) | `Thr744` | **`W509 / D512 / Y514` ; `T724 / D731` ; `D1269 / F1272 / D1276`** | 83 aa |
| `O74431` (`SV 1`, 1315 aa) | *S. pombe* `SPCC1672.11c` (`SF8`) | `TGES@440` | **`Asp619`** | `PPALP@576` (`Ala578`) | `Thr582` | `W345 / D348 / Y350` ; `T562 / D569` ; `D1097 / F1100 / D1104` | 83 aa |
| `O14022` (`SV 1`, 1096 aa) | *S. pombe* `cta5` (`SF15`) | `TGES@309` | **`Asp480`** | `PPALP@437` (`Ala439`) | `Thr443` | **`W214 / D217 / F219` ; `H423 / D430` ; `D920 / F923 / D927`** | 83 aa |
| `Q54X63` (`SV 1`, 1158 aa) | *D. discoideum* `DDB_G0279183` (`SF8`) | `TGES@296` | **`Asp467`** | `PPALP@424` (`Ala426`) | `Ala430` | `W203 / E206 / Y208` ; `E410 / D417` ; `N940 / Y943 / D947` | 83 aa |
| `S8F357` (`SV 1`, 2014 aa) | *T. gondii* `FLP12` (`SF11`) | divergent | **`Asp833`** | `PVWTP@789` (`Trp791`) | divergent | lacks P5A `PPELP` and P5B `D254`/`D463` polyamine triad | 856 aa (large insertion) |
| `Q8I461` (`SV 1`, 2393 aa) | *P. falciparum* `ATPase2` (`SF11`) | `TGES@679` | **`Asp973`** | `PVWTP@929` (`Trp931`) | `Val935` | `N584 / W587 / E589` ; `T915 / G922` ; `E2154 / Y2157 / D2161` | 84 aa |

### Critical Isoform & Sequence-Version Coordinate Notes
1. **Human `ATP13A2` (`Q9NQ11`, `SV 2`, canonical Isoform 1 `Q9NQ11-1` = 1180 aa vs Isoform 2 `Q9NQ11-2` = 1175 aa)**: Several structural and biochemical papers (`PMID:29505581`, `PMID:34715013`) number residues on 1175-aa Isoform 2 (`Q9NQ11-2`, lacking 5 residues after exon 5), shifting positions downstream of residue ~150 by `-5` (`Asp508`, `Trp246`, `Asp249`, `Tyr251`, `Glu451`, `Asp458`, `PPALP@465`, `Asp955`, `Phe958`, `Asp962`), whereas canonical UniProt `Q9NQ11` (`1180 aa`, used by Chen et al. `PMID:34728622`) places these identical residues at **`Asp513`**, **`Trp251`**, **`Asp254`**, **`Tyr256`**, **`Glu456`**, **`Asp463`**, **`PPALP@470`**, **`Asp960`**, **`Phe963`**, and **`Asp967`**.
2. **Human `ATP13A1` (`Q9HD20`, `SV 2`, canonical Isoform A `Q9HD20-1` = 1204 aa)**: Carries `DKTGTLT` at **`Asp533`** (`533-DKTGTLT-539`) and `PPELP` at **`490-PPELP-494` (`Glu492`)** (literature citing `D508` refers to a shorter splice isoform).
3. ***C. elegans* `catp-5` (`Q21286`, current UniProt `SV 5` = 1174 aa vs PANTHER 19.0 = 1203 aa)**: Current UniProt `Q21286` (`SV 5`, 1174 aa, Isoform b canonical) shifts N-terminally by `-29` residues relative to the 1203-aa PANTHER 19.0 sequence (`Q21286-1`), placing `TGES` at `303`, `PPALP` at `431` (`Ala433`), catalytic `DKTGT` at **`Asp474`**, and the P5B polyamine-channel residues at `W209 / D212 / Y214`, `D424`, and `D936 / F939 / D943`.
4. **PANTHER 19.0 Non-Aspartate Leaves**: Across all 322 PANTHER 19.0 leaves, 310/322 carry `D` at MSA col 470; the 12 exceptions (`W5MM41` `S`, `E9GYP9` `L`, `H3GK36` `L`, and 9 gapped fragments `460–1467 aa` in *Phytophthora*, *Daphnia*, and *Selaginella*) are unreviewed gene-model truncations or assembly artifacts outside the Swiss-Prot reference set.

---

## 4. Mechanistic Split Between P5A Dislocases, Canonical P5B Polyamine Pumps, and Divergent `SF4` (`ATP13A5`) / `SF11` Clades

1. **P5A Transmembrane-Helix Dislocases (`PTN000643319`: `PTHR45630:SF7` [113 leaves] + *Brassica* `SF13` [3 leaves])**:
   - **111/113 `SF7` leaves (`107 E, 4 D`) and 3/3 `SF13` leaves (`3 E`)** carry a negatively charged glutamate/aspartate at the central position of the TM4 signature motif (`444-PPELP-448` [`Glu446`] in *S. cerevisiae* `SPF1` `P39986`; `490-PPELP-494` [`Glu492`] in human `ATP13A1` `Q9HD20`; `442-PSELP-446` [`Glu444`] in *S. pombe* `cta4` `O14072`), paired with a second conserved TM4 glutamate four residues C-terminal (`Glu450` in `SPF1`, `Glu496` in `ATP13A1`; `106/113 E` in `SF7`, `3/3 E` in `SF13`) and the P5A-specific ~70–140-aa α-helical **arm domain** (`GDGxND`-to-TM6 span `150–223 aa` vs `83 aa` in P5B).
   - Cryo-EM structures of `Spf1` (`PMID:32973005`) show that `PPELP` shapes a large V-shaped lateral cleft open directly to the ER lipid bilayer that accommodates a mistargeted polypeptide transmembrane helix while lacking high-affinity inorganic metal-cation coordination geometry; simultaneously, P5A proteins replace the P5B TM4 polyamine gate (`ATP13A2` `Asp463`) with hydrophobic `Leu`/`Met`/`Ile` (`Leu437` in `SPF1`, `Leu483` in `ATP13A1`, `Met435` in `cta4`; `0/116 D/E`) and TM6 `Asp967` with `Gly` (`Gly1025` in `SPF1`, `Gly1021` in `ATP13A1`; `108/113 G` in `SF7`, `3/3 G` in `SF13`).

2. **Canonical P5B Polyamine Transporters (`SF2` `ATP13A2`, `SF12` `ATP13A3`, `SF1` `ATP13A4`, `SF9` `catp-5`, `SF8` `YPK9`/`catp-6`, `SF5` `catp-7`, `SF14`, `SF15` `cta5`)**:
   - Cryo-EM structures of human `ATP13A2` (`PMID:34715013`, `PMID:34728622`, `PMID:34798056`, `PMID:37031211`) establish that P5B pumps replace the wide P5A lateral cleft with a narrow, sealed electronegative/aromatic intramembrane tunnel formed by TM2 (`Trp251`, `Asp254`, `Tyr256`), TM4 (`Glu456`, **`Asp463`**, and neutral **`PPALP@470`** [`Ala472`]), and TM6 (`Asp960`, `Phe963`, **`Asp967`**), where `π`-cation and multi-ring carboxylate interactions coordinate linear protonated polyamines (spermine/spermidine) and trigger E2P dephosphorylation and cytosolic export.
   - Across all biochemically validated P5B subfamilies (`SF2` `ATP13A2`, `SF12` `ATP13A3`, `SF1` `ATP13A4`, `SF9` `catp-5`, `SF8` `YPK9`/`catp-6`) plus `SF5` (`catp-7`), `SF14` (*Dictyostelium*), and `SF15` (*S. pombe* `cta5` `O14022`), **both the neutral `PPALP` motif (`Ala` at MSA col 429) and the essential TM4 central polyamine-gating aspartate (`Asp463` in `Q9NQ11`, `Asp448` in `Q9H7F0`, `Asp436` in `Q4VNC1`, `Asp424` in `Q21286`, `Asp731` in `Q12697`, `Asp430` in `O14022`) are conserved**, alongside acidic TM2 (`D`/`E` at `D254` col) and TM6 (`D` at `D967` col) rings (`ATP13A4` `SF1` conservatively substitutes `D254 -> E220` [19/19 `E`] and `D960 -> N930` [19/19 `N`], consistent with its retained polyamine transport activity in `PMID:37371498`).

3. **Pocket Remodeling in Amniote `PTHR45630:SF4` (`ATP13A5` `Q4VNC0`, Clade `PTN000643539`, 18 Leaves) and Frog `SF17`/`SF18`/`SF19`**:
   - Unlike `ATP13A2` (`SF2`), `ATP13A3` (`SF12`), and `ATP13A4` (`SF1`), **18/18 amniote `ATP13A5` leaves in `PTHR45630:SF4` (`PTN000643539`) have simultaneously lost three core acidic polyamine-coordinating side chains**:
     1. Essential TM4 central gate **`Asp463` -> `Ile436` / `Leu`** (`6 Ile, 12 Leu, 0 Asp/Glu` across all 18 `SF4` leaves; `Ile436` in human `Q4VNC0` and mouse `Q3TYU2`), where `D463A` (`D458A` in Isoform 2) abolishes spermine binding and ATPase stimulation in `ATP13A2` (`PMID:34715013`, `PMID:34728622`).
     2. TM2 entry-site **`Asp254` -> `Gln221` / `Met`** (`17 Gln, 1 Met, 0 Asp/Glu` across all 18 `SF4` leaves).
     3. TM6 central **`Asp960` -> `Asn932`** (`18/18 Asn`), accompanied by substitution of TM4 `PPALP` to **`PPVLP`** (`Val445` in 12/18 leaves including human `Q4VNC0` and mouse `Q3TYU2`).
   - Although `ATP13A5` retains intact `TGES@314` and `DKTGT@486` catalytic motifs, Sørensen et al. (`PMID:29505581`) detected **zero catalytic autophosphorylation of human `ATP13A5` in 8 of 8 independent membrane preparations** despite robust expression, and no polyamine transport has been demonstrated for any `SF4` member (`Xenopus` duplicates `SF17` [6 leaves], `SF18` [3 leaves], and `SF19` [2 leaves] similarly substitute `D463` with `Leu`/`Ile`). Consequently, PAINT IBDs for `GO:0015203` (`polyamine transmembrane transporter activity`, at `PTN000643503`) and `GO:1902047` (`polyamine transmembrane transport`, at `PTN000643506`) over-propagate into `PTHR45630:SF4` (`PTN000643539`) and `SF17`/`SF18`/`SF19`, warranting `ADD_IRD` pruning at `PANTHER:PTN000643539` (and `UNDECIDED` / open substrate status in `ATP13A5`).

4. **Divergent `PTHR45630:SF11` (`PTN005215773`, 20 Leaves: *T. gondii* `FLP12` `S8F357`, *P. falciparum* `ATPase2` `Q8I461`)**:
   - Replaces both `PPELP` and `PPALP` with **`PVWTP`** (`Trp931` in `Q8I461`, `Trp791` in `S8F357`) and lacks the P5B `D254`/`D463` polyamine-binding motif (`W587`/`G922` in `Q8I461`), while PAINT node `PTN005215773` asserts `GO:0015662` (`P-type ion transporter activity`) from a single *P. falciparum* `ATPase2` (`Q8I461`) seed without direct inorganic-ion transport evidence (lipid/phospholipid flippase-related roles rather than inorganic cation pumping have been implicated in apicomplexan `ATPase2`/`FLP12`), whereas the broader substrate-agnostic `GO:0140358` (`P-type transmembrane transporter activity`) accurately captures its intact `DKTGT` (`Asp973`/`Asp833`) P-type pump architecture.
