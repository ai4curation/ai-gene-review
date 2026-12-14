# PANTHER:PTHR11139 Bioinformatics Survey (`ATAXIA TELANGIECTASIA MUTATED  ATM -RELATED`)

## 1. Dataset & Scope

- **PANTHER 19.0 family tree**: `PANTHER:PTHR11139` (`ATAXIA TELANGIECTASIA MUTATED  ATM -RELATED`), **511 leaves** across **99 species** and **17 subfamilies**.
- **Indexed members in `panther-members-19.0.tsv`**: **95 proteins**, 88 of 95 resolved directly to leaves of the PANTHER 19.0 tree.
- **Anchor protein**: human ATM (`UniProtKB:Q13315`, 3,056 aa, sequence version 4; leaf `AN337` / `PTN002476674` in `PANTHER:PTHR11139:SF72`).
  -Note on UniProt cross-reference lag: `ATM` (`Q13315`) and budding-yeast `TEL1` (`P38110`) still list legacy `DR PANTHER; PTHR37079` (`PTHR37079:SF4`) in their UniProt flat files, whereas PANTHER 19.0 merged `PTHR37079` into `PTHR11139` (`Q13315` in `PTHR11139:SF72` and `P38110` in `PTHR11139:SF69`), and all PAINT IBAs for both genes propagate from `PTHR11139` nodes.

## 2. Catalytic Machinery: Active PIKK Kinases vs `PTN000124276` Pseudokinase Clade

Active phosphatidylinositol 3-kinase-related protein kinases (PIKKs; EC 2.7.11.1) share a C-terminal FAT-PIKK-FATC architecture in which catalysis requires:
1. **ATP-coordinating N-lobe lysine** (`K2717` in human ATM; MSA 0-based col `2362`).
2. **Catalytic-loop `DRHxxN` motif** (`2870-DRHVQN-2875` in human ATM; MSA cols `2513..2518`), where `D2870` is the general-base catalytic aspartate (`D2870A` abolishes ATM kinase activity, PMID:9733515), `H2872` stabilizes the catalytic loop, and `N2875` coordinates the catalytic Mg2+ ion (`N2875K` abolishes kinase activity, PMID:9733515).
3. **Activation-loop `H[ILMV]D[LFY]` Mg2+-chelating aspartate** (`D2889` in `2887-HIDLG-2891` of human ATM; MSA col `2532`), which sits at an invariant **+19 residue spacing** downstream of the catalytic-loop `D2870` across all active PIKK clades.

### Summary Across Clades

- **14 Catalytically Active PIKK Subfamilies** (`409` leaves total): **381/409 (93.2%)** retain the complete `D-R/K-H-x-x-N` + `D` triad in raw PANTHER MSA columns, rising to **391/409 (95.6%)** upon full-length motif scanning (resolving the 15 C-insertion-shifted `SF71` SMG1 orthologs; the remaining 18 leaves are fragmented draft-genome entries with sequence gaps across the kinase domain).
- **`PTN000124276` Pseudokinase Clade (`SF1`, `SF105`, `SF120`; `102` leaves total)**: **100/102 (98.0%)** lack an intact PIKK catalytic module in full-length sequence scanning; the sole exceptions (`2/102`, `2.0%`) are misclustered draft-genome entries (*Daphnia pulex* `E9HG82`, which carries the SMG1-diagnostic `DRHLDN` + `HIDYN` + 666-aa C-insertion, and *Paramecium tetraurelia* `A0CIS1`). Every experimentally characterized TRRAP/Tra1 protein (`0/19` indexed members across `SF1` and `SF105`) is catalytically dead.

### Subfamily Conservation Table

