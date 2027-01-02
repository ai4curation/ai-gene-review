# PTHR12968 (B9 DOMAIN-CONTAINING) Non-Circular Bioinformatics Survey

## 1. Scope and Methodology

- **Inputs**: PANTHER 19.0 release database (`PANTHER19.0.sqlite`) tree and 366-column HMM multiple sequence alignment for `PTHR12968`, plus full-length UniProtKB sequences and sequence versions (`.cache/uniprot_seq/*.seq`, `*.sv`) for coordinate mapping.
- **Non-circularity**: Zero GO annotations, GOA files, or PAINT IBD assertions were read as inputs.
- **Tree topology**: Root node `PTN000311628` (`AN0`, pre-LECA duplication `DUPLICATION`) spans **136 leaves across 44 eukaryotic species** and splits into three ancient paralogous clades retained since the last eukaryotic common ancestor (LECA):
  1. **MKS1 clade (`PTN001770137` / `AN1`)**: 38 leaves (`PTHR12968:SF4`, 38 leaves).
  2. **B9D1 clade (`PTN000311668` / `AN75`)**: 49 leaves (`PTHR12968:SF1`, 47 leaves; plus nested kinetoplastid subclade `PTHR12968:SF5` at `PTN008344409` / `AN146`, 2 leaves: `TRYB2` `Q57YX0` and `LEIMA` `Q4QB03`).
  3. **B9D2 clade (`PTN000311629` / `AN168`)**: 49 leaves (`PTHR12968:SF2`, 47 leaves; plus nested Viridiplantae green-algal/streptophyte subclade `PTHR12968:SF6` at `PTN008544575` / `AN259`, 2 leaves: `CHLRE` `A8IWR1` and `KLENI` `A0A1Y1IHR7`).

## 2. Strict Phyletic Co-Retention With Cilia/Flagella Across Eukaryotes

- **0/136 leaves** intersect the 25-proteome reference set of strictly non-ciliated PANTHER 19.0 organisms (`NON_CILIATED_CODES`: angiosperms such as `ARATH`, `ORYSJ`, `MAIZE`, `POPTR`; Dikarya fungi `YEAST`, `SCHPO`, `CANAL`, `NEUCR`, `EMENI`, `ASPFU`, `USTMA`, `CRYNJ`; Amoebozoa `DICDI`; and prokaryotes; `non_ciliated_hits = []`).
- The **44 represented species** in `PTHR12968` span ciliated eukaryotic lineages across Opisthokonta (animals, choanoflagellate `MONBE`, and the flagellated-zoospore chytrid fungus *Batrachochytrium dendrobatidis* `BATDJ`), Viridiplantae flagellates (*Chlamydomonas reinhardtii* `CHLRE`, *Klebsormidium nitens* `KLENI`), Stramenopiles (*Thalassiosira pseudonana* `THAPS`, *Phytophthora ramorum* `PHYRM`), Alveolata (*Paramecium tetraurelia* `PARTE`), and Excavata (*Trypanosoma brucei* `TRYB2`, *Leishmania major* `LEIMA`, *Trichomonas vaginalis* `TRIV3`).
- **30/44 ciliated species** simultaneously retain at least one ortholog in all three LECA clades (`PTN001770137` MKS1, `PTN000311668` B9D1, and `PTN000311629` B9D2), including chytrid fungus `BATDJ`, green algae `CHLRE` and `KLENI`, stramenopile `PHYRM`, ciliate `PARTE`, parabasalid `TRIV3`, choanoflagellate `MONBE`, nematodes `CAEEL`/`CAEBR`, insects `DROME`, and vertebrates (`HUMAN`, `MOUSE`, `DANRE`, `XENTR`).
- Notably, *Trypanosoma brucei* (`TRYB2`) and *Leishmania major* (`LEIMA`) also retain three B9-family paralogs, with their extended ~501 AA MKS1-like protein (`TRYB2` `Q57YX0`, `LEIMA` `Q4QB03`) placed by PANTHER inside `PTN000311668` as `PTHR12968:SF5` (`PTN008344409`) alongside canonical `SF1` (`TRYB2` `Q388F8`) and `SF2` (`TRYB2` `Q387L3`) paralogs.

## 3. Domain Architecture and Truncated Gene-Model Quality Control

