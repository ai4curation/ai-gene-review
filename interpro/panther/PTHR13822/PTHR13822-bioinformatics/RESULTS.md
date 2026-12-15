# Sequence, Targeting & Motif Survey of `PANTHER:PTHR13822` (*ATP SYNTHASE DELTA/EPSILON CHAIN*)

## Overview & Non-Circular Data Sources

`interpro/panther/PTHR13822/PTHR13822-bioinformatics/analyze.py` performs a reproducible, non-circular computational survey of **`PANTHER:PTHR13822`** (*`ATP SYNTHASE DELTA/EPSILON CHAIN`*) strictly from primary sequence, phylogeny, and InterPro/UniProtKB membership sources, without reading any GOA (`*-goa.tsv`) or PAINT (`*-paint.tsv`) functional annotations:

1. **PANTHER 19.0 Reference Phylogeny & Alignment** (`.cache/panther_release/PANTHER19.0.sqlite`): **245 tree leaves** across **127 species** and **9 subfamilies**, with native ungapped sequences mapped via `embed_row` / `column_of_position` against the PANTHER HMM alignment.
2. **Reviewed UniProtKB/Swiss-Prot Membership** (`interpro/panther/PTHR13822/PTHR13822-entries.csv` + `.cache/uniprot_seq/`): **736 reviewed Swiss-Prot entries** (56 overlapping the 245-leaf tree and 680 additional reviewed entries), yielding **925 unique `PTHR13822` proteins** in `survey.tsv`.

All residue coordinates and peptide windows in `survey.tsv` and below are reported in **1-based, Met1-inclusive native ungapped UniProtKB coordinates** (`0` gap characters), anchored on human mitochondrial F1 subunit delta (`UniProtKB:P30049`, `SV=2`, 168 aa) and *Escherichia coli* F1 subunit epsilon (`UniProtKB:P0A6E6`, `SV=2`, 139 aa; note that literature NMR/crystal numbering on isolated *E. coli* AtpC, where initiator Met1 is cleaved, is offset by `-1` relative to UniProtKB `P0A6E6`).

---

## 1. Three-Compartment Architectural Stratification & Targeting Presequences

Across the 245 PANTHER 19.0 tree leaves, `PTHR13822` partitions into three major organellar/cellular regimes distinguishable purely from N-terminal extension length upstream of beta-strand 1 (`P30049:Met38` / `P0A6E6:Tyr5` / `P09468:Leu3`) and basic-vs-acidic N-terminal charge asymmetry (`K+R` vs `D+E` in the first 25 residues):

| Clade / Compartment Regime | PANTHER Subfamilies | Tree Leaves (`n=245`) | Median Length (Range) | Median N-Term Extension | Basic Presequence (`ext>=14`, `KR-DE>=2`) | C-Ring `His` (`P30049:His73`) | Intact C-Terminal Hairpin | Bacterial `[ILVM]D..RA` ATP Motif |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: |
| Metazoan/fungal/protist mitochondrial F1 delta | `PTHR13822:SF7` | 102 | 176 aa (102–472) | 41 aa | 91/102 (89.2%) | 101/102 (99.0%) | 92/102 (90.2%) | **0/102 (0.0%)** |
| Viridiplantae mitochondrial F1 delta' & paralogs | `SF22`, `SF14`, `SF24`, `SF23`, `SF17`, `SF16`, `SF15` | 45 | 200 aa (98–331) | 69 aa | 35/45 (77.8%) | 45/45 (100.0%) | 44/45 (97.8%) | **0/45 (0.0%)** |
| Plastid/chloroplastic CF1 epsilon (`PTN009013543` plastid) | `PTHR13822:SF10` | 62 | 133 aa (65–244) | 2 aa | 0/62 (0.0%) | 54/62 (87.1%) | 48/62 (77.4%) | **0/62 (0.0%)** |
| Eubacterial F1 epsilon (`PTN000352521`) | `PTHR13822:SF10` | 29 | 138 aa (108–145) | 3 aa | 0/29 (0.0%) | 27/29 (93.1%) | 15/29 (51.7%) | **15/29 (51.7%)** |
| Endosymbiotic-branch bacteria (`SYNY3`, `GLOVI`, `LEPIN`) | `PTHR13822:SF10` | 3 | 132 aa (127–136) | 2 aa | 0/3 (0.0%) | 3/3 (100.0%) | 2/3 (66.7%) | **1/3 (33.3%)** |
| Divergent ciliate (`PARTE`) branch | `PTHR13822:SF10` | 3 | 156 aa (156–156) | 26 aa | 3/3 (100.0%) | 0/3 (0.0%; `Arg`) | 0/3 (0.0%) | **0/3 (0.0%)** |
| Horizontally acquired archaeal F1 epsilon (`METAC`) | `PTHR13822:SF10` | 1 | 134 aa (134–134) | 0 aa | 0/1 (0.0%) | 0/1 (0.0%; `Arg`) | 0/1 (0.0%) | **0/1 (0.0%)** |