| Subfamily | Official PANTHER 19.0 Name | Leaves | Indexed | `PTN000124276` | MSA Triad Intact | Full-Seq PIKK Intact | C-Insert MSA Shift |
|---|---|---:|---:|:---:|---:|---:|---:|
| `PANTHER:PTHR11139:SF1` | TRANSFORMATION_TRANSCRIPTION DOMAIN-ASSOCIATED PROTEIN | 98 | 18 | yes | 2/98 | 2/98 | 0 |
| `PANTHER:PTHR11139:SF9` | SERINE_THREONINE-PROTEIN KINASE MTOR | 143 | 18 | no | 136/143 | 134/143 | 0 |
| `PANTHER:PTHR11139:SF68` | DNA-DEPENDENT PROTEIN KINASE CATALYTIC SUBUNIT | 35 | 10 | no | 35/35 | 35/35 | 0 |
| `PANTHER:PTHR11139:SF69` | SERINE_THREONINE-PROTEIN KINASE ATR | 99 | 17 | no | 95/99 | 92/99 | 0 |
| `PANTHER:PTHR11139:SF71` | SERINE_THREONINE-PROTEIN KINASE SMG1 | 53 | 9 | no | 37/53 | 52/53 | 15 |
| `PANTHER:PTHR11139:SF72` | SERINE-PROTEIN KINASE ATM | 35 | 8 | no | 34/35 | 34/35 | 0 |
| `PANTHER:PTHR11139:SF85` | NON-SPECIFIC SERINE_THREONINE PROTEIN KINASE | 2 | 0 | no | 2/2 | 2/2 | 0 |
| `PANTHER:PTHR11139:SF105` | PHOSPHOTRANSFERASES_INOSITOL OR PHOSPHATIDYLINOSITOL KINASE | 2 | 1 | yes | 0/2 | 0/2 | 0 |
| `PANTHER:PTHR11139:SF119` | SERINE_THREONINE-PROTEIN KINASE SMG1 | 12 | 2 | no | 12/12 | 12/12 | 0 |
| `PANTHER:PTHR11139:SF120` | NON-SPECIFIC SERINE_THREONINE PROTEIN KINASE | 2 | 0 | yes | 0/2 | 0/2 | 0 |
| `PANTHER:PTHR11139:SF121` | NON-SPECIFIC SERINE_THREONINE PROTEIN KINASE | 2 | 0 | no | 2/2 | 2/2 | 0 |
| `PANTHER:PTHR11139:SF122` | SERINE_THREONINE-PROTEIN KINASE TOR1 | 2 | 1 | no | 2/2 | 2/2 | 0 |
| `PANTHER:PTHR11139:SF123` | SERINE_THREONINE-PROTEIN KINASE TOR | 3 | 0 | no | 3/3 | 3/3 | 0 |
| `PANTHER:PTHR11139:SF124` | NON-SPECIFIC SERINE_THREONINE PROTEIN KINASE | 6 | 0 | no | 6/6 | 6/6 | 0 |
| `PANTHER:PTHR11139:SF125` | SERINE_THREONINE-PROTEIN KINASE MEC1 | 13 | 3 | no | 13/13 | 13/13 | 0 |
| `PANTHER:PTHR11139:SF126` | SERINE_THREONINE-PROTEIN KINASE TOR | 2 | 0 | no | 2/2 | 2/2 | 0 |
| `PANTHER:PTHR11139:SF127` | SERINE_THREONINE-PROTEIN KINASE SMG1-RELATED | 2 | 1 | no | 2/2 | 2/2 | 0 |

## 3. Critical Finding 1: PANTHER 19.0 MSA Misalignment of Vertebrate `SF71` SMG1 C-Insertion