| Subfamily | Clade root PTN | Leaves | Aligned cols (median, min-max) | N-term cols 1-130 (median) | B9-C2 core cols 131-300 (median) | Architectural profile |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| `PTHR12968:SF4` | `PTN001770137` | 38 | 340 (105-361) | 114 | 170 | Extended N-terminal MKS1 region + central B9-C2 beta-sandwich + C-tail (~450-700 AA) |
| `PTHR12968:SF1` | `PTN000311668` | 47 | 173 (128-217) | 1 | 164 | Compact standalone B9-C2 beta-sandwich + short C-terminal tail (~175-245 AA) |
| `PTHR12968:SF5` | `PTN008344409` | 2 | 302 (288-302) | 129 | 167 | Extended kinetoplastid MKS1-like N-terminal region + C-terminal B9-C2 domain (~501-569 AA) |
| `PTHR12968:SF2` | `PTN000311629` | 47 | 174 (72-349) | 0 | 163 | Compact standalone B9-C2 beta-sandwich (~170-185 AA) |
| `PTHR12968:SF6` | `PTN008544575` | 2 | 171 (170-171) | 0 | 163 | Compact algal B9D2-clade B9-C2 beta-sandwich (~176-180 AA) |

- **Fragmentary / low-coverage gene models (`aligned_cols < 130`)**: Only **3/136 leaves** align across fewer than 130 of the 366 family HMM columns: `NEMVE` `A7T829` (`PTHR12968:SF4`, `AN60`, 105/366 cols), `ORYLA` `H2MB59` (`PTHR12968:SF1`, `AN116`, 128/366 cols), `MACMU` `F7H5Y3` (`PTHR12968:SF2`, `AN189`, 72/366 cols). Each occurs in a ciliated animal or protist genome whose sister paralogs are full-length, indicating incomplete or unreviewed draft gene models rather than biological domain loss; alignment gaps in these fragmentary entries must not be treated as evolutionary loss (`IKR`).

## 4. Non-Catalytic B9-C2 Beta-Sandwich Core and Absence of Ca2+-Binding Loops

- Across all 170 columns of the shared B9-C2 beta-sandwich domain (`cols 131-300`), only **5 column(s)** reach >=50% Asp/Glu conservation (`col 171`: Asp 4/133, Asp+Glu 50.4%, `col 193`: Asp 72/133, Asp+Glu 75.9%, `col 215`: Asp 116/133, Asp+Glu 87.2%, `col 264`: Asp 4/132, Asp+Glu 60.6%, `col 267`: Asp 81/133, Asp+Glu 62.4%). Canonical Ca2+-dependent PKC-like C2 domains require a cluster of four to five loop-borne aspartate side chains on one tip of the beta-sandwich to coordinate Ca2+ ions; `PTHR12968` lacks this multi-aspartate Ca2+-coordinating cluster across all five subfamilies, consistent with a Ca2+-independent structural scaffold fold.
- No catalytic triad, Walker P-loop, or nucleotide-binding motif is conserved in either the N-terminal extension (`cols 1-130`) or the B9-C2 beta-sandwich (`cols 131-300`).

## 5. Conservation of Core Structural and Ciliopathy-Interface Positions

| HMM Col | Key | Structural / clinical context | Top residue (conservation) | Top-3 distribution |
| ---: | :--- | :--- | :--- | :--- |
| 163 | `col163_W` | Concave-surface exposed Trp (MKS1 W343 / B9D1 W40 / B9D2 W33) | W (94.6%) | `W:123, I:4, F:1` |
| 177 | `col177_b9d2_D47` | B9D2 Asp47 interface position (MKS1 C358 / B9D1 T54 / B9D2 D47) | D (26.9%) | `D:36, C:30, T:27` |
| 205 | `col205_P` | Core beta-turn Pro (MKS1 P395 / B9D1 P83 / B9D2 P74) | P (97.0%) | `P:129, S:3, K:1` |
| 206 | `col206_b9d2_R75` | B9D2 Arg75 interface position (MKS1 V396 / B9D1 Q84 / B9D2 R75) | Q (33.1%) | `Q:44, R:29, K:25` |
| 215 | `col215_D` | Core beta-strand Asp (MKS1 D405 / B9D1 D93 / B9D2 D84) | D (87.2%) | `D:116, N:7, S:3` |
| 224 | `col224_G` | Signature GYG motif Gly1 (MKS1 G414 / B9D1 G102 / B9D2 G93) | G (94.0%) | `G:126, S:5, A:2` |
| 225 | `col225_Y` | Signature GYG motif Tyr2 (MKS1 Y415 / B9D1 Y103 / B9D2 Y94) | Y (97.8%) | `Y:131, H:1, L:1` |
| 226 | `col226_G` | Signature GYG motif Gly3 (MKS1 G416 / B9D1 G104 / B9D2 G95) | G (86.6%) | `G:116, A:11, S:5` |
| 231 | `col231_P` | Core beta-strand Pro (MKS1 P421 / B9D1 P109 / B9D2 P100) | P (96.3%) | `P:129, S:3, A:2` |
| 232 | `col232_b9d2_S101` | B9D2 Ser101 MKS1-binding site (MKS1 A422 / B9D1 F110 / B9D2 S101) | T (21.6%) | `T:29, S:26, L:14` |
| 282 | `col282_R` | C-terminal basic Arg/Lys (MKS1 R475 / B9D1 R156 / B9D2 R146) | R (85.7%) | `R:114, K:12, C:1` |
| 291 | `col291_G` | Invariant C-terminal Gly (MKS1 G484 / B9D1 G165 / B9D2 G155) | G (98.5%) | `G:130, L:1, T:1` |

