# Non-Circular Sequence, Active-Site, and Domain-Architecture Survey of `PANTHER:PTHR10751`

## 1. Scope & Non-Circularity Guarantee

- **Script**: `interpro/panther/PTHR10751/PTHR10751-bioinformatics/survey_pthr10751.py`
- **Tabular output**: `interpro/panther/PTHR10751/PTHR10751-bioinformatics/member_architectures.tsv` (**497** total proteins: **491** PANTHER 19.0 phylogenetic tree leaves across 81 species and 41 subfamilies + **6** non-reference-proteome reviewed Swiss-Prot entries from `PTHR10751-entries.csv`, achieving **37/37** coverage of `PTHR10751-entries.csv`).
- **Inputs used (100% non-circular)**: PANTHER 19.0 phylogenetic tree topology and 1,665-column MSA (`PANTHER19.0.sqlite`), official subfamily vocabulary (`interpro/panther/panther.obo`), and non-GO UniProtKB sequence/feature records (`DT   ..., sequence version N.`, `FT   DOMAIN` / `ZN_FING` / `TRANSMEM` / `LIPID`, InterPro/Pfam/PROSITE signatures). Zero `*-goa.tsv` files or `DR   GO;` annotations were read.

---

## 2. Core `GB1/RHD3`-Type GTPase Active-Site Conservation (`PTN000079086`, 491 Tree Leaves)

Anchor columns are indexed to canonical human `GBP1` (`UniProtKB:P32455`, `SV=2`, 592 aa):
- **`G1` P-loop / Walker A**: `Gly45` (MSA col `47`, 1-based; 0-based `46`), internal catalytic arginine finger `Arg48` (0-based col `49`), `Gly50` (col `51`), phosphate-coordinating `Lys51` (col `52`), and `Mg2+`-coordinating `Ser52` (col `53`).
- **`G2` Switch I**: `His74-Thr75-Lys76` (cols `75`-`77`; `His74`/`Lys76` position the nucleophilic water during the second `GDP -> GMP` cleavage unique to `GBP1`, whereas `Thr75` coordinates `Mg2+` and the gamma-phosphate).
- **`G3` Switch II**: `Asp97-Thr98-Glu99-Gly100` (`DxxG`, cols `101`-`104`).
- **`G4` `RD` guanine-specificity cap**: `Thr181-Leu182-Arg183-Asp184` (cols `173`-`176`), where `Arg183-Asp184` (`RD` motif) replaces the canonical `NKxD` motif of Ras-like GTPases to recognize the guanine base.

### Family-Wide Conservation Summary (491 PANTHER 19.0 Tree Leaves)
- **Aligned Walker A catalytic `Lys` (`GBP1` `Lys51`, col `52`)**: retained in **464/491 (94.5%)** leaves.
  - Of the **27** leaves lacking aligned `Lys` at col `52`, **25** are N-terminally truncated proteome predictions with alignment gaps (`-`) across `G1` (plus `A7RPM0` in `NEMVE` `SF29`, which retains an unaligned `GxxxxGKS` motif in its full sequence), and only **2** carry genuine point substitutions at the aligned P-loop `Lys` position: `H3GYM2` (PHYRM, `PANTHER:PTHR10751:SF2`, `A4`), `A0A061E3J7` (THECC, `PANTHER:PTHR10751:SF2`, `E41`). Crucially, **zero of the 41 PANTHER subfamilies** wholly lack the Walker A `Lys` (every subfamily has majority `Lys` retention).
- **Internal P-loop `Arg` finger (`GBP1` `Arg48`, col `49`)**: `Arg` in **430/491 (87.6%)** leaves; `His` in **20/491** leaves (including **11/11** eutherian `RNF112` `SF1` orthologs such as human `His179` and mouse `His202`, plus **3/3** bryophyte `SF123` leaves), and `Leu` in **3/3** angiosperm `SF120` pseudo-GTPase `GBPL1` leaves (including *Arabidopsis* `F4I2I5` `Leu50`).
- **`G4` `RD` guanine-base specificity dyad (`GBP1` `Arg183-Asp184`, cols `175`-`176`)**: intact `RD` in **434/491 (88.4%)** leaves across GBPs, atlastins, `RNF112`/neurolastins, and plant `GBPL`s.

