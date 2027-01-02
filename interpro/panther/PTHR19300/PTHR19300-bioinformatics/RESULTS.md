# PANTHER PTHR19300 Comparative Sequence, Motif, and Phylogenetic Analysis

## 1. Dataset and Non-Circular Methodology

- **Source**: PANTHER 19.0 release database (`.cache/panther_release/PANTHER19.0.sqlite`), queried exclusively via `ai_gene_review.etl.panther_release` (`PantherRelease`, `embed_row`, `column_of_position`, `pairwise_alignment_stats`).
- **Strict non-circularity**: No GOA files, PAINT annotation tables, UniProt functional descriptions, or review YAML files are read by `analyze.py`.
- **Family size**: `PTHR19300` rooted at `AN0` (`PANTHER:PTN001061236`) contains **270 leaf sequences** across **35 species** and **17 PANTHER subfamilies**, aligned across **351 profile-HMM match columns**.
- **Coordinate anchor**: Human `B4GALT1` (`UniProtKB:P15291`, 398 aa, 272/351 match columns aligned).

## 2. Phylogenetic Architecture and Subfamily Clade Roots

At the root speciation node `PANTHER:PTN001061236` (`AN0`, *Metazoa-Choanoflagellida*, 270 leaves), the single choanoflagellate outgroup leaf `MONBE|UniProtKB=A9V6J1` (`PANTHER:PTN001061339`, 678 aa) diverges from the 269-leaf Eumetazoan duplication node `PANTHER:PTN000446817` (`AN1`). `PTN000446817` splits into two major Eumetazoan lineages:
1. **`PANTHER:PTN001061327` (`AN416`, *Eumetazoa*, 34 leaves, `PTHR19300:SF30`)**: the single-copy `B4GALT7` / `sqv-3` / `beta4GalT7` lineage lacking both canonical catalytic-domain disulfide bridges (`Cys243`/`Cys262` replaced by `Tyr`/`Phe`) and retaining an `[Y, F]` donor-sugar gatekeeper (`Tyr199` in human `Q9UBV7`, `Phe159` in *C. elegans* `P34548`, `Phe182` in *Drosophila* `Q9VBZ9`).
2. **`PANTHER:PTN001061237` (`AN2`, *Eumetazoa*, 235 leaves)**: the disulfide-stabilized lineage (`Cys130-Cys172` and `Cys243-Cys262`), which diversifies into:
   - **Chordate `B4GALT1`/`2`/`3`/`3l2` clade (`PANTHER:PTN008569013`, 85 leaves; sister to tunicate/nematode `SF61` inside `PANTHER:PTN009037526`, 96 leaves)**: vertebrate `SF32` (`B4GALT2`, `PTN002712030`), `SF33`+`SF63` (`B4GALT3`, `PTN002712036`), `SF34` (`b4galt3l2`, `PTN002712052`), and `SF5`+`SF60`+`SF62` (`B4GALT1`, `PTN002712056`).
   - **Deuterostome `SF38` + vertebrate `B4GALT5`/`B4GALT6` clade (`PANTHER:PTN000446820`, 63 leaves)**: echinoderm 19-paralog expansion `PTN001061273` (`STRPU`, `SF38`) sister to chordate `PTN001454589` (44 leaves), within which vertebrate duplication `PANTHER:PTN000446823` (42 leaves) separates `SF47` (`B4GALT6`, `PTN002712018`, 21 leaves) and `SF45` (`B4GALT5`, `PTN007670534`, 21 leaves), both carrying invariant `Phe` at the `Tyr285` gatekeeper (`Phe271` in `O43286`, `Phe265` in `Q9UBX8`).
   - **Chordate `B4GALT4` + `SF42` clade (`PANTHER:PTN009037583`, 38 leaves; vertebrate duplication `PANTHER:PTN009037584`, 26 leaves)**: `SF9` (`B4GALT4`, `PTN002712024`, 23 leaves) and `SF42` (`PTN007670543`, 3 non-mammalian vertebrate leaves).
   - **Protostomian `SF57`/`SF46`/`SF48` clade (`PANTHER:PTN002712064`, *Protostomia*, 36 leaves)**: ecdysozoan (`PTN000447030`, 29 leaves: nematode `SF57` `bre-4` + `SF46` `W02B12.11` under duplication `PTN002499591`, and arthropod `SF57` `beta4GalNAcTA` + `SF48` `beta4GalNAcTB` under `PTN001061310`) and lophotrochozoan (`PTN002712003`, 7 *Helobdella robusta* leaves) enzymes in which the ancestral aromatic `Tyr`/`Phe` gatekeeper switched predominantly to aliphatic `Ile`/`Leu`.