Key architectural findings:
- **Nuclear-encoded mitochondrial subunits (`SF7` and plant `delta'` `SF22`/`SF14`/`SF15`/`SF16`/`SF17`/`SF23`/`SF24`) carry cleavable cationic N-terminal mitochondrial targeting peptides**, whereas **plastid-encoded chloroplastic `atpE` (`0/62` tree leaves, median extension 2 aa, median length 133 aa) and prokaryotic `atpC` (`0/32` bacterial tree leaves, median extension 3 aa, median length 138 aa) initiate directly at the mature N-terminal beta-sandwich domain** because chloroplast `atpE` is translated inside the plastid stroma from the plastome (`ATCG00470` in *Arabidopsis thaliana*).
- **Resolution of minor angiosperm subfamilies (`SF14`, `SF15`, `SF16`, `SF17`, `SF23`, `SF24`)**: Sequence inspection across all 22 leaves in these six minor Bikont subfamilies shows that **21/22 (`95.5%`) are full-length (~174–203 aa; plus two N-terminally extended gene models) angiosperm mitochondrial F1 `delta'` paralogs** in Brassicaceae (`BRANA`, `BRACM`), Solanaceae (`SOLTU`, `SOLLC`, `TOBAC`, `CAPAN`), and Malvaceae (`GOSHI`, `THECC`) that retain both the conserved `GHV[PA]T` c-ring loop (`22/22` `His`) and the complete C-terminal alpha-helical hairpin (`21/22`; only cotton `A0A1U8HNL8` is C-terminally truncated at 151 aa). Thus, PANTHER's automated `ATP SYNTHASE F1 COMPLEX DELTA_EPSILON SUBUNIT N-TERMINAL DOMAIN-CONTAINING PROTEIN` label on `SF15` (`2/2`, 203 aa), `SF16` (`2/2`, 203 aa), and `SF17` (`3/3`, 186–331 aa) reflects TrEMBL naming from the Pfam N-terminal beta-sandwich signature (`PF02823`) rather than genuine C-terminal domain loss.

---

## 2. Universal Conservation of the N-Terminal Beta-Sandwich & Fo/CFo c-Ring Coupling Loop

Across bacterial F1 epsilon (`atpC`), chloroplastic CF1 epsilon (`atpE`), animal/fungal mitochondrial F1 delta (`ATP5F1D`/`ATP16`), and plant mitochondrial F1 `delta'` (`Q96252`), the N-terminal 8/10-stranded antiparallel beta-sandwich forms the central-stalk foot that couples subunit gamma to the membrane-embedded Fo/CFo c-ring rotor:

1. **Fo/CFo c-ring intercalating histidine (`P30049:His73` / `P09468:His37` / `P0A6E6:His39`) and turn proline (`P30049:Pro75` / `P09468:Pro39` / `P0A6E6:Pro41`)**:
   - Conserved in **230/245 (`93.9%`)** PANTHER 19.0 tree leaves (`101/102` `SF7`, `45/45` plant mitochondrial `delta'`, `54/62` plastid `SF10` [remaining 8 are partial plastome fragments], `30/32` bacterial `SF10`) and **721/736 (`98.0%`)** reviewed Swiss-Prot entries (**`17/17` [`100%`] `SF7`**, **`2/2` [`100%`] `SF22`**, **`90/90` [`100%`] plastid `atpE`**, and **`612/627` [`97.6%`] prokaryotic `atpC`**).
   - In reference structures, this histidine sits at the apex of the beta3–beta4 hairpin loop (`72-AHVPT-76` in human `P30049`, `72-SHVPT-76` in mouse `Q9D3D9`, `61-KHVPT-65` in *Drosophila* `Q9W2X6`, `66-NHVPT-70` in yeast `Q12165`, `107-GHVPT-111` in *Arabidopsis* mitochondrial `Q96252`, `36-NHAPI-40` in *Arabidopsis* chloroplastic `P09468`, and `38-GHAPL-42` in *E. coli* `P0A6E6`) and intercalates directly into the conserved polar loop (`Arg41-Gln42-Pro43`) of the Fo/CFo c-ring rotor.