In raw PANTHER 19.0 MSA columns (`PTHR11139.AN.fasta`), **16 of 53 leaves** in `PANTHER:PTHR11139:SF71` (including human `SMG1` `Q96Q15` and mouse `Smg1` `Q8BKX6`) appear to carry non-catalytic residues at the anchor columns (e.g., `Q96Q15` aligns `A3340`, `E3491-I3492-T3493`, `L3496`, `L3510`). Full-length domain and sequence analysis proves this is a **profile-HMM alignment artifact**, not catalytic loss:
- Vertebrate/metazoan SMG1 contains an ~1,165-residue **C-terminal insertion (`C-insertion`, aa 2464-3628 in human `Q96Q15`)** separating its PI3K/PI4K kinase domain (`aa 2124-2463`) from its C-terminal FATC helix (`aa 3629-3661`), whereas all other PIKKs have a short ~150-190 aa PIKK-to-FATC linker.
- PANTHER 19.0 anchored the C-terminal FATC domain of mammalian SMG1 (`3629-3661`) and aligned the immediately preceding C-insertion (`~3300-3530`) against the kinase domain of other PIKKs, excising SMG1's true kinase domain (`2124-2463`) as an unaligned insertion.
- In full-length human `SMG1` (`Q96Q15`), the true catalytic motifs are 100% conserved at **`K2155`**, **`2335-DRHLDN-2340`** (`D2335`, `R2336`, `H2337`, `N2340`; `D2335A` abolishes UPF1 kinase activity, PMID:11331269 / PMID:11544179), and **`2352-HIDYN-2356`** (`D2354`, exactly +19 aa after `D2335`, with `cterm_after_d_mg = 1307` aa). Accounting for this C-insertion restores **52/53 (98.1%)** active-site conservation across `PTHR11139:SF71` (the single remaining non-matching leaf is a partial draft-genome fragment).

## 4. Critical Finding 2: Complete Active-Site Degeneration Across `PTN000124276` (`SF1`, `SF105`, `SF120`)

PAINT places `IRD` loss `NOT GO:0004674` (`protein serine/threonine kinase activity`) at `PANTHER:PTN000124276` (Eukaryota speciation root of the TRRAP/Tra1 clade, 102 leaves across 3 subfamilies):
1. **`PANTHER:PTHR11139:SF1` (`TRANSFORMATION_TRANSCRIPTION DOMAIN-ASSOCIATED PROTEIN`, 98 leaves)**: Every member lacks the `DRHxxN` catalytic loop. Human `TRRAP` (`Q9Y4A5`) carries `M3531` (for `K2717`), `3690-RLNPEM-3695` (`R3690` for `D2870`, `N3692` for `H2872`, `M3695` for `N2875`), and `Y3709` (for `D2889`). Budding-yeast `TRA1` (`P38811`) carries `Q3406`, `3566-NRTPHK-3571` (`N3566`, `T3568`, `K3571`), and `E3585`. Fission-yeast SAGA-specific `tra1` (`Q9HFE8`, leaf `PTN000124318`) carries `3538-NRIPAK-3543` (`N3538`/`I3540`/`K3543`) and NuA4-specific `tra2` (`Q10064`, leaf `PTN000124317`) carries `3494-GRSPQK-3499` (`G3494`/`S3496`/`K3499`) in place of `D`/`H`/`N`.
2. **`PANTHER:PTHR11139:SF105` (`PHOSPHOTRANSFERASES_INOSITOL OR PHOSPHATIDYLINOSITOL KINASE`, 2 Brassicaceae leaves: *Arabidopsis* `TRA1B` `F4JPL2` / `AT4G36080` and *Brassica rapa* `M4D5A2`)**: Despite PANTHER's misleading automated enzymatic subfamily label, `F4JPL2` carries `Q3493`, `G3653-R3654-S3655`, and `K3658` — identical at every substituted position to *Arabidopsis* `TRA1A` (`F4IPJ1` in `SF1`: `Q3517`, `G3677-R3678-S3679`, `K3682`). Both `SF105` proteins are catalytically dead plant Tra1/TRRAP pseudokinase scaffolds of SAGA and NuA4, confirming that `PTN000124276 NOT GO:0004674 IRD` applies to `SF105` as well as `SF1`.
3. **`PANTHER:PTHR11139:SF120` (`NON-SPECIFIC SERINE_THREONINE PROTEIN KINASE`, 2 angiosperm leaves: `W1P9M8`, `A0A078GRU5`)**: C-terminally truncated Tra1-clade sequences (958 aa and 2,523 aa) missing the entire PI3K/PI4K-like and FATC domains (`-` at all active-site columns).