| Subfamily | Leaves (`S`) | Topmost Root (`AN` / `PTN`) | Root Event / Taxon | Clade Leaves (`R`) | Nested Non-`S` Leaves | Full-Cov (`>=250` cols) | Mean Len (aa) | N-term TM (`KD19>=1.6`) |
|---|---:|---|---|---:|---:|---:|---:|---:|
| `PANTHER:PTHR19300:SF5` | 21 | `AN118` / `PANTHER:PTN002712056` | SPECIATION (Euteleostomi) | 28 | 7 | 20/21 | 387.3 | 20/21 |
| `PANTHER:PTHR19300:SF9` | 23 | `AN301` / `PANTHER:PTN002712024` | SPECIATION (Euteleostomi) | 23 | 0 | 21/23 | 336.3 | 21/23 |
| `PANTHER:PTHR19300:SF30` | 35 | `AN0` / `PANTHER:PTN001061236` | SPECIATION (Metazoa-Choanoflagellida) | 270 | 235 | 10/35 | 331.2 | 28/35 |
| `PANTHER:PTHR19300:SF32` | 20 | `AN7` / `PANTHER:PTN002712030` | SPECIATION (Euteleostomi) | 20 | 0 | 20/20 | 380.2 | 20/20 |
| `PANTHER:PTHR19300:SF33` | 23 | `AN46` / `PANTHER:PTN002712036` | SPECIATION (Euteleostomi) | 26 | 3 | 23/23 | 419.0 | 21/23 |
| `PANTHER:PTHR19300:SF34` | 11 | `AN97` / `PANTHER:PTN002712052` | SPECIATION (Euteleostomi) | 11 | 0 | 11/11 | 364.6 | 10/11 |
| `PANTHER:PTHR19300:SF38` | 21 | `AN185` / `PANTHER:PTN000446820` | SPECIATION (Deuterostomia) | 63 | 42 | 15/21 | 422.6 | 15/21 |
| `PANTHER:PTHR19300:SF42` | 3 | `AN296` / `PANTHER:PTN007670543` | SPECIATION (Euteleostomi) | 3 | 0 | 3/3 | 361.3 | 3/3 |
| `PANTHER:PTHR19300:SF45` | 21 | `AN230` / `PANTHER:PTN007670534` | SPECIATION (Euteleostomi) | 21 | 0 | 21/21 | 393.6 | 19/21 |
| `PANTHER:PTHR19300:SF46` | 3 | `AN363` / `PANTHER:PTN001061306` | SPECIATION (Rhabditida-Chromadorea) | 3 | 0 | 3/3 | 399.0 | 2/3 |
| `PANTHER:PTHR19300:SF47` | 21 | `AN189` / `PANTHER:PTN002712018` | SPECIATION (Euteleostomi) | 21 | 0 | 21/21 | 384.1 | 19/21 |
| `PANTHER:PTHR19300:SF48` | 3 | `AN376` / `PANTHER:PTN008363234` | SPECIATION (Endopterygota) | 3 | 0 | 0/3 | 314.3 | 2/3 |
| `PANTHER:PTHR19300:SF57` | 44 | `AN2` / `PANTHER:PTN001061237` | SPECIATION (Eumetazoa) | 235 | 191 | 17/44 | 304.3 | 18/44 |
| `PANTHER:PTHR19300:SF60` | 3 | `AN148` / `PANTHER:PTN009037554` | SPECIATION (Xenopus) | 3 | 0 | 3/3 | 359.7 | 3/3 |
| `PANTHER:PTHR19300:SF61` | 11 | `AN4` / `PANTHER:PTN009037526` | SPECIATION (Bilateria) | 96 | 85 | 6/11 | 306.6 | 5/11 |
| `PANTHER:PTHR19300:SF62` | 4 | `AN153` / `PANTHER:PTN009037558` | SPECIATION (Xenopus) | 4 | 0 | 4/4 | 359.0 | 3/4 |
| `PANTHER:PTHR19300:SF63` | 3 | `AN80` / `PANTHER:PTN009037535` | SPECIATION (Xenopus) | 3 | 0 | 3/3 | 354.0 | 3/3 |