---

## 3. Focal Reference & Control Proteins (Verified Sequence Versions & Coordinates)

| Accession | Gene (Organism) | `SV` | Length (aa) | Subfamily | `G1` P-loop (`G..R/H..KS`) | `G2` Switch I | `G3` Switch II | `G4` `RD` Cap | Accessory Architecture |
|---|---|---:|---:|---|---|---|---|---|---|
| `UniProtKB:P32455` | `GBP1` (Homo sapiens) | `2` | 592 | `PANTHER:PTHR10751:SF113` | `G45..R48..K51S52` | `HTK(T75)` | `D97..G100` | `R183/D184` | RING=False, TM2=False, CaaX=True (`CTIS`) |
| `UniProtKB:P32456` | `GBP2` (Homo sapiens) | `3` | 591 | `PANTHER:PTHR10751:SF112` | `G45..R48..K51S52` | `HTK(T75)` | `D97..G100` | `R181/D182` | RING=False, TM2=False, CaaX=True (`CNIL`) |
| `UniProtKB:Q9H0R5` | `GBP3` (Homo sapiens) | `3` | 595 | `PANTHER:PTHR10751:SF96` | `G45..R48..K51S52` | `HTK(T75)` | `D97..G100` | `R181/D182` | RING=False, TM2=False, CaaX=False (`KLKI`) |
| `UniProtKB:Q96PP9` | `GBP4` (Homo sapiens) | `2` | 640 | `PANTHER:PTHR10751:SF17` | `G60..R63..K66S67` | `ETK(T90)` | `D112..G115` | `R196/D197` | RING=False, TM2=False, CaaX=False (`GSRI`) |
| `UniProtKB:Q96PP8` | `GBP5` (Homo sapiens) | `1` | 586 | `PANTHER:PTHR10751:SF40` | `G45..R48..K51S52` | `HTK(T75)` | `D97..G100` | `R181/D182` | RING=False, TM2=False, CaaX=True (`CVLL`) |
| `UniProtKB:Q6ZN66` | `GBP6` (Homo sapiens) | `1` | 633 | `PANTHER:PTHR10751:SF117` | `G45..R48..K51S52` | `ETK(T75)` | `D97..G100` | `R181/D182` | RING=False, TM2=False, CaaX=False (`KLPF`) |
| `UniProtKB:Q8N8V2` | `GBP7` (Homo sapiens) | `2` | 638 | `PANTHER:PTHR10751:SF92` | `G45..R48..K51S52` | `ETK(T75)` | `D97..G100` | `R181/D182` | RING=False, TM2=False, CaaX=False (`KIIS`) |
| `UniProtKB:Q8WXF7` | `ATL1` (Homo sapiens) | `1` | 558 | `PANTHER:PTHR10751:SF15` | `G74..R77..K80S81` | `ETT(T120)` | `D146..G149` | `R217/D218` | RING=False, TM2=True, CaaX=False (`KKKM`) |
| `UniProtKB:Q8NHH9` | `ATL2` (Homo sapiens) | `2` | 583 | `PANTHER:PTHR10751:SF42` | `G101..R104..K107S108` | `ETT(T147)` | `D173..G176` | `R244/D245` | RING=False, TM2=True, CaaX=False (`LKTD`) |
| `UniProtKB:Q6DD88` | `ATL3` (Homo sapiens) | `1` | 541 | `PANTHER:PTHR10751:SF32` | `G67..R70..K73S74` | `ETT(T116)` | `D142..G145` | `R213/D214` | RING=False, TM2=True, CaaX=False (`KKAQ`) |
| `UniProtKB:Q9VC57` | `atl` (Drosophila melanogaster) | `1` | 541 | `PANTHER:PTHR10751:SF29` | `G45..R48..K51S52` | `DTT(T95)` | `D121..G124` | `R192/D193` | RING=False, TM2=True, CaaX=False (`VKRS`) |
| `UniProtKB:Q9ULX5` | `RNF112` (Homo sapiens) | `2` | 631 | `PANTHER:PTHR10751:SF1` | `G176..H179..K182S183` | `LAR(A222)` | `D247..D250` | `R318/D319` | RING=True, TM2=False, CaaX=False (`LQEE`) |
| `UniProtKB:Q96DY5` | `Rnf112` (Mus musculus) | `1` | 654 | `PANTHER:PTHR10751:SF1` | `G199..H202..K205S206` | `LTR(T244)` | `D269..D272` | `R340/D341` | RING=True, TM2=False, CaaX=False (`LQEE`) |
| `UniProtKB:F7A2H1` | `RNF112` (Monodelphis domestica) | `3` | 624 | `PANTHER:PTHR10751:SF1` | `G158..R161..K164S165` | `ITK(T205)` | `D230..G233` | `R332/D333` | RING=True, TM2=False, CaaX=False (`EEWD`) |
| `UniProtKB:A0A1L8ERI6` | `rnf112.L` (Xenopus laevis) | `1` | 625 | `PANTHER:PTHR10751:SF1` | `G152..R155..K158S159` | `ITK(T200)` | `D225..G228` | `R296/D297` | RING=True, TM2=False, CaaX=False (`APEK`) |
| `UniProtKB:F4KG14` | `GBPL3` (Arabidopsis thaliana) | `1` | 1082 | `PANTHER:PTHR10751:SF2` | `G77..R80..K83S84` | `CTK(T107)` | `D133..G136` | `R213/D214` | RING=False, TM2=False, CaaX=False (`VTSS`) |
| `UniProtKB:F4ITY5` | `GBPL2` (Arabidopsis thaliana) | `1` | 602 | `PANTHER:PTHR10751:SF81` | `G67..R70..K73S74` | `KTK(T99)` | `D124..G127` | `R200/D201` | RING=False, TM2=True, CaaX=False (`ERSE`) |
| `UniProtKB:F4I2I5` | `GBPL1` (Arabidopsis thaliana) | `1` | 1013 | `PANTHER:PTHR10751:SF120` | `G47..L50..K53S54` | `CNG(N77)` | `D103..L106` | `M181/D182` | RING=False, TM2=False, CaaX=False (`VLRK`) |