## 5. Tree-Topology Anomalies Affecting PAINT Propagation

- **Misplaced SMG1 clades inside `PTN000124327` (TOR clade)**: Ecdysozoan/protostome `SMG1` (`PANTHER:PTHR11139:SF119`, 12 leaves including *C. elegans* `smg-1` `O01510` and *Drosophila* `Smg1` `Q70PP2`, clade root `PTN008513186`) is nested inside the Bikonts TOR branch (`PTN007490489`) via a spurious `HORIZONTAL_TRANSFER` node (`PTN008513187`), and *Dictyostelium* `SMG1-RELATED` (`PANTHER:PTHR11139:SF127`, 2 leaves including `Q553E9`, clade root `PTN000875936`) sits inside `PTN000124410` (Amoebozoa) under `PTN000124328` (Unikonts TOR). Consequently, TOR-specific IBDs at `PTN000124327` (`GO:0038201`, `GO:0031929`, `GO:0016242`) and `PTN000124328` (`GO:0038202`, `GO:0038203`) over-propagate onto `SF119` and `SF127`.
- **Spurious `HORIZONTAL_TRANSFER` of land-plant `ATM` (`PTN008513213`) inside Bilateria `SF72` (`PTN001673310`)**: PANTHER 19.0 nests 14 bryophyte/tracheophyte ATM orthologs (`PTN008513213`, all with intact `DRHxxN` + `DLG` catalytic motifs) inside `PTN001673310` via `PTN008961842`, which led PAINT curators to place 6 `IRD` blocks at `PTN008513213` — contradicting experimental genetics showing plant ATM mediates DSB repair, gamma-radiation response, DNA damage checkpoint arrest, and telomere protection.

## 6. Key Benchmark & Control Proteins (1-Based Coordinates)

