# Bioinformatics Survey of PANTHER Family `PTHR15486` (`ANCIENT UBIQUITOUS PROTEIN`)

## Non-Circularity & Data Source

`analyze.py` reads **exclusively** `.cache/panther_release/PANTHER19.0.sqlite` (the PANTHER 19.0 Newick/NHX phylogenetic tree, 472-column HMM match-state alignment, node/subfamily table, and full-length leaf FASTA sequences). Zero GOA rows, zero PAINT assertions, and zero UniProt functional descriptions or `FT` feature lines are read. All residue coordinates are mapped directly from the 472-column PANTHER HMM alignment onto full-length leaf sequences (`survey.tsv`, `517` leaves across `33` subfamilies and `63` species).

---

## 1. Paraphyletic Tree Topology and Major Clade Partition

At the Eukaryota speciation root `PTN000397937` (`517` leaves), `PTHR15486` splits into two sister lineages with Divergent domain architectures and molecular functions:

1. **Eumetazoan `AUP1` clade (`PTN001036063`, `26` leaves across `25` animal species)**: All `26` metazoan leaves are assigned to `PTHR15486:SF96`. However, `PTHR15486:SF96` (`81` leaves total, rooted at `PTN000397937`) is **paraphyletic**: alongside the `26` Eumetazoan `AUP1` leaves, PANTHER assigns `55` land-plant leaves (`41` in the `RAM2` clade `PTN001810488`, `13` basal bryophyte/lycophyte GPATs, and `1` gymnosperm leaf) to `PTHR15486:SF96` because nested angiosperm subfamilies relabel interior branches.
2. **Embryophyta land-plant `GPAT` radiation (`PTN000772335`, `491` leaves across `38` plant species and all `33` subfamilies)**: Comprises `13` basal bryophyte/lycophyte leaves plus two deep vascular-plant (`Tracheophyta`) duplication sister clades:
   - **Tracheophyta Branch A (`PTN007649196`, `268` leaves across `18` subfamilies)**: Encompasses mitochondrial `GPAT1`–`GPAT3` (`201` leaves, including `PTHR15486:SF0`, `SF51`, `SF56`, `SF60`, `SF62`) and suberin-biosynthetic `GPAT5`/`GPAT7` (`PTN000772349`, `67` leaves across `SF54`, `SF74`, `SF78`, `SF80`, `SF84`).
   - **Tracheophyta Branch B (`PTN007649113`, `210` leaves)**: Encompasses `7` basal gymnosperm leaves (`PTN007649190`), the cutin-biosynthetic `GPAT4`/`GPAT6`/`GPAT8` clade (`PTN000772355`, `112` leaves across `SF45`, `SF49`, `SF61`, `SF70`, `SF73`, `SF88`, `SF92`, `SF95`; angiosperm 3-seed MRCA `PTN002496089` covers `111` leaves), and the arbuscular-mycorrhizal `RAM2` (*GPAT*2-MAG) clade (`PTN001810488`, `91` leaves across `SF67`, `SF76`, `SF83`, `SF91`, `SF93`, and plant `SF96`).