---

## 4. Clade-Defining Accessory Architectures & PAINT Node Structural Audit

### 4.1 `PTN000844237` (`Eumetazoa`, 134 leaves: Atlastins vs Vertebrate `RNF112` / Neurolastin `PTN008505137`)
- **Canonical Atlastin Clades (`PTN000844237` minus `PTN008505137`: **97 leaves** across `SF29` `ATLASTIN` [29 in-clade], `SF42` `ATLASTIN-2` [22], `SF15` `ATLASTIN-1` [21], `SF32` `ATLASTIN-3` [19], `SF95` [3], `SF132` [2], and `SF118` [1])**:
  - **69/97 (71.1%)** carry the C-terminal paired aromatic/branched-aliphatic ER transmembrane hairpin + cytosolic amphipathic tail that drives homotypic ER tubule membrane fusion (remaining `28` are C-terminally truncated gene models).
  - **0/97 (0.0%)** carry an N-terminal `C3HC4` RING finger.
- **Vertebrate `RNF112` / Neurolastin Clade (`PTN008505137`, `Euteleostomi`, **37 leaves** across `SF1` [21], `SF136` [8], `SF130` [3], `SF133` [3], `SF127` [2])**:
  - **25/37 (67.6%)** carry an N-terminal `C3HC4` RING-type Zn-finger E3 ubiquitin ligase domain (`Cys57-Cys60-Cys72-His74-Cys77-Cys80-Cys94-Cys97` in human `Q9ULX5`; remaining `12` are N-terminally incomplete `LEPOC`/`ORNAN`/`XENLA` gene models).
  - **2/37** pass the aromatic/branched-aliphatic paired ER transmembrane hairpin detector (only `2/37` unreviewed truncated models `K7EG09` and `W5LXR8` pass the sequence window heuristic; **0/4** reviewed mammalian `RNF112` entries carry experimentally supported `ECO:0000269` `FT   TRANSMEM` features). Although human `Q9ULX5` and mammalian orthologs carry automated `ECO:0000255` sequence-analysis `FT   TRANSMEM` predictions over the C-terminal `547-600` low-complexity Ala/Gly-rich region (>65% Ala+Gly, aromatic+branched <25%), Triton X-114 phase partitioning proved that `RNF112` separates into the aqueous phase as a peripheral endosomal membrane protein rather than spanning the ER bilayer (`PMID:26212327`).
  - **Eutherian-Stem Catalytic Attenuation within `SF1`**: All **26** non-eutherian `PTN008505137` leaves—spanning spotted gar (`W5LXP5`), *Xenopus* (`A0A1L8ERI6`, `F7DSK6`), *Anolis* (`H9GCA4`), platypus (`F7DQ87`, `F7EN88`), and marsupial opossum (`F7A2H1`)—predominantly retain the canonical internal P-loop arginine finger (**23/26** `Arg` at col `49`), Switch I `Thr`, and Switch II `DxxG`. At the **Eutheria** stem, **11/11 (100%)** placental-mammal `SF1` orthologs replaced the internal `Arg` finger with `His` (`His179` in human `Q9ULX5`; `His202` in mouse `Q96DY5`) and Switch II `DxxG` with `DTGD` (`Asp250` in `Q9ULX5`), while Catarrhini primates (`Q9ULX5`, `A0A2J8J751`, `G3QFE4`, `F6UR67`) additionally substituted Switch I `Thr -> Ala222` (whereas mouse `Q96DY5` and rat `O70418` retain `Thr245`/`Thr222`).