## 3. Exact 1-Based Residue Mapping in Reviewed Proteins and Key Model Orthologs

Alignment match columns anchored on human `B4GALT1` (`UniProtKB:P15291`, 398 aa): `C130`=col 82 (0-based 81), `C172`=col 121 (0-based 120), `C243`=col 192 (0-based 191), `D248`=col 197 (0-based 196), `V249`=col 198 (0-based 197), `D250`=col 199 (0-based 198), `C262`=col 211 (0-based 210), `Y285`=col 234 (0-based 233), `W310`=col 259 (0-based 258), `E313`=col 262 (0-based 261), `D314`=col 263 (0-based 262), `D315`=col 264 (0-based 263), `H343`=col 292 (0-based 291).

| Protein | Group | Len | Aligned | Disulfide 1 (`C130-C172`) | Disulfide 2 (`C243-C262`) | `DVD` (`D248-V249-D250`) | Gatekeeper (`Y285`) | Catalytic Loop (`W310/E313/D314/D315`) | `Mn2+` Ligand (`H343`) |
|---|---|---:|---:|---|---|---|---|---|---|
| `UniProtKB:P15291` | HUMAN B4GALT1 (SF5) | 398 | 272/351 | C130 / C172 | C243 / C262 | D248-V249-D250 | **Y285** | W310 / E313 / D314 / D315 | H343 |
| `UniProtKB:O60909` | HUMAN B4GALT2 (SF32) | 372 | 340/351 | C97 / C139 | C211 / C230 | D216-V217-D218 | **Y253** | W278 / E281 / D282 / D283 | H311 |
| `UniProtKB:O60512` | HUMAN B4GALT3 (SF33) | 393 | 310/351 | C77 / C119 | C190 / C209 | D195-V196-D197 | **Y233** | W258 / E261 / D262 / D263 | H291 |
| `UniProtKB:O60513` | HUMAN B4GALT4 (SF9) | 344 | 275/351 | C77 / C118 | C189 / C208 | D194-V195-D196 | **Y231** | W256 / E259 / D260 / D261 | H289 |
| `UniProtKB:O43286` | HUMAN B4GALT5 (SF45) | 388 | 334/351 | C114 / C158 | C229 / C248 | D234-V235-D236 | **F271** | W296 / E299 / D300 / D301 | H329 |
| `UniProtKB:Q9UBX8` | HUMAN B4GALT6 (SF47) | 382 | 330/351 | C108 / C152 | C223 / C242 | D228-V229-D230 | **F265** | W290 / E293 / D294 / D295 | H323 |
| `UniProtKB:Q9UBV7` | HUMAN B4GALT7 (SF30) | 327 | 287/351 | C75 / S89 | Y158 / F177 | D163-V164-D165 | **Y199** | W224 / E227 / D228 / D229 | H257 |
| `UniProtKB:Q9GUM2` | CAEEL bre-4 (SF57) | 383 | 308/351 | C103 / C144 | C215 / C234 | D220-V221-D222 | **I257** | W282 / E285 / D286 / D287 | H315 |
| `UniProtKB:P08037` | BOVIN B4GALT1 (SF5) | 402 | 272/351 | C134 / C176 | C247 / C266 | D252-V253-D254 | **Y289** | W314 / E317 / D318 / D319 | H347 |
| `UniProtKB:Q7KN92` | DROME beta4GalNAcTA (SF57) | 403 | 270/351 | C135 / C177 | C248 / C267 | D253-V254-D255 | **I290** | W315 / E318 / D319 / D320 | H348 |
| `UniProtKB:Q9VAQ8` | DROME beta4GalNAcTB (SF48) | 323 | 242/351 | - / C105 | C175 / C194 | D180-V181-D182 | **L217** | W242 / E245 / D246 / D247 | H275 |
| `UniProtKB:G5EGS9` | CAEEL W02B12.11 (SF46) | 387 | 319/351 | C109 / C155 | C225 / C244 | D230-V231-D232 | **I267** | W292 / E295 / D296 / D297 | H325 |
| `UniProtKB:P34548` | CAEEL sqv-3 (SF30) | 289 | 225/351 | - / - | Y117 / F136 | D122-V123-D124 | **F159** | W184 / E187 / D188 / D189 | H218 |
| `UniProtKB:Q9VBZ9` | DROME beta4GalT7 (SF30) | 322 | 226/351 | - / G71 | Y140 / Y159 | D145-V146-D147 | **F182** | W207 / E210 / D211 / D212 | H241 |
| `UniProtKB:A9V6J1` | MONBE MONBRDRAFT_33681 (SF30 outgroup) | 678 | 237/351 | K82 / A144 | Y213 / F232 | D218-V219-D220 | **F253** | W278 / - / - / - | - |