2. **Pathogenic Complex V deficiency beta-sandwich core positions (`P30049:Pro82` and `P30049:Val106`)**:
   - **`P30049:Pro82`** (mutated in biallelic `p.Pro82Leu` Complex V deficiency): conserved as `Pro` in **98/102 (`96.1%`)** `SF7` leaves (`Pro82` in `Q9D3D9`, `Pro71` in `Q9W2X6`, `Pro76` in `Q12165`), **43/45 (`95.6%`)** plant mitochondrial `delta'` leaves (`Pro117` in `Q96252`), and **16/29 (`55.2%`)** eubacterial `SF10` leaves (`Pro48` in `P0A6E6`), while replaced by branched aliphatic `Ile`/`Val`/`Leu` (`Ile46` in `P09468`) in plastid `atpE`.
   - **`P30049:Val106`** (mutated in biallelic `p.Val106Gly` Complex V deficiency): strictly hydrophobic (`Val`/`Ile`/`Leu`/`Met`/`Phe`) in **231/245 (`94.3%`)** tree leaves (`Val106` in `P30049` and `Q9D3D9`, `Val95` in `Q9W2X6`, `Val99` in `Q12165`, `Leu140` in `Q96252`, `Ile69` in `P09468`, `Val72` in `P0A6E6`), packing the interior of the beta-sandwich fold required for F1 central-stalk assembly.

---

## 3. Lineage-Restricted C-Terminal `[ILM]DXXRA` Allosteric ATP-Sensor Motif (`P0A6E6:Leu90–Ala95`)

Whereas the N-terminal beta-sandwich rotor foot is conserved family-wide, the C-terminal two-helix domain diverges sharply in regulatory mechanism across `PTHR13822`:

| Reviewed Swiss-Prot Group (`n=736`) | Entries | C-Ring `His` (`P30049:His73`) | Bacterial `[ILVM]D..R[AIVS]` ATP-Sensor Motif | Top Residues at Adenine-Stacking `P0A6E6:Arg94` Column |
| :--- | ---: | ---: | ---: | :--- |
| Prokaryotic F1 epsilon (`atpC`, `SF10`) | 627 | 612/627 (97.6%) | **281/627 (44.8%)** | `Arg` (335), gap/short (87), `Lys` (85), `Ala` (28), `Ser` (23) |
| Plastid/chloroplastic CF1 epsilon (`atpE`, `SF10`) | 90 | 90/90 (100.0%) | **0/90 (0.0%)** | **`Glu` (79 / 87.8%)**, gap (3), `Lys` (3), `Ala` (2), `Asn` (1) |
| Eukaryotic mitochondrial F1 delta (`SF7`) | 17 | 17/17 (100.0%) | **0/17 (0.0%)** | `Ala` (7), gap (3), `Asn` (2), `Val` (1), `Glu` (1) |
| Plant mitochondrial F1 delta' (`SF22`) | 2 | 2/2 (100.0%) | **0/2 (0.0%)** | `Gln` (1), gap (1) |

Key mechanistic & annotation-diagnostic conclusions:
1. **Subset of bacterial `atpC` carries the `[ILM]DXXRA` regulatory ATP-binding pocket**: In *Bacillus subtilis* (`UniProtKB:P37812`, `88-IDKERA-93`), thermophilic *Bacillus* PS3 (`UniProtKB:P07678`, `88-IDVLRA-93`), and *Escherichia coli* (`UniProtKB:P0A6E6`, `90-LDEARA-95`, mature `Leu89-Asp90-Glu91-Ala92-Arg93-Ala94`), the backbone of `Asp91` (`P0A6E6`) hydrogen-bonds the adenine ring while the guanidinium of `Arg94` (`P0A6E6`) pi-stacks onto adenine and coordinates the ribose/gamma-phosphate (`Kd = 22 mM` in *E. coli* `P0A6E6`), stabilizing the non-inhibitory compact C-terminal hairpin ("down") conformation at high cellular ATP. Overall, **281/627 (`44.8%`)** reviewed prokaryotic `atpC` proteins and **16/32 (`50.0%`)** bacterial PANTHER tree leaves preserve `[ILVM]D..R[AIVS]`, whereas Actinobacteria such as *Mycobacterium tuberculosis* (`P9WPV1`, `EIDEAAA`), several Gammaproteobacteria (*Pseudomonas aeruginosa* `Q9HT21`, `DLDEAAA`; *Vibrio cholerae* `Q9KNH6`, `DLDAAKA`), and Cyanobacteria (*Synechocystis* `P26533`, *Gloeobacter* `Q7NHG9`) lack the adenine-stacking arginine.
2. **Complete absence of the ATP-binding motif in plastid `atpE` (`0/90` Swiss-Prot, `0/62` tree leaves)**: Every reviewed chloroplastic/plastid `atpE` protein (`0/90`, `0.0%`) lacks the `[ILVM]D..R[AIVS]` motif; in *Arabidopsis thaliana* `atpE` (`UniProtKB:P09468`, `87-IDPQEA-92`), the adenine-stacking arginine (`P0A6E6:Arg94`) is replaced by negatively charged **`Glu91`** (conserved as `Glu` in `79/90` [`87.8%`] plastid Swiss-Prot entries) alongside helix-breaking `Pro89`. Consequently, automated propagation of `GO:0005524` (`ATP binding`) onto plastid `atpE` (`P09468`) by `UniRule:UR000037425` (`HAMAP-Rule:MF_00530`, which merges bacterial `atpC` and plastid `atpE` under a single epsilon rule) is an overbroad rule artifact.
3. **Complete absence of the ATP-binding motif and autoinhibitory switch in mitochondrial `SF7` and `SF22` (`0/102` `SF7` and `0/45` plant `delta'` tree leaves)**: In human `ATP5F1D` (`P30049`, `125-LDLGAA-130`), mouse `Atp5f1d` (`Q9D3D9`, `125-LDLGAA-130`), *Drosophila* `ATPsyndelta` (`Q9W2X6`, `114-IDANEA-119`), yeast `ATP16` (`Q12165`, `118-FSQENI-123`), and *Arabidopsis* mitochondrial `delta'` (`Q96252`, `159-IDPSQV-164`), `P0A6E6:Arg94` is replaced by neutral or acidic side chains (`Ala129`, `Glu118`, `Asn122`, `Gln163`), and the C-terminal hairpin is permanently clamped against the central stalk foot by the eukaryotic supernumerary mitochondrial epsilon subunit (`ATP5F1E`/`ATP15`).

