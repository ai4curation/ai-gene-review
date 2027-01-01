# PANTHER:PTHR16267 Bioinformatics Survey (Dof / PIK3AP1 / BANK1 Adaptor Family)

## 1. Dataset, Non-Circular Inputs & Phylogenetic Partition

- **PANTHER 19.0 release tree & MSA** (`.cache/panther_release/PANTHER19.0.sqlite`): `PANTHER:PTHR16267` comprises **49 leaf proteins** across **28 species**, **3 subfamilies** (`PTHR16267:SF11`: **9** leaves; `PTHR16267:SF12`: **21** leaves; `PTHR16267:SF13`: **19** leaves), and **747 profile-HMM match columns**.
- **Swiss-Prot reviewed entries (`PTHR16267-entries.csv`)**: **5 proteins** (5 mapped to PANTHER 19.0 leaves, 0 unmapped: `Q6ZUJ8` (PIK3AP1), `Q80VH0` (Bank1), `Q8NDB2` (BANK1), `Q9DDT2` (PIK3AP1), `Q9EQ32` (Pik3ap1)).
- **Tree topology**: Root `PTN000417769` (Bilateria speciation) splits into Protostomia `PTN002701890` (**6 `SF11` leaves**, containing Endopterygota `PTN002701891` with **3 leaves**) and Deuterostomia `PTN001045723` (**43 leaves**). Within Deuterostomia, **3 invertebrate outgroup leaves** (*Branchiostoma floridae* and *Strongylocentrotus purpuratus*) retain the ancestral `SF11` assignment prior to the vertebrate gene duplication `PTN000417771`, which generated sister Euteleostomi clades `PTN002701883` (`PTHR16267:SF12`, `PHOSPHOINOSITIDE 3-KINASE ADAPTER PROTEIN 1`, **21 leaves**) and `PTN002701876` (`PTHR16267:SF13`, `B-CELL SCAFFOLD PROTEIN WITH ANKYRIN REPEATS`, **19 leaves**, including Theria `PTN000417774` with **12 leaves**).
- **Soluble cytosolic hydropathy profile**: Maximum 19-aa sliding-window Kyte-Doolittle hydropathy spans **1.079 to 1.921** across all 49 leaves (**0/49** leaves reach `2.0`, with modest peaks reflecting buried hydrophobic beta-strands of the globular TIR/DBB/ANK core rather than membrane-spanning helices), consistent with soluble cytosolic scaffolds recruited transiently to receptor complexes.

### Clade & Subfamily Summary Table

| Group / Clade | Leaves | Species | Length Range (aa) | TIR Cov >=50% | DBB Cov >=75% | ANK Intact | Mean `YxxM` (range) |
|---|---:|---:|---|---:|---:|---:|---|
| Protostomia `SF11` (`PTN002701890`) | 6 | 6 | 371-1220 | 6/6 | 6/6 | 5/6 | 1.3 (1-2) |
| Endopterygota `SF11` (`PTN002701891` subset) | 3 | 3 | 764-1220 | 3/3 | 3/3 | 3/3 | 1.3 (1-2) |
| Invertebrate Deuterostomia `SF11` (`PTN001045723` outgroups) | 3 | 2 | 979-1130 | 3/3 | 3/3 | 3/3 | 7.3 (7-8) |
| Vertebrate `SF12` `PIK3AP1`/BCAP (`PTN002701883`) | 21 | 20 | 773-915 | 21/21 | 21/21 | 21/21 | 4.2 (4-6) |
| Vertebrate `SF13` `BANK1` (`PTN002701876`) | 19 | 19 | 589-1108 | 19/19 | 19/19 | 19/19 | 0.6 (0-2) |
| Therian Mammal `SF13` `BANK1` (`PTN000417774` subset) | 12 | 12 | 722-924 | 12/12 | 12/12 | 12/12 | 0.0 (0-0) |