### 4.2 Mammalian Guanylate-Binding Protein Clades (`PTN000079228`, `PTN002473404`, `PTN000844331`, `PTN002473414`)
- **0/84** mammalian GBP leaves under `PTN000079228` (40) or `PTN002473404` (44) carry transmembrane helices or RING domains.
- **`PTN000844331` (`Eutheria` `SF40` `GBP5`, 8 leaves)**: **8/8 (100%)** retain a canonical C-terminal geranylgeranylation `CaaX` motif (`CVLL` in human `Q96PP8`, chimp, gorilla, macaque; `CVIS` in cow `Q2NL26`; `CILL` in pig; `CIIL` in horse; `CLLL` in cat; plus `CIII` in Murinae `GBP5` `Q8CFB4`/`B2GV87` outside or sister in `SF40`), and **8/8** retain intact `G1` `Arg48`/`Lys51`/`Ser52`, `G2` `His74-Thr75-Lys76`, `G3` `DTEG`, and `G4` `TLRD`. Notably, despite conserving `His74`/`Lys76`, `GBP5` hydrolyzes `GTP -> GDP` only and cannot produce `GMP` (`PMID:20180847`).
- **`PTN002473414` (`Euarchontoglires` `SF112` `GBP2`, 6 leaves)**: **6/6 (100%)** retain a C-terminal geranylgeranylation `CaaX` motif (`CNIL` in human `P32456`, chimp, gorilla, macaque; `CTIL` in mouse `Q9Z0E6` and rat `Q91ZP9`) and **6/6** retain intact catalytic motifs.
- **`PTN000079228` (`Mammalia` `GBP1`/`GBP2`/`GBP3`/`GBP5`/`SF102`, 40 leaves)**: **31/40 (77.5%)** carry a C-terminal `CaaX` motif (`GBP1` `SF113` `CTIS` with unique polybasic `584-RRRKACTIS-592` LPS-binding patch; `GBP2` `SF112` `CNIL`/`CTIL`/`CSIL`; `GBP5` `SF40` `CVLL`/`CVIS`/`CILL`/`CIIL`/`CLLL`; `SF102` `CTIN`; and Murinae `SF96` `CIII`/`CTIS`). Exactly **9/40** leaves secondarily lost the `CaaX` cysteine (`F7D8W6` (HORSE, `PANTHER:PTHR10751:SF112`, tail `HSSL`), `Q9H0R5` (HUMAN, `PANTHER:PTHR10751:SF96`, tail `KLKI`), `H2PZC8` (PANTR, `PANTHER:PTHR10751:SF96`, tail `KLKI`), `G3S1W5` (GORGO, `PANTHER:PTHR10751:SF96`, tail `KLKI`), `A0A1D5R407` (MACMU, `PANTHER:PTHR10751:SF96`, tail `KLKI`), `D3ZJ56` (RAT, `PANTHER:PTHR10751:SF96`, tail `ESTV`), `E1B7Z4` (BOVIN, `PANTHER:PTHR10751:SF96`, tail `EGDS`), `F6XDZ9` (MONDO, `PANTHER:PTHR10751:SF96`, tail `KLKF`), `A0A6I8NV33` (ORNAN, `PANTHER:PTHR10751:SF96`, tail `TIQQ`)), notably Catarrhini `GBP3` (`Q9H0R5` `591-HKLKI-595`), which arises from a primate `GBP1`/`GBP3` gene conversion/C-terminal divergence event.
- **`PTN002473404` (`Mammalia` `GBP4`/`GBP6`/`GBP7`/murine `Gbp3`, 44 leaves across `SF117` [25], `SF92` [10], `SF56` [4], `SF17` [3], `SF128` [2])**: **0/44 (0.0%)** carry a C-terminal `CaaX` prenylation motif (including both Murinae PAINT seeds `Q61107` tail `TQEGS` and `Q91Z40` tail `KMKSS`, as well as human `GBP4` `Q96PP9` `GGPNE`, `GBP6` `Q6ZN66` `KMLSS`, and `GBP7` `Q8N8V2` `KLLSS`), and Switch I `His74` is replaced by `Glu` (`ETK`/`ETR`) across `GBP4`/`GBP6`/`GBP7`.