## 4. Subfamily Conservation of Catalytic Core, Disulfides, and Donor-Sugar Gatekeeper

To prevent alignment gaps on fragmented gene models from being misread as evolutionary losses, counts are shown both across **all leaves** and restricted to **full-coverage leaves (`>=250/351` aligned match columns)**.

| Subfamily | All / Full-Cov | `D248`=`D` (All / Full) | `D250`=`D` (All / Full) | Gatekeeper `Y285` Col Distribution (All) | `W310`=`W` (All / Full) | `E313-D314-D315`=`EDD` (All / Full) | `H343`=`H` (All / Full) | `C243-C262`=`CC` (All / Full) |
|---|---|---:|---:|---|---:|---:|---:|---:|
| `PANTHER:PTHR19300:SF5` | 21 / 20 | 20/21 (19/20) | 20/21 (19/20) | `Y`:18, `F`:2, `C`:1 | 21/21 (20/20) | 21/21 (20/20) | 20/21 (20/20) | 21/21 (20/20) |
| `PANTHER:PTHR19300:SF9` | 23 / 21 | 22/23 (21/21) | 22/23 (21/21) | `Y`:22, `-`:1 | 22/23 (21/21) | 22/23 (21/21) | 22/23 (21/21) | 22/23 (21/21) |
| `PANTHER:PTHR19300:SF30` | 35 / 10 | 34/35 (10/10) | 34/35 (10/10) | `Y`:20, `F`:15 | 33/35 (10/10) | 31/35 (10/10) | 31/35 (10/10) | 0/35 (0/10) |
| `PANTHER:PTHR19300:SF32` | 20 / 20 | 20/20 (20/20) | 20/20 (20/20) | `Y`:20 | 20/20 (20/20) | 20/20 (20/20) | 20/20 (20/20) | 20/20 (20/20) |
| `PANTHER:PTHR19300:SF33` | 23 / 23 | 23/23 (23/23) | 23/23 (23/23) | `Y`:23 | 23/23 (23/23) | 23/23 (23/23) | 23/23 (23/23) | 23/23 (23/23) |
| `PANTHER:PTHR19300:SF34` | 11 / 11 | 11/11 (11/11) | 8/11 (8/11) | `Y`:11 | 11/11 (11/11) | 9/11 (9/11) | 8/11 (8/11) | 11/11 (11/11) |
| `PANTHER:PTHR19300:SF38` | 21 / 15 | 21/21 (15/15) | 21/21 (15/15) | `F`:8, `L`:7, `D`:3, `I`:1, `S`:1, `-`:1 | 20/21 (15/15) | 18/21 (15/15) | 19/21 (14/15) | 21/21 (15/15) |
| `PANTHER:PTHR19300:SF42` | 3 / 3 | 2/3 (2/3) | 2/3 (2/3) | `F`:2, `Y`:1 | 1/3 (1/3) | 1/3 (1/3) | 1/3 (1/3) | 3/3 (3/3) |
| `PANTHER:PTHR19300:SF45` | 21 / 21 | 21/21 (21/21) | 21/21 (21/21) | `F`:21 | 21/21 (21/21) | 21/21 (21/21) | 20/21 (20/21) | 21/21 (21/21) |
| `PANTHER:PTHR19300:SF46` | 3 / 3 | 3/3 (3/3) | 3/3 (3/3) | `I`:3 | 3/3 (3/3) | 3/3 (3/3) | 3/3 (3/3) | 3/3 (3/3) |
| `PANTHER:PTHR19300:SF47` | 21 / 21 | 21/21 (21/21) | 21/21 (21/21) | `F`:21 | 21/21 (21/21) | 21/21 (21/21) | 21/21 (21/21) | 21/21 (21/21) |
| `PANTHER:PTHR19300:SF48` | 3 / 0 | 3/3 (0/0) | 3/3 (0/0) | `L`:3 | 3/3 (0/0) | 3/3 (0/0) | 3/3 (0/0) | 3/3 (0/0) |
| `PANTHER:PTHR19300:SF57` | 44 / 17 | 41/44 (17/17) | 42/44 (17/17) | `I`:13, `L`:13, `H`:5, `Y`:4, `F`:4, `-`:2, `E`:1, `M`:1, `N`:1 | 38/44 (17/17) | 38/44 (15/17) | 38/44 (17/17) | 40/44 (17/17) |
| `PANTHER:PTHR19300:SF60` | 3 / 3 | 3/3 (3/3) | 3/3 (3/3) | `Y`:3 | 3/3 (3/3) | 3/3 (3/3) | 3/3 (3/3) | 3/3 (3/3) |
| `PANTHER:PTHR19300:SF61` | 11 / 6 | 11/11 (6/6) | 11/11 (6/6) | `T`:5, `Y`:3, `V`:1, `I`:1, `F`:1 | 10/11 (6/6) | 11/11 (6/6) | 10/11 (6/6) | 11/11 (6/6) |
| `PANTHER:PTHR19300:SF62` | 4 / 4 | 4/4 (4/4) | 4/4 (4/4) | `I`:4 | 4/4 (4/4) | 4/4 (4/4) | 4/4 (4/4) | 4/4 (4/4) |
| `PANTHER:PTHR19300:SF63` | 3 / 3 | 3/3 (3/3) | 3/3 (3/3) | `Y`:3 | 3/3 (3/3) | 3/3 (3/3) | 3/3 (3/3) | 3/3 (3/3) |
| **Total `PTHR19300`** | **270 / 201** | 263/270 (199/201) | 261/270 (196/201) | `Y`:128, `F`:74, `L`:23, `I`:22, `T`:5, `H`:5, `-`:4, `D`:3, `C`:1, `V`:1, `S`:1, `E`:1, `M`:1, `N`:1 | 257/270 (199/201) | 252/270 (195/201) | 249/270 (194/201) | 230/270 (191/201) |