| UniProtKB | Protein | Subfamily | Len (aa) | MSA `K2717` | MSA `D2870` | MSA `H2872` | MSA `N2875` | MSA `D2889` | True `DRHxxN` (pos) | True `HIDxx` `D` (pos) | Active? |
|---|---|---|---:|---|---|---|---|---|---|---|:---:|
| `UniProtKB:Q13315` | ATM (human) | `PANTHER:PTHR11139:SF72` | 3056 | `K2717` | `D2870` | `H2872` | `N2875` | `D2889` | `DRHVQN` (2870) | `HIDLG` (`D2889`) | yes |
| `UniProtKB:P38110` | TEL1 (yeast) | `PANTHER:PTHR11139:SF69` | 2787 | `K2465` | `D2612` | `H2614` | `N2617` | `D2631` | `DRHLNN` (2612) | `HIDLG` (`D2631`) | yes |
| `UniProtKB:Q13535` | ATR (human) | `PANTHER:PTHR11139:SF69` | 2644 | `K2327` | `D2475` | `H2477` | `N2480` | `D2494` | `DRHGEN` (2475) | `HVDFN` (`D2494`) | yes |
| `UniProtKB:Q9VXG8` | mei-41 (fly) | `PANTHER:PTHR11139:SF69` | 2517 | `K2215` | `D2363` | `H2365` | `N2368` | `D2382` | `DRHGEN` (2363) | `HVDFN` (`D2382`) | yes |
| `UniProtKB:P38111` | MEC1 (yeast) | `PANTHER:PTHR11139:SF125` | 2368 | `K2080` | `D2224` | `H2226` | `N2229` | `D2243` | `DRHCEN` (2224) | `HVDFD` (`D2243`) | yes |
| `UniProtKB:Q02099` | rad3 (S. pombe) | `PANTHER:PTHR11139:SF125` | 2386 | `K2083` | `D2230` | `H2232` | `N2235` | `D2249` | `DRHGEN` (2230) | `HVDFN` (`D2249`) | yes |
| `UniProtKB:P78527` | PRKDC (human) | `PANTHER:PTHR11139:SF68` | 4128 | `K3753` | `D3922` | `H3924` | `N3927` | `D3941` | `DRHLNN` (3922) | `GIDFG` (`D3941`) | yes |
| `UniProtKB:P42345` | MTOR (human) | `PANTHER:PTHR11139:SF9` | 2549 | `K2187` | `D2338` | `H2340` | `N2343` | `D2357` | `DRHPSN` (2338) | `HIDFG` (`D2357`) | yes |
| `UniProtKB:P35169` | TOR1 (yeast) | `PANTHER:PTHR11139:SF9` | 2470 | `K2124` | `D2275` | `H2277` | `N2280` | `D2294` | `DRHPSN` (2275) | `HIDFG` (`D2294`) | yes |
| `UniProtKB:O14356` | tor1 (S. pombe) | `PANTHER:PTHR11139:SF122` | 2335 | `K1986` | `D2137` | `H2139` | `N2142` | `D2156` | `DRHPSN` (2137) | `HIDFG` (`D2156`) | yes |
| `UniProtKB:Q96Q15` | SMG1 (human) | `PANTHER:PTHR11139:SF71` | 3661 | `A3340` | `E3491` | `T3493` | `L3496` | `L3510` | `DRHLDN` (2335) | `HIDYN` (`D2354`) | yes |
| `UniProtKB:O01510` | smg-1 (C. elegans) | `PANTHER:PTHR11139:SF119` | 2322 | `K1785` | `D1966` | `H1968` | `N1971` | `D1985` | `DRHLDN` (1966) | `HIDYN` (`D1985`) | yes |
| `UniProtKB:Q553E9` | smgA / DDB_G0275845 (Dictyostelium) | `PANTHER:PTHR11139:SF127` | 2344 | `K1839` | `D2062` | `H2064` | `N2067` | `D2081` | `DRHLDN` (2062) | `HIDYN` (`D2081`) | yes |
| `UniProtKB:Q9Y4A5` | TRRAP (human) | `PANTHER:PTHR11139:SF1` | 3859 | `M3531` | `R3690` | `N3692` | `M3695` | `Y3709` | none | none | no |
| `UniProtKB:P38811` | TRA1 (yeast) | `PANTHER:PTHR11139:SF1` | 3744 | `Q3406` | `N3566` | `T3568` | `K3571` | `E3585` | none | none | no |
| `UniProtKB:Q9HFE8` | tra1 (S. pombe) | `PANTHER:PTHR11139:SF1` | 3699 | `Q3364` | `N3538` | `I3540` | `K3543` | `E3557` | none | none | no |
| `UniProtKB:Q10064` | tra2 (S. pombe) | `PANTHER:PTHR11139:SF1` | 3655 | `Q3316` | `G3494` | `S3496` | `K3499` | `D3513` | none | none | no |
| `UniProtKB:A8WTE8` | trr-1 (C. briggsae) | `PANTHER:PTHR11139:SF1` | 4115 | `K3771` | `P3962` | `T3964` | `Q3967` | `F3981` | none | none | no |
| `UniProtKB:F4IPJ1` | TRA1A (Arabidopsis) | `PANTHER:PTHR11139:SF1` | 3858 | `Q3517` | `G3677` | `S3679` | `K3682` | `D3696` | none | none | no |
| `UniProtKB:F4JPL2` | TRA1B (Arabidopsis, SF105) | `PANTHER:PTHR11139:SF105` | 3834 | `Q3493` | `G3653` | `S3655` | `K3658` | `D3672` | none | none | no |