## 2. Conserved Tripartite Scaffold Architecture (Cryptic TIR + DBB + Ankyrin Tandem)

Anchored on the crystal structure of the human `PIK3AP1` N-terminal cryptic TIR domain (`PDB:5FOR` / `PMID:27909057`, residues `8-142` spanning **134 MSA match columns**), the DBB domain (`181-317`, **134 MSA columns**), and the central ankyrin-repeat tandem (`333-405`, **73 MSA columns**):
- **N-terminal cryptic TIR domain**: **49/49 (100.0%)** leaves align across >=50% of the TIR match columns. Hydrophobic beta-sheet core positions corresponding to human `PIK3AP1` `L70`, `L101`, and `L102` are conserved as aliphatic/aromatic core residues across `BANK1` (`I84`, `L114`, `L115` in `Q8NDB2`; `I84`, `L114`, `L115` in `Q80VH0`) and *Drosophila* `stumps` (`I314`, `I343`, `L344` in `Q9VFI0`, shifted by the 208-aa isoform E N-terminal leader). By contrast, the first-strand serine `S17` and alpha-D aspartate `D117` of `PIK3AP1` (`S17`/`D118` in mouse `Q9EQ32`, `S17`/`D118` in rat `F1M784`) diverge to `E34` and `I130` in human `BANK1` (`E34`/`I130` in mouse `Q80VH0`, `E34`/`I130` in rat `A0A8I5ZZK5`), and the BB-loop proline `P49` of `SF12` sits opposite a short deletion (`-`) in `SF13`.
- **DBB homodimerization & receptor-coupling domain**: **49/49 (100.0%)** leaves align across >=75% of the DBB domain (`V181..F317` in `Q6ZUJ8`, `V200..F324` in `Q8NDB2`, `V424..F558` in `Q9VFI0`).
- **Ankyrin-repeat tandem & truncated genome fragments**: **48/49 (98.0%)** leaves retain the central ANK repeat region (note that in Pancrustacea `SF11`, PANTHER's `.AN.fasta` excises the second ankyrin helix into an insertion column even though full-length sequences preserve the canonical `TLLH..A` + `GRTP` fold, e.g. `Q9VFI0`, `A0A1S4GD25`, `E9GT12`). Only **1/49** leaves lack the ANK and C-terminal tail domains entirely (IXOSC:B7PRA9 (371 aa)), diagnosing *Ixodes scapularis* `B7PRA9` (`371` aa, ending shortly after `F297`) as a C-terminally truncated draft-proteome fragment, whereas the lophotrochozoan *Helobdella robusta* `T1ETX0` (`548` aa) retains TIR + DBB + ANK (coverage `1.00` / `0.96` / `1.00`).

## 3. Divergent C-Terminal Recruitment Motifs Across `SF12`, `SF13`, and `SF11`

### 3.1 Class IA PI3K p85-Docking `YxxM` Motifs (`SF12` `PIK3AP1`/BCAP vs `SF13` `BANK1`)

- **Conservation across `SF12` (`PTN002701883`)**: **18/21 (85.7%)** vertebrate `PIK3AP1` leaves preserve all four canonical `YxxM` p85 SH2-binding motifs at the exact aligned positions (`263-YTDM-266`, `419-YESM-422`, `444-YESM-447`, `459-YVEM-462` in human `Q6ZUJ8`; `264-YTDM-267`, `420-YESM-423`, `445-YESM-448`, `460-YVEM-463` in mouse `Q9EQ32`; and `264-YTDM-267`, `420-YESM-423`, `445-YESM-448`, `460-YVEM-463` in rat `F1M784`), and **21/21 (100.0%)** carry >=3 `YxxM` motifs in full-sequence scanning. The distal ABL1/PLCg2 phosphosite (`570-YVSS-573` in `Q6ZUJ8`, `570-YVSS-573` in `Q9EQ32`, `570-YVSS-573` in `F1M784`) is `YVSS`, not `YxxM`.
- **Pre-duplication deuterostome outgroups (`SF11` inside `PTN001045723`)**: Amphioxus (*B. floridae* `A0A9J7KS43`, **8 `YxxM` motifs**) and sea urchin (*S. purpuratus* `A0A7M7NE08` and `A0A7M7NEV6`, **7** and **7 `YxxM` motifs**) already carry dense `YxxM` arrays, indicating that multi-site PI3K recruitment predated the `PTN000417771` vertebrate duplication and was selectively retained in `SF12` (`PIK3AP1`) while lost in tetrapod `SF13` (`BANK1`).
- **Loss of `YxxM` motifs and neofunctionalization in `SF13` (`PTN002701876`, `BANK1`)**: **0/19** `SF13` leaves preserve the four canonical `PIK3AP1` `YxxM` sites, and **12/19 (63.2%)** `SF13` leaves — comprising every therian mammal under `PTN000417774` (**0/12** with any `YxxM` motif) — lack `YxxM` motifs altogether (only non-therian vertebrates ORNAN:A0A6I8MZU9 (383:YSGM), CHICK:A0A8V0XHD6 (407:YVLM;551:YAFM), ANOCA:A0A803TX10 (423:YVMM), XENLA:A0A1L8HV07 (405:YVGM;528:YTSM), XENTR:A0A6I8SZY7 (401:YVDM;534:YTSM), ORYLA:A0A3B3HI31 (284:YTNM;425:YEMM), LEPOC:W5MZU9 (253:YNTM) retain 1-2 `YxxM` sites). In human `BANK1` (`Q8NDB2`), the four `PIK3AP1` `YxxM` positions align to `280-YPTA-283` (where a `+3 Met->Ala` substitution destroys the DBB `YxxM`), `423-FSTY-426`, `460-KQNG-463`, and `488-YVFI-491`.

### 3.2 `SF13` `BANK1` PLCG2-Binding `YDDLY` Dyad & Extended TRAF6-Binding Motif #4

- **PLCG2-docking `YDDLY` motif (`Q8NDB2` `484-YDDLY-488`)**: At the position homologous to `PIK3AP1`'s fourth `YxxM` (`459-YVEM-462`), `SF13` evolved a dual-tyrosine acidic motif (`484-YDDLY-488` in human `Q8NDB2`, `483-YDDLY-487` in mouse `Q80VH0`, `482-YDDLY-486` in rat `A0A8I5ZZK5`) whose phosphorylation by Src-family kinases (`BLK`/`LYN`) recruits `PLCG2` (`PMID:23555801`). The `Y...Y` dyad at these aligned columns is conserved in **7/19 (36.8%)** `SF13` leaves vs **0/21** `SF12` leaves.
- **C-terminal extended TRAF6-binding motif #4 (`Px[ED]xxx[FYW]`, `PMID:31243359`)**: Human `BANK1` carries `731-PEEENVY-737` (`P` + `+2 E` + `+6 Y`, mutated at `E733A` and `Y737A` in `PMID:31243359`), aligned to `730-PEDENAY-736` in mouse `Q80VH0` and `730-PEDENAY-736` in rat `A0A8I5ZZK5` (preserving the `Px[ED]xxxY` core with Asp at position +2). This aligned `Px[ED]xxx[FYW]` signature is present in **12/19 (63.2%)** `SF13` leaves vs **0/21** `SF12` leaves.

### 3.3 `SF11` Arthropod `stumps`/Dof FGFR-Corkscrew (SHP2) Recruitment Region

- **Isoform coordinate mapping in *Drosophila* `stumps`**: PANTHER 19.0 indexes isoform E (`UniProtKB:Q9VFI0`, `1220` aa), which prepends a `208`-aa N-terminal extension ahead of the `1012`-aa Dof protein (`UniProtKB:Q9VFH9`) used in classical mutagenesis studies (`PMID:14993266`, `PMID:15082772`). Thus `Q9VFH9` `Y486` (`YMEM` PI3K consensus) maps to `Q9VFI0` **`Y694`** (`694:YMEM`; `694 - 208 = 486`), and the functionally essential Corkscrew/SHP2 SH2-docking tyrosine `Q9VFH9` **`Y515`** maps to `Q9VFI0` **`Y723`** inside `721:LNYISV` (`723 - 208 = 515`).
- **Unaligned insect post-ANK signaling tail**: Both `Y694` and `Y723` sit inside the insect-specific disordered signaling region C-terminal to the ankyrin repeats and are excised from `PTHR16267.AN.fasta` match columns. Full-sequence scanning across Endopterygota `PTN002701891` detects the canonical `LNY[IVLMT][STP]V` SHP2-docking motif in **2/3** holometabolous insects (DROME:Q9VFI0 (721:LNYISV), TRICA:A0A139WAW5 (676:LNYTPV): *Drosophila* `721:LNYISV` and *Tribolium* `676:LNYTPV`), alongside conserved post-ANK `YxxM` and `YxN` (Drk/Grb2) sites across *Drosophila* (`694:YMEM`, `4` `YxN` sites), *Anopheles* (`689:YIDM`, `2` `YxN` sites), *Tribolium* (`408:YMNM;470:YMSM`, `3` `YxN` sites), and *Daphnia* (`667:YVQM;949:YMTM`).

## 4. Focal Target & Outgroup Proteins (Exact 1-Based Coordinates)

| UniProtKB | Org | Subfamily | Len | TIR `S17`/`L101`/`L102`/`D117` | DBB `V181`..`F317` | `PIK3AP1` 4x `YxxM` Windows | `BANK1` `PLCG2` / `TRAF6-BM4` | Full-Seq `YxxM` / `SHP2` |
|---|---|---|---:|---|---|---|---|---|
| `UniProtKB:Q6ZUJ8` | `HUMAN` | `PTHR16267:SF12` | 805 | `S17`/`L101`/`L102`/`D117` | `V181`..`F317` | `263-YTDM-266`, `419-YESM-422`, `444-YESM-447`, `459-YVEM-462` | `455-TEDLY-459` / `662-REKQKSG-668` | `YxxM`=4; `SHP2`=- |
| `UniProtKB:Q9EQ32` | `MOUSE` | `PTHR16267:SF12` | 811 | `S17`/`L101`/`L102`/`D118` | `V182`..`F318` | `264-YTDM-267`, `420-YESM-423`, `445-YESM-448`, `460-YVEM-463` | `456-TEDLY-460` / `662-KEKPKSG-668` | `YxxM`=4; `SHP2`=- |
| `UniProtKB:F1M784` | `RAT` | `PTHR16267:SF12` | 793 | `S17`/`L101`/`L102`/`D118` | `V182`..`F318` | `264-YTDM-267`, `420-YESM-423`, `445-YESM-448`, `460-YVEM-463` | `456-TEDLY-460` / `662-REKQKSG-668` | `YxxM`=4; `SHP2`=- |
| `UniProtKB:Q8NDB2` | `HUMAN` | `PTHR16267:SF13` | 785 | `E34`/`L114`/`L115`/`I130` | `V200`..`F324` | `280-YPTA-283`, `423-FSTY-426`, `460-KQNG-463`, `488-YVFI-491` | `484-YDDLY-488` / `731-PEEENVY-737` | `YxxM`=0; `SHP2`=- |
| `UniProtKB:Q80VH0` | `MOUSE` | `PTHR16267:SF13` | 783 | `E34`/`L114`/`L115`/`I130` | `V199`..`F323` | `279-CSAA-282`, `422-FSTY-425`, `459-KEEE-462`, `487-YVFI-490` | `483-YDDLY-487` / `730-PEDENAY-736` | `YxxM`=0; `SHP2`=- |
| `UniProtKB:A0A8I5ZZK5` | `RAT` | `PTHR16267:SF13` | 783 | `E34`/`L114`/`L115`/`I130` | `V199`..`F323` | `279-YSAA-282`, `422-FSTY-425`, `458-KDES-461`, `486-YVFI-489` | `482-YDDLY-486` / `730-PEDENAY-736` | `YxxM`=0; `SHP2`=- |
| `UniProtKB:Q9VFI0` | `DROME` | `PTHR16267:SF11` | 1220 | `S259`/`I343`/`L344`/`S362` | `V424`..`F558` | `508-ESRL-511`, `683-NKPP-686`, `887-AEIM-890`, `928-DQLR-931` | `924-QDQID-928` / `-` | `YxxM`=1; `SHP2`=721:LNYISV |
| `UniProtKB:A0A1S4GD25` | `ANOGA` | `PTHR16267:SF11` | 865 | `S219`/`M305`/`L306`/`G324` | `L409`..`Y543` | `493-ESQM-496`, `639-FKGV-642`, `677-LSHV-680`, `702-DGSS-705` | `698-SDQVD-702` / `-` | `YxxM`=1; `SHP2`=- |
| `UniProtKB:A0A139WAW5` | `TRICA` | `PTHR16267:SF11` | 764 | `S35`/`L125`/`L126`/`T144` | `V192`..`F326` | `276-ESRL-279`, `437-ITPK-440`, `517-LEII-520`, `558-KEMR-561` | `547-QKSFK-551` / `-` | `YxxM`=2; `SHP2`=676:LNYTPV |
| `UniProtKB:E9GT12` | `DAPPU` | `PTHR16267:SF11` | 1089 | `C234`/`L362`/`M363`/`S382` | `I430`..`F575` | `520-QSKL-523`, `-`, `-`, `745-RMQK-748` | `741-EDQLR-745` / `1005-TRGGAIR-1011` | `YxxM`=2; `SHP2`=- |
| `UniProtKB:T1ETX0` | `HELRO` | `PTHR16267:SF11` | 548 | `R18`/`Y116`/`F117`/`E141` | `L182`..`F315` | `261-VSPA-264`, `-`, `457-KNRT-460`, `486-VHTI-489` | `482-ENDLV-486` / `-` | `YxxM`=1; `SHP2`=- |
| `UniProtKB:B7PRA9` | `IXOSC` | `PTHR16267:SF11` | 371 | `C10`/`M95`/`L96`/`A114` | `L166`..`F297` | `248-ESQL-251`, `-`, `-`, `-` | `-` / `-` | `YxxM`=1; `SHP2`=- |
| `UniProtKB:A0A9J7KS43` | `BRAFL` | `PTHR16267:SF11` | 979 | `S17`/`L95`/`L96`/`G113` | `V269`..`F404` | `350-VSKM-353`, `-`, `504-YMKM-507`, `537-YNIF-540` | `533-EGGYY-537` / `745-GRDDGIY-751` | `YxxM`=8; `SHP2`=- |
| `UniProtKB:A0A7M7NEV6` | `STRPU` | `PTHR16267:SF11` | 1130 | `M17`/`L90`/`L91`/`D108` | `V307`..`L446` | `392-LSPS-395`, `-`, `541-QQRK-544`, `-` | `-` / `849-GRGADIS-855` | `YxxM`=7; `SHP2`=- |

*Note on rat `Pik3ap1` (`UniProtKB:F1M784`)*: PANTHER 19.0 stores a `793`-aa TrEMBL sequence in `PANTHER19.0.sqlite` that predates the current C-terminally extended UniProt sequence version; all N-terminal TIR, DBB, ANK, and all four `YxxM` windows (`264-YTDM-267`, `420-YESM-423`, `445-YESM-448`, `460-YVEM-463`) and `570-YVSS-573` are identical across both versions.