## 5. Donor-Sugar Gatekeeper Partition (`Tyr285` Column)

Across `PTHR19300`, column 234 (1-based; 0-based 233, corresponding to `Tyr285` in human `P15291` and `Tyr289` in bovine `P08037`) cleanly partitions canonical `UDP-Gal`-utilizing clades from `UDP-GalNAc`-utilizing clades and reveals an independent amphibian `Tyr -> Ile` switch:
- **Vertebrate `B4GALT1` (`SF5`), `B4GALT2` (`SF32`), `B4GALT3` (`SF33`/`SF63`), `B4GALT4` (`SF9`), and Eumetazoan `B4GALT7` (`SF30`)**: dominated by aromatic **`Tyr` or `Phe`** (`SF5`: 18 `Y`, 2 `F`, 1 `C` in `FELCA M3W6V0`; `SF32`: 20/20 `Y`; `SF33`: 23/23 `Y`; `SF63`: 3/3 `Y`; `SF9`: 22/22 aligned `Y`, 1 N-terminally truncated gap `HORSE A0A9L0TB54`; `SF30`: 20 `Y`, 15 `F`).
- **Vertebrate `B4GALT5` (`SF45`) and `B4GALT6` (`SF47`) (`PANTHER:PTN000446823`, 42 leaves)**: 100% invariant **`Phe`** (`21/21` `F` in `SF45` including `Phe271` in `O43286`; `21/21` `F` in `SF47` including `Phe265` in `Q9UBX8`), preserving the bulky aromatic ring while removing the phenolic hydroxyl.
- **Protostomian `PANTHER:PTN002712064` (`SF57`, `SF46`, `SF48`, 36 leaves)**: predominantly aliphatic **`Ile` or `Leu`** across nematodes and insects (`SF46`: 3/3 `I` including `G5EGS9` `Ile267`; nematode `SF57` `PTN008363214`: 3/3 `I` including `Q9GUM2` `Ile257`; insect `SF48` `PTN008363234`: 3/3 `L` including `Q9VAQ8` `Leu217`; insect `SF57` `PTN002712066`: 3/3 `I` including `Q7KN92` `Ile290`), with lineage-specific `His`/`Phe`/`Tyr`/`Met`/`Asn` variants restricted to multi-copy *Daphnia pulex*, *Ixodes scapularis*, and *Helobdella robusta* expansions.
- **Convergent *Xenopus* `SF62` switch (`PANTHER:PTN009037558`, 4 leaves nested inside `PTN002712056`)**: all 4 full-coverage leaves (`XENLA A0A1L8HWR0` `I240`, `XENLA A0A1L8HWV1` `I263`, `XENLA A0A8J1LZZ4` `I203`, `XENTR A0A8J0QUC3` `I244`; `270-323/351` aligned cols) carry **`Ile`** at the `Tyr285` gatekeeper while retaining intact `DVD`, `WGGEDDD`, and `His` catalytic residues, whereas sister *Xenopus* `SF60` (`PTN009037554`, 3/3 `Tyr`) and `SF5` (`PTN009037564`, 3/3 `Tyr`) retain canonical `Tyr`.