## 6. Exact Full-Length Residue Coordinates Across 15 Reference Proteins

| UniProtKB | Ver | Len | Species | Symbol | Subfamily | Cov | c163 (W) | c177 (D47) | c205 (P) | c206 (R75) | c215 (D) | c224-226 (GYG) | c231 (P) | c232 (S101) | c282 (R) | c291 (G) |
| :--- | ---: | ---: | :--- | :--- | :--- | ---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `UniProtKB:Q9NXB0` | 2 | 559 | *Homo sapiens* | `MKS1` | `PTHR12968:SF4` | 358/366 | W343 | C358 | P395 | V396 | D405 | G414/Y415/G416 | P421 | A422 | R475 | G484 |
| `UniProtKB:Q5SW45` | 1 | 561 | *Mus musculus* | `Mks1` | `PTHR12968:SF4` | 359/366 | W346 | C361 | P398 | V399 | D408 | G417/Y418/G419 | P424 | A425 | R478 | G487 |
| `UniProtKB:Q9VYM3` | 1 | 699 | *Drosophila melanogaster* | `Mks1` | `PTHR12968:SF4` | 348/366 | - | C483 | P510 | H515 | D524 | G533/Y534/A535 | P540 | L541 | R593 | G606 |
| `UniProtKB:A0A679L8Q5` | 1 | 458 | *Caenorhabditis elegans* | `mks-1` | `PTHR12968:SF4` | 329/366 | I266 | Y280 | P309 | L310 | D319 | G328/Y329/G330 | S335 | L336 | R379 | G388 |
| `UniProtKB:Q57YX0` | 1 | 501 | *Trypanosoma brucei* | `MKS1 (Tb927.8.3430)` | `PTHR12968:SF5` | 288/366 | N339 | S362 | P395 | R397 | S409 | G418/Y419/A420 | P425 | H426 | K477 | G486 |
| `UniProtKB:Q9UPM9` | 1 | 204 | *Homo sapiens* | `B9D1` | `PTHR12968:SF1` | 176/366 | W40 | T54 | P83 | Q84 | D93 | G102/Y103/G104 | P109 | F110 | R156 | G165 |
| `UniProtKB:Q9R1S0` | 1 | 204 | *Mus musculus* | `B9d1` | `PTHR12968:SF1` | 175/366 | W40 | A54 | P83 | Q84 | D93 | G102/Y103/G104 | P109 | L110 | R156 | G165 |
| `UniProtKB:Q9VF59` | 1 | 241 | *Drosophila melanogaster* | `B9d1` | `PTHR12968:SF1` | 213/366 | W87 | A101 | P131 | Q132 | S141 | G150/Y151/A152 | P157 | V158 | C210 | G219 |
| `UniProtKB:Q21191` | 1 | 229 | *Caenorhabditis elegans* | `mksr-1` | `PTHR12968:SF1` | 191/366 | W38 | S52 | P79 | R80 | D89 | G98/Y99/G100 | P105 | T106 | R152 | G161 |
| `UniProtKB:Q9BPU9` | 2 | 175 | *Homo sapiens* | `B9D2` | `PTHR12968:SF2` | 174/366 | W33 | D47 | P74 | R75 | D84 | G93/Y94/G95 | P100 | S101 | R146 | G155 |
| `UniProtKB:Q3UK10` | 2 | 175 | *Mus musculus* | `B9d2` | `PTHR12968:SF2` | 174/366 | W33 | D47 | P74 | R75 | D84 | G93/Y94/G95 | P100 | S101 | R146 | G155 |
| `UniProtKB:Q6DGZ1` | 1 | 175 | *Danio rerio* | `b9d2` | `PTHR12968:SF2` | 173/366 | W33 | D47 | P74 | K75 | D84 | G93/Y94/G95 | P100 | S101 | R146 | G155 |
| `UniProtKB:M9MRD5` | 1 | 177 | *Drosophila melanogaster* | `B9d2` | `PTHR12968:SF2` | 173/366 | W33 | A47 | P74 | R75 | N84 | G93/Y94/G95 | P100 | S101 | R147 | G156 |
| `UniProtKB:Q9N423` | 1 | 175 | *Caenorhabditis elegans* | `mksr-2` | `PTHR12968:SF2` | 171/366 | W33 | D47 | P74 | R75 | D84 | G93/Y94/G95 | P100 | T101 | R146 | G155 |
| `UniProtKB:A8IWR1` | 1 | 176 | *Chlamydomonas reinhardtii* | `B9D2 (Cre03.g196050)` | `PTHR12968:SF6` | 170/366 | W33 | D47 | P74 | K75 | D84 | G93/Y94/G95 | P100 | T101 | R146 | G155 |