### 4.3 Plant `GBPL` Clades (e.g., *Arabidopsis thaliana* `GBPL1`/`GBPL2`/`GBPL3`, Distinct from Plant `RHD3`)
- Plant ER-fusogenic `RHD3` GTPases are classified outside `PTHR10751`; the plant members inside `PTHR10751` belong to the **GBP-like (`GBPL`)** radiation (`SF2`, `SF81`, `SF120`, `SF94`, `SF123`), all of which lack `CaaX` isoprenylation motifs (`0` `CaaX`). Within *Arabidopsis thaliana*, nuclear-envelope/condensate `GBPL3` (`F4KG14`, `SF2`, 1,082 aa; `TM2=False`) and membrane-anchored `GBPL2` (`F4ITY5`, `SF81`, 602 aa; `TM2=True`) retain the full `G1` `Arg` finger (`Arg80` / `Arg70`) + `Lys-Ser` + Switch I `Thr` + Switch II `DxxG` + `G4` `RD` catalytic machinery, whereas `GBPL1` (`F4I2I5`, `SF120`, 1,013 aa; `TM2=False`) substitutes the internal `Arg` finger to `Leu50` (`G47..L50..K53S54`), Switch I `Thr` to `Asn77`, Switch II `Gly` to `Leu106`, and `G4` `Arg` to `Met181` (`M181/D182`), acting as a pseudo-GTPase negative regulator of `GBPL3` defense condensates.

---

## 5. Per-Subfamily Inventory Across All 41 PANTHER 19.0 Subfamilies (491 Leaves)