## 6. Non-Canonical Catalytic-Site Audit: Clade Substitutions vs Truncated Models

Across all 270 leaves, **236/270 (87.4%)** preserve the complete 7-position catalytic signature (`D248=D`, `D250=D`, `W310=W`, `E313=E`, `D314=D`, `D315=D`, `H343=H`). Of the **34** remaining leaves:
- **24 leaves** have `<250/351` aligned match columns (mostly N- or C-terminally truncated draft gene models with `-` gaps at unsequenced exons, plus the divergent choanoflagellate outgroup `MONBE A9V6J1` at `237/351` cols, which carries `218-DVD-220` and `274-YWGWGRVGEQY-284` in place of `WGGEDDD` followed by C-terminal `CVCV` repeats, and placozoan `TRIAD B3SB15` at `219/351` cols with `FNIPH` aligned to `WEDDH`).
- **10 full-coverage leaves (`>=250/351` aligned cols)** carry genuine non-gap amino-acid substitutions at one or more catalytic columns, including two coherent non-human vertebrate clades with coordinated multi-site active-site degeneration:
  1. **Laurasiatherian `SF34` clade (`PANTHER:PTN001454622`, 3/3 leaves)**: `PIG A0A287AN73` (356 aa, 334 cols: `D208-V209-N210`, `W270/G273/G274/D275`, `E299`), `HORSE A0A9L0S6M6` (355 aa, 290 cols: `D204-V205-N206`, `E299`), and `CANLF A0A8I3NA46` (376 aa, 339 cols: `D224-V225-N226`, `H291`, `G319`) all lost both `Mn2+` ligands (`DVD -> DVN` and `His -> Glu/Gly`), whereas non-placental `SF34` (`ORNAN`, `ANOCA`, `XENLA`, `XENTR`, `ORYLA`, `DANRE`, `LEPOC`, 8/8 leaves) retain canonical `DVD/Y/WEDD/H`.
  2. **Saurian `SF42` clade (`PANTHER:PTN001454618`, 2/2 leaves)**: `CHICK A0A1L1RXH4` (342 aa, 320 cols: `D190-V191-N192`, `D253/E256/T257/D258`, `Y286`) and `ANOCA G1KCZ0` (362 aa, 320 cols: `N196-V197-D198`, `R259/E262/N263/D264`, `G292`) lost `DVD`, `Trp310`, and `His343`, whereas basal actinopterygian `LEPOC W5M4N6` (380 aa, 323 cols) retains intact `DID/Y/WEDD/H`.