### Key Structural & Clinical-Variant Findings From Coordinate Mapping

1. **Universal B9-C2 beta-sandwich core (`cols 163, 205, 224-226, 231, 282, 291`)**:
   - `col 291` (`MKS1` `Gly484`, `B9D1` `Gly165`, `B9D2` `Gly155`) is conserved as Gly in **130/132 (98.5%)** aligned family members across all five subfamilies (`SF4`, `SF1`, `SF5`, `SF2`, `SF6`), including all 15 reference proteins from *Trypanosoma brucei* (`Q57YX0` `Gly486`) and *Chlamydomonas reinhardtii* (`A8IWR1` `Gly155`) to human.
   - `col 225` (`MKS1` `Tyr415`, `B9D1` `Tyr103`, `B9D2` `Tyr94`) within the signature `Gly-Tyr-Gly` beta-core motif (`cols 224-226`) is conserved as Tyr in **131/134 (97.8%)** aligned members.
   - `col 205` (`MKS1` `Pro395`, `B9D1` `Pro83`, `B9D2` `Pro74`) is conserved as Pro in **129/133 (97.0%)** aligned members across all 15 reference proteins.
   - `col 231` (`MKS1` `Pro421`, `B9D1` `Pro109`, `B9D2` `Pro100`) is conserved as Pro in **129/134 (96.3%)** aligned members (`C. elegans` `mks-1` `A0A679L8Q5` carries `Ser335`).
   - `col 163` (`MKS1` `Trp343`, `B9D1` `Trp40`, `B9D2` `Trp33`) is conserved as an exposed concave-sheet Trp in **123/130 (94.6%)** aligned members, with lineage-specific divergence in *Drosophila* `Mks1` (`Q9VYM3`, gap), *C. elegans* `mks-1` (`A0A679L8Q5` `Ile266`), and *T. brucei* `SF5` `MKS1` (`Q57YX0` `Asn339`).
   - `col 282` (`MKS1` `Arg475`, `B9D1` `Arg156`, `B9D2` `Arg146`) is conserved as Arg in **114/133 (85.7%)** and basic Arg/Lys in **126/133 (94.7%)** aligned members (`Drosophila` `B9d1` `Q9VF59` substitutes `Cys210`).
2. **Subfamily-specialized heterotrimer interface determinants (`cols 177, 206, 232`)**:
   - `col 232` (`B9D2` `Ser101` in human `Q9BPU9`, mouse `Q3UK10`, zebrafish `Q6DGZ1`, and *Drosophila* `M9MRD5`; `Thr101` in *C. elegans* `Q9N423` and *Chlamydomonas* `A8IWR1`) is conserved as small hydroxylated Ser/Thr in **38/48** aligned `SF2`/`SF6` leaves whereas `SF4` (`MKS1` `Ala422`) and `SF1` (`B9D1` `Phe110`/`Leu110`) carry non-equivalent side chains, consistent with why `B9D2` `p.Ser101Arg` selectively disrupts the `B9D2`-`MKS1` interface without disrupting `B9D2`-`B9D1` binding.
   - `col 177` (`B9D2` `Asp47` in human `Q9BPU9`, mouse `Q3UK10`, zebrafish `Q6DGZ1`, *C. elegans* `Q9N423`, and *Chlamydomonas* `A8IWR1`; `Ala47` in *Drosophila* `M9MRD5`) is acidic Asp/Glu in **36/48** aligned `SF2`/`SF6` leaves whereas `SF4` (`MKS1` `Cys358`) and `SF1` (`B9D1` `Thr54`/`Ala54`) carry non-acidic side chains, marking a subfamily-conserved secondary-structure transition site mutated (`p.Asp47Val`) in Joubert syndrome.
   - `col 206` (`B9D2` `Arg75` in human `Q9BPU9`, mouse `Q3UK10`, *C. elegans* `Q9N423`, *Drosophila* `M9MRD5`; `Lys75` in zebrafish `Q6DGZ1` and *Chlamydomonas* `A8IWR1`) is basic Arg/Lys in **44/47** aligned `SF2`/`SF6` leaves vs hydrophobic `Val396`/`Leu310` in `SF4` and polar `Gln84` in mammalian `SF1`.