---

## 4. Reference Coordinate Table Across Curated Target Proteins

| Protein | Organism & Gene | Subfamily | Length (`SV`) | N-Term Ext | c-Ring Loop (`His`/`Pro`) | Beta-Core `Pro82` / `Val106` Equiv. | C-Term Hairpin Window (`Asp91`/`Arg94`/`Ala95` Equiv.) | ATP-Sensor Motif |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| `UniProtKB:P30049` | Human `ATP5F1D` | `PTHR13822:SF7` | 168 aa (`SV=2`) | 37 aa (`FT TRANSIT 1..22`) | `72-AHVPT-76` (`His73`/`Pro75`) | `Pro82` / `Val106` | `125-LDLGAA-130` (`Asp126`/`Ala129`/`Ala130`) | No |
| `UniProtKB:Q9D3D9` | Mouse `Atp5f1d` | `PTHR13822:SF7` | 168 aa (`SV=1`) | 37 aa (`FT TRANSIT 1..22`) | `72-SHVPT-76` (`His73`/`Pro75`) | `Pro82` / `Val106` | `125-LDLGAA-130` (`Asp126`/`Ala129`/`Ala130`) | No |
| `UniProtKB:Q9W2X6` | *Drosophila* `ATPsyndelta` | `PTHR13822:SF7` | 157 aa (`SV=1`) | 26 aa | `61-KHVPT-65` (`His62`/`Pro64`) | `Pro71` / `Val95` | `114-IDANEA-119` (`Asp115`/`Glu118`/`Ala119`) | No |
| `UniProtKB:Q12165` | Yeast `ATP16` | `PTHR13822:SF7` | 160 aa (`SV=1`) | 31 aa (`FT TRANSIT 1..21`) | `66-NHVPT-70` (`His67`/`Pro69`) | `Pro76` / `Val99` | `118-FSQENI-123` (`Ser119`/`Asn122`/`Ile123`) | No |
| `UniProtKB:Q96252` | *Arabidopsis* `AT5G47030` (`delta'`) | `PTHR13822:SF22` | 203 aa (`SV=1`) | 72 aa (`FT TRANSIT 1..40`) | `107-GHVPT-111` (`His108`/`Pro110`) | `Pro117` / `Leu140` | `159-IDPSQV-164` (`Asp160`/`Gln163`/`Val164`) | No |
| `UniProtKB:P09468` | *Arabidopsis* plastid `atpE` | `PTHR13822:SF10` | 132 aa (`SV=2`) | 2 aa (plastid-encoded) | `36-NHAPI-40` (`His37`/`Pro39`) | `Ile46` / `Ile69` | `87-IDPQEA-92` (`Asp88`/`Glu91`/`Ala92`) | No |
| `UniProtKB:P0A6E6` | *E. coli* `atpC` | `PTHR13822:SF10` | 139 aa (`SV=2`) | 4 aa (`FT INIT_MET 1`) | `38-GHAPL-42` (`His39`/`Pro41`) | `Pro48` / `Val72` | `90-LDEARA-95` (`Asp91`/`Arg94`/`Ala95`) | **Yes** |
| `UniProtKB:P37812` | *B. subtilis* `atpC` | `PTHR13822:SF10` | 132 aa (`SV=1`) | 3 aa (`FT INIT_MET 1`) | `37-GHIPT-41` (`His38`/`Pro40`) | `Ile47` / `Val70` | `88-IDKERA-93` (`Asp89`/`Arg92`/`Ala93`) | **Yes** |