| Subfamily | Organism | Accession | Len | Aligned | `D248/V249/D250` | Gate (`Y285`) | `W310/E313/D314/D315` | `H343` | Full-Seq `DxD` / `WGGED` |
|---|---|---|---:|---:|---|---|---|---|---|
| `PANTHER:PTHR19300:SF34` | `PIG` | `UniProtKB:A0A287AN73` | 356 | 334/351 | `D208/V209/N210` | `Y245` | `W270/G273/G274/D275` | `E299` | False / False |
| `PANTHER:PTHR19300:SF34` | `HORSE` | `UniProtKB:A0A9L0S6M6` | 355 | 290/351 | `D204/V205/N206` | `Y241` | `W266/E269/D270/D271` | `E299` | False / False |
| `PANTHER:PTHR19300:SF34` | `CANLF` | `UniProtKB:A0A8I3NA46` | 376 | 339/351 | `D224/V225/N226` | `Y261` | `W286/E289/D290/H291` | `G319` | False / False |
| `PANTHER:PTHR19300:SF5` | `LEPOC` | `UniProtKB:W5N0C5` | 371 | 336/351 | `M210/-/G211` | `Y247` | `W272/E275/D276/D277` | `H305` | False / True |
| `PANTHER:PTHR19300:SF45` | `PIG` | `UniProtKB:A0A1S6M251` | 388 | 334/351 | `D234/V235/D236` | `F271` | `W296/E299/D300/D301` | `Y329` | True / True |
| `PANTHER:PTHR19300:SF38` | `CIOIN` | `UniProtKB:F7BFT5` | 378 | 320/351 | `D230/V231/D232` | `F267` | `W292/E295/D296/D297` | `N325` | True / True |
| `PANTHER:PTHR19300:SF42` | `CHICK` | `UniProtKB:A0A1L1RXH4` | 342 | 320/351 | `D190/V191/N192` | `F228` | `D253/E256/T257/D258` | `Y286` | False / False |
| `PANTHER:PTHR19300:SF42` | `ANOCA` | `UniProtKB:G1KCZ0` | 362 | 320/351 | `N196/V197/D198` | `F234` | `R259/E262/N263/D264` | `G292` | False / False |
| `PANTHER:PTHR19300:SF57` | `CIOIN` | `UniProtKB:F6ZNJ4` | 413 | 313/351 | `D212/V213/D214` | `E249` | `W274/E277/D278/N279` | `H307` | True / False |
| `PANTHER:PTHR19300:SF57` | `BRAFL` | `UniProtKB:A0A9J7LI70` | 349 | 265/351 | `D186/V187/D188` | `L223` | `W248/A251/D252/D253` | `H281` | True / False |

## 7. Pairwise Match-Column Identity Across the 8 Reviewed Proteins

| Protein | `B4GALT1` (`P15291`) | `B4GALT2` (`O60909`) | `B4GALT3` (`O60512`) | `B4GALT4` (`O60513`) | `B4GALT5` (`O43286`) | `B4GALT6` (`Q9UBX8`) | `B4GALT7` (`Q9UBV7`) | `bre-4` (`Q9GUM2`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`B4GALT1` (`P15291`)** | 100.0% (`272`) | 66.5% (`272`) | 57.4% (`272`) | 50.4% (`268`) | 44.6% (`269`) | 41.4% (`268`) | 30.4% (`237`) | 43.0% (`272`) |
| **`B4GALT2` (`O60909`)** | 66.5% (`272`) | 100.0% (`340`) | 49.5% (`305`) | 49.8% (`271`) | 36.3% (`328`) | 36.8% (`323`) | 27.0% (`282`) | 39.5% (`306`) |
| **`B4GALT3` (`O60512`)** | 57.4% (`272`) | 49.5% (`305`) | 100.0% (`310`) | 54.9% (`275`) | 39.8% (`304`) | 40.5% (`299`) | 31.9% (`257`) | 43.8% (`304`) |
| **`B4GALT4` (`O60513`)** | 50.4% (`268`) | 49.8% (`271`) | 54.9% (`275`) | 100.0% (`275`) | 39.3% (`272`) | 40.7% (`273`) | 31.2% (`234`) | 42.6% (`272`) |
| **`B4GALT5` (`O43286`)** | 44.6% (`269`) | 36.3% (`328`) | 39.8% (`304`) | 39.3% (`272`) | 100.0% (`334`) | 73.7% (`327`) | 29.6% (`280`) | 37.4% (`305`) |
| **`B4GALT6` (`Q9UBX8`)** | 41.4% (`268`) | 36.8% (`323`) | 40.5% (`299`) | 40.7% (`273`) | 73.7% (`327`) | 100.0% (`330`) | 29.0% (`279`) | 39.0% (`300`) |
| **`B4GALT7` (`Q9UBV7`)** | 30.4% (`237`) | 27.0% (`282`) | 31.9% (`257`) | 31.2% (`234`) | 29.6% (`280`) | 29.0% (`279`) | 100.0% (`287`) | 27.4% (`259`) |
| **`bre-4` (`Q9GUM2`)** | 43.0% (`272`) | 39.5% (`306`) | 43.8% (`304`) | 42.6% (`272`) | 37.4% (`305`) | 39.0% (`300`) | 27.4% (`259`) | 100.0% (`308`) |