| Major Clade (PANTHER 19.0 Node) | Total Leaves (`OK` Models) | PlsC `HxxxxD` Dyad (`col 286,291`) | PlsC Block III `EGTR` (`col 350-352,355`) | Full PlsC Site (`H+[RK]+D+EGTR`) | N-term HAD Domain (`>=80` cols) | Intact HAD Tetrad (`D+D+K+D`) | CUE Motif | G2BR Helix | N-term Hairpin `PVG` | Mean Hydrophobic Windows (`>=1.6`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Eumetazoa_AUP1` (`PTN001036063`) | 26 (24) | 24 (92.3%) | **0 (0.0%)** | **0 (0.0%)** | 1* (3.8%) | **0 (0.0%)** | **20 (76.9%)** | **22 (84.6%)** | **16 (61.5%)** | 2.17 |
| `Embryophyta` Basal Bryophytes/Lycophytes | 13 (13) | 13 (100.0%) | 13 (100.0%) | 13 (100.0%) | 13 (100.0%) | **9 (69.2%)** | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 3.31 |
| `Tracheophyta` Branch A: `GPAT1–3` (`PTN007649196` non-`GPAT5/7`) | 201 (194) | 199 (99.0%) | 200 (99.5%) | 198 (98.5%) | 196 (97.5%) | **0 (0.0%)** | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2.96 |
| `Tracheophyta` Branch A: `GPAT5/7` (`PTN000772349`) | 67 (64) | 65 (97.0%) | 61 (91.0%) | 61 (91.0%) | 65 (97.0%) | **0 (0.0%)** | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2.89 |
| `Tracheophyta` Branch B: Basal Gymnosperm (`PTN007649190`) | 7 (7) | 7 (100.0%) | 7 (100.0%) | 7 (100.0%) | 7 (100.0%) | **7 (100.0%)** | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2.71 |
| `Tracheophyta` Branch B: `GPAT4/6/8` (`PTN000772355`) | 112 (105) | 106 (94.6%) | 106 (94.6%) | 104 (92.9%) | 109 (97.3%) | **100 (89.3%)** | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2.73 |
| `Tracheophyta` Branch B: `RAM2` (`PTN001810488`) | 91 (85) | 89 (97.8%) | 86 (94.5%) | 85 (93.4%) | 88 (96.7%) | **72 (79.1%)** | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2.58 |

*\*The single `Eumetazoa_AUP1` leaf aligning across the N-terminal columns (`PRIPA` `A0A2A6BJA7`, `1302` aa) is a `CHIMERIC_FUSION_GENE_MODEL` carrying an unrelated N-terminal gene prediction (`HAD_motif1 = -----`).*

---

## 2. PlsC Acyltransferase Active Site: Intact Across Land Plants vs Degenerate Block III G3P Pocket in Metazoan `AUP1`

Anchored on *Arabidopsis thaliana* `GPAT4` (`UniProtKB:Q9LMM0`, `503` aa), canonical PlsC acyltransferases require both the Block I catalytic motif `H311-R312-X-X-X-D316` (`MSA cols 286, 287, 291`; general-base His oriented by Asp plus basic Arg/Lys) and the Block III glycerol-3-phosphate (G3P) phosphate-binding pocket `E375-G376-T377-X-X-R380` (`CPEGTTCR`, `MSA cols 350, 351, 352, 355`).

- **Land-plant GPAT clades (`PTN000772335`, `491` leaves)**: Across Embryophyta, **`468 / 491` (`95.3%`)** of all leaves—and **`454 / 468` (`97.0%`)** of non-truncated (`OK`) gene models—simultaneously retain `H311`, `R312` (`R`/`K`), `D316`, `E375`, `G376`, `T377`, and `R380`. Every reviewed plant exemplar carries the intact PlsC catalytic apparatus: `Q9LMM0` (`GPAT4`: `H311, R312, D316` in `HRTALD`; `E375, G376, T377, R380` in `CPEGTTCR`), `O80437` (`GPAT6`: `H313, R314, D318`; `E377, G378, T379, R382`), `Q5XF03` (`GPAT8`: `H310, R311, D315`; `E374, G375, T376, R379`), `Q9SHJ5` (`GPAT1`: `H403, R404, D408` in `HRTLLD`; `E467, G468, T469, R472` in `CPEGTTCR`), and `Q9CAY3` (`GPAT5`: `H300, R301, D305` in `HRTLMD`; `E364, G365, T366, R369` in `CPEGTTCR`).
- **Eumetazoan `AUP1` pseudo-acyltransferase clade (`PTN001036063`, `26` leaves)**: Crucially, metazoan `AUP1` did **not** lose the Block I histidine or aspartate—`24 / 26` (`92.3%`) still carry `H` and `D` (`HVTPFD` at `H96`–`D101` in human `Q9Y679`, mouse `P70295`, and rat `A1L134`; `HVTHFD` at `H93`–`D98` in zebrafish `Q6PBN5`), although `23 / 26` substituted the conserved basic `R312` residue to hydrophobic `V` (`V97` in mammals, `V94` in zebrafish). Instead, catalytic inactivation of metazoan `AUP1` is driven by complete degeneration of the Block III G3P-binding pocket: **`0 / 26` (`0.0%`)** of Eumetazoan `AUP1` proteins retain the `EGTR` G3P-coordinating motif (`FPEEATNG` in human `Q9Y679`, mouse `P70295`, and rat `A1L134` with `G376->E162`, `T377->A164`, and `R380->G167`; `FPEETTNG` in zebrafish `Q6PBN5` with `G376->E161` and `R380->G166`). Not a single metazoan `AUP1` leaf (`0 / 26`) retains the essential G3P-phosphate-coordinating arginine (`MSA col 355`).

---

## 3. N-Terminal HAD-Like Phosphatase Active Site: Ancestral in Land Plants, Lost Once at `PTN007649196`

Anchored on *A. thaliana* `GPAT4` (`UniProtKB:Q9LMM0`), the N-terminal haloacid dehalogenase (HAD)-like 2-lysophosphatidic acid phosphatase domain requires four conserved catalytic residues (following the plant GPAT HAD motif nomenclature of Yang et al., *PNAS* 2010 / *Plant Physiol.* 2012): Motif I `D27` (nucleophile, `MSA col 11`) and `D29` (general acid/base, `MSA col 13`) within `DXDX[TV]` (`DLDGT`), together with the first Lys `K178` (oxyanion stabilizer, `MSA col 156`) and first Asp `D197` ($\mathrm{Mg}^{2+}$ ligand, `MSA col 172`) in Motif III.

- **Retained in basal Embryophyta and Tracheophyta Branch B (`PTN007649113`)**: The complete `D27 + D29 + K178 + D197` tetrad is conserved in **`9 / 13` (`69.2%`)** basal bryophyte/lycophyte GPATs and **`179 / 210` (`85.2%`)** of Tracheophyta Branch B `PTN007649113` (`173 / 197 = 87.8%` of `OK` gene models), spanning basal gymnosperms (`7 / 7`), the cutin-biosynthetic `GPAT4`/`GPAT6`/`GPAT8` clade `PTN000772355` (`100 / 112`, including `Q9LMM0` `D27/D29/K178/D197`, `O80437` `D29/D31/K178/D200`, and `Q5XF03` `D27/D29/K177/D196`), and the `RAM2` clade `PTN001810488` (`72 / 91`).
- **Single clade-wide catalytic loss at Tracheophyta Branch A (`PTN007649196`, `268` leaves)**: Across all `268` leaves under `PTN007649196`, **`0 / 268` (`0.0%`)** retain the intact `D27 + D29 + K178 + D197` HAD phosphatase tetrad, even though **`261 / 268` (`97.4%`)** still retain the ~210-aa N-terminal pseudo-phosphatase structural fold (`>=80` aligned match columns in `cols 0..210`). In fact, **`0 / 268` (`0.0%`)** simultaneously retain even the three catalytic aspartates (`D27 + D29 + D197`) independent of `MSA col 156`. Specifically:
  - In suberin-biosynthetic `GPAT5` (`UniProtKB:Q9CAY3`, `PTHR15486:SF80`), Motif I `DLDGT` is mutated to `EFEGT` (`E16`, `E18`), the first Lys in Motif III is replaced by `V167`, and the first Asp in Motif III is replaced by `K182`.
  - In mitochondrial `GPAT1` (`UniProtKB:Q9SHJ5`, `PTHR15486:SF0`), Motif I retains `DIDGV` (`D109`, `D111`) and `261-KHKS-264` places `K263` immediately N-terminal to `MSA col 156` (`S264`), leaving substitution of the first Asp in Motif III by `S283` (`D197 -> S283`) as its decisive active-site loss (`PMID:22864585`); in mitochondrial `GPAT2` (`UniProtKB:Q9FZ22`, `PTHR15486:SF62`), Motif I is mutated to `NVEGA` (`N56`, `E58`) and the first Asp in Motif III is substituted by `S221`.
- **Domain absent in Eumetazoan `AUP1` (`PTN001036063`, `26` leaves)**: **`0 / 26` (`0.0%`)** of metazoan `AUP1` proteins carry the N-terminal HAD domain; all canonical metazoan `AUP1` sequences begin directly with the N-terminal monotopic hairpin (`aa 1–60`) followed immediately by the PlsC pseudo-acyltransferase core.

---

## 4. Eumetazoa-Exclusive `CUE` Domain, `G2BR` Helix, Monotopic Hairpin, and Truncated Gene Models

- **C-terminal `CUE` and `G2BR` domains are 100% exclusive to Eumetazoan `AUP1` (`PTN001036063`)**: Scanning full-length leaf sequences downstream of the 472-column PlsC HMM alignment detects the internal `CUE` ubiquitin-binding motif in **`20 / 26` (`76.9%`)** Eumetazoan `AUP1` leaves (plus `1` N-terminally spliced partial `CUE` in horse `F7AKF8`) and the C-terminal `G2BR` amphipathic `UBE2G2`-binding helix in **`22 / 26` (`84.6%`, `22 / 24 = 91.7%` of `OK` models)**—including human `Q9Y679` (`CUE 306–334`, `G2BR 385–400`), mouse `P70295` (`CUE 306–334`, `G2BR 385–400`), rat `A1L134` (`CUE 306–334`, `G2BR 385–400`), and zebrafish `Q6PBN5` (`CUE 314–342`, `G2BR 395–410`)—versus **`0 / 491` (`0.0%`)** across all land-plant GPATs.
- **Membrane hydropathy and monotopic hairpin vs multi-pass transmembrane topology**: All full-length family members are integral/monotopic membrane proteins (`max_kd19 >= 2.0`), but Eumetazoan `AUP1` carries the conserved N-terminal `YAP[VIG]G` / `YLPFG` proline-knot monotopic hairpin motif (`16 / 26` strict regex hits; `mean n_hydro_seg19 = 2.17`; `0 / 491` in Embryophyta), whereas land-plant GPATs lack the `PVG` hairpin motif and contain multiple transmembrane helices (`mean n_hydro_seg19 = 2.58–3.31`).
- **Gene-model artifacts (`25 / 517` leaves, `4.8%`)**: Only `25` leaves carry gene-prediction defects (`17` `TRUNCATED_PLSC_CORE`, `6` `TRUNCATED_NTERM_HAD` alone, `1` `TRUNCATED_CTERM_TAIL` in amphioxus `BRAFL` `A0A9J7KZD3` [`349` aa, truncated mid-`CUE` before `G2BR`], and `1` `CHIMERIC_FUSION_GENE_MODEL` in priapulid `PRIPA` `A0A2A6BJA7` [`1302` aa]). Excluding these `25` fragmented/chimeric database entries sharpens every clade boundary without ambiguity.