| Subfamily ID | Official PANTHER Name | Leaves | `G1` `Lys51` | `G1` `Arg48` (`R` / `H`) | `G4` `RD` | N-term `C3HC4` RING | C-term Paired TM2 | C-term `CaaX` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `PANTHER:PTHR10751:SF2` | GUANYLATE-BINDING PROTEIN | 133 | 118/133 | 106 R / 5 H | 106/133 | 0/133 | 0/133 | 13/133 |
| `PANTHER:PTHR10751:SF81` | GUANYLATE-BINDING FAMILY PROTEIN | 52 | 51/52 | 51 R / 0 H | 51/52 | 0/52 | 44/52 | 0/52 |
| `PANTHER:PTHR10751:SF29` | ATLASTIN | 34 | 32/34 | 31 R / 0 H | 27/34 | 0/34 | 13/34 | 0/34 |
| `PANTHER:PTHR10751:SF117` | GUANYLATE-BINDING PROTEIN 6 | 25 | 23/25 | 22 R / 1 H | 22/25 | 0/25 | 0/25 | 0/25 |
| `PANTHER:PTHR10751:SF96` | GUANYLATE-BINDING PROTEIN 3 | 25 | 25/25 | 25 R / 0 H | 24/25 | 0/25 | 0/25 | 11/25 |
| `PANTHER:PTHR10751:SF42` | ATLASTIN-2 | 22 | 22/22 | 22 R / 0 H | 22/22 | 0/22 | 20/22 | 0/22 |
| `PANTHER:PTHR10751:SF1` | RING FINGER PROTEIN 112 | 21 | 21/21 | 10 R / 11 H | 21/21 | 17/21 | 2/21 | 0/21 |
| `PANTHER:PTHR10751:SF15` | ATLASTIN-1 | 21 | 21/21 | 21 R / 0 H | 20/21 | 0/21 | 20/21 | 0/21 |
| `PANTHER:PTHR10751:SF32` | ATLASTIN-3 | 19 | 19/19 | 19 R / 0 H | 19/19 | 0/19 | 17/19 | 0/19 |
| `PANTHER:PTHR10751:SF112` | GUANYLATE-BINDING PROTEIN 2 | 10 | 10/10 | 10 R / 0 H | 10/10 | 0/10 | 0/10 | 9/10 |
| `PANTHER:PTHR10751:SF125` | GUANYLATE-BINDING PROTEIN_ATLASTIN C-TERMINAL DOMAIN-CONTAINING PROTEIN | 10 | 9/10 | 9 R / 0 H | 10/10 | 0/10 | 10/10 | 0/10 |
| `PANTHER:PTHR10751:SF92` | GUANYLATE-BINDING PROTEIN 7 | 10 | 10/10 | 10 R / 0 H | 10/10 | 0/10 | 0/10 | 0/10 |
| `PANTHER:PTHR10751:SF100` | GUANYLATE BINDING PROTEIN 1 ISOFORM X1-RELATED | 8 | 7/8 | 7 R / 0 H | 8/8 | 0/8 | 0/8 | 2/8 |
| `PANTHER:PTHR10751:SF136` | RING FINGER PROTEIN 112-LIKE | 8 | 8/8 | 7 R / 0 H | 7/8 | 2/8 | 0/8 | 0/8 |
| `PANTHER:PTHR10751:SF40` | GUANYLATE-BINDING PROTEIN 5 | 8 | 8/8 | 8 R / 0 H | 8/8 | 0/8 | 0/8 | 8/8 |
| `PANTHER:PTHR10751:SF134` | GUANYLATE-BINDING PROTEIN 1 | 7 | 6/7 | 6 R / 0 H | 7/7 | 0/7 | 0/7 | 0/7 |
| `PANTHER:PTHR10751:SF94` | OS02G0307000 PROTEIN | 6 | 5/6 | 5 R / 0 H | 5/6 | 0/6 | 0/6 | 0/6 |
| `PANTHER:PTHR10751:SF131` | GUANYLATE BINDING PROTEIN 1, INTERFERON-INDUCIBLE | 5 | 5/5 | 5 R / 0 H | 5/5 | 0/5 | 0/5 | 5/5 |
| `PANTHER:PTHR10751:SF97` | GUANYLATE-BINDING PROTEIN 5-LIKE | 5 | 5/5 | 5 R / 0 H | 5/5 | 0/5 | 0/5 | 0/5 |
| `PANTHER:PTHR10751:SF105` | CASPASE RECRUITMENT DOMAIN-CONTAINING PROTEIN 8 ISOFORM X1-RELATED | 4 | 4/4 | 4 R / 0 H | 3/4 | 0/4 | 0/4 | 0/4 |
| `PANTHER:PTHR10751:SF129` | GB1_RHD3-TYPE G DOMAIN-CONTAINING PROTEIN | 4 | 3/4 | 3 R / 0 H | 4/4 | 0/4 | 0/4 | 0/4 |
| `PANTHER:PTHR10751:SF137` | GUANYLATE-BINDING PROTEIN 1 | 4 | 3/4 | 3 R / 0 H | 3/4 | 0/4 | 0/4 | 0/4 |
| `PANTHER:PTHR10751:SF41` | GB1_RHD3-TYPE G DOMAIN-CONTAINING PROTEIN | 4 | 4/4 | 4 R / 0 H | 4/4 | 0/4 | 0/4 | 0/4 |
| `PANTHER:PTHR10751:SF56` | GUANYLATE-BINDING PROTEIN 3 | 4 | 4/4 | 4 R / 0 H | 3/4 | 0/4 | 0/4 | 0/4 |
| `PANTHER:PTHR10751:SF113` | GUANYLATE-BINDING PROTEIN 1 | 3 | 3/3 | 3 R / 0 H | 3/3 | 0/3 | 0/3 | 3/3 |
| `PANTHER:PTHR10751:SF120` | GUANYLATE-BINDING FAMILY PROTEIN | 3 | 3/3 | 0 R / 0 H | 0/3 | 0/3 | 0/3 | 0/3 |
| `PANTHER:PTHR10751:SF123` | GB1_RHD3-TYPE G DOMAIN-CONTAINING PROTEIN | 3 | 3/3 | 0 R / 3 H | 0/3 | 0/3 | 0/3 | 0/3 |
| `PANTHER:PTHR10751:SF124` | GUANYLATE-BINDING FAMILY PROTEIN-RELATED | 3 | 3/3 | 3 R / 0 H | 3/3 | 0/3 | 0/3 | 0/3 |
| `PANTHER:PTHR10751:SF130` | RING FINGER PROTEIN 112-LIKE | 3 | 3/3 | 1 R / 0 H | 0/3 | 3/3 | 0/3 | 0/3 |
| `PANTHER:PTHR10751:SF133` | RING FINGER PROTEIN 112 ISOFORM X1 | 3 | 3/3 | 3 R / 0 H | 3/3 | 2/3 | 0/3 | 0/3 |
| `PANTHER:PTHR10751:SF17` | GUANYLATE-BINDING PROTEIN 4 | 3 | 3/3 | 3 R / 0 H | 3/3 | 0/3 | 0/3 | 0/3 |
| `PANTHER:PTHR10751:SF95` | GUANYLATE-BINDING PROTEIN 4-LIKE ISOFORM X1 | 3 | 3/3 | 3 R / 0 H | 2/3 | 0/3 | 3/3 | 0/3 |
| `PANTHER:PTHR10751:SF102` | GB1_RHD3-TYPE G DOMAIN-CONTAINING PROTEIN | 2 | 1/2 | 1 R / 0 H | 1/2 | 0/2 | 0/2 | 2/2 |
| `PANTHER:PTHR10751:SF109` | GB1_RHD3-TYPE G DOMAIN-CONTAINING PROTEIN | 2 | 2/2 | 2 R / 0 H | 2/2 | 0/2 | 0/2 | 0/2 |
| `PANTHER:PTHR10751:SF118` | GUANYLATE-BINDING FAMILY PROTEIN | 2 | 2/2 | 2 R / 0 H | 2/2 | 0/2 | 1/2 | 0/2 |
| `PANTHER:PTHR10751:SF121` | GUANYLATE-BINDING PROTEIN, PUTATIVE-RELATED | 2 | 2/2 | 2 R / 0 H | 2/2 | 0/2 | 0/2 | 0/2 |
| `PANTHER:PTHR10751:SF126` | GUANYLATE BINDING PROTEIN 4 | 2 | 2/2 | 2 R / 0 H | 1/2 | 0/2 | 0/2 | 0/2 |
| `PANTHER:PTHR10751:SF127` | RING FINGER PROTEIN 112 | 2 | 2/2 | 2 R / 0 H | 2/2 | 1/2 | 0/2 | 0/2 |
| `PANTHER:PTHR10751:SF128` | GUANYLATE-BINDING PROTEIN 7 | 2 | 2/2 | 2 R / 0 H | 2/2 | 0/2 | 0/2 | 0/2 |
| `PANTHER:PTHR10751:SF132` | ATLASTIN GTPASE 2 | 2 | 2/2 | 2 R / 0 H | 2/2 | 0/2 | 2/2 | 0/2 |
| `PANTHER:PTHR10751:SF135` | GUANYLATE BINDING PROTEIN FAMILY MEMBER 6 | 2 | 2/2 | 2 R / 0 H | 2/2 | 0/2 | 0/2 | 0/2 |
