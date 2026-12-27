# Bioinformatics Architecture Survey of PANTHER:PTHR46164 (`ATF6, ISOFORM C`)

## 1. Scope and Non-Circular Methodology

`survey_pthr46164.py` surveys the sequence, domain, hydropathy, proteolysis-motif, and multiple-sequence-alignment (MSA) architecture of `PANTHER:PTHR46164` using strictly non-circular sequence and tree inputs (zero GO annotations read):

- **8 reviewed Swiss-Prot entries** in `interpro/panther/PTHR46164/PTHR46164-entries.csv`: `F6VAN0`, `G3V909`, `O35451`, `P18850`, `Q20435`, `Q54Q90`, `Q54WU0`, and `Q99941` (all 8 present as tree leaves).
- **25 indexed PANTHER 19.0 reference-proteome rows** in `.cache/panther/panther-members-19.0.tsv`: 21 tree leaves (`PTHR46164:SF1` 9 leaves: `P18850`, `F6VAN0`, `G3V909`, `F1MDD8`, `A0A8V0YGP2`, `A0A8J0V3Y7`, `A0A8J1N032`, `A0A6I8PWN8`, `Q5RH85`; `PTHR46164:SF2` 8 leaves: `Q99941`, `O35451`, `F7ERH6`, `A4FUY2`, `A0A1L8F8F1`, `A0A1L8F3L8`, `A0A8J1ITA6`, `A0JMK4`; `PTHR46164:SF3` 3 leaves: `Q20435`, `Q8SX87`, `Q54Q90`; `PTHR46164:SF4` 1 leaf: `Q54WU0`) plus 4 secondary human accessions merged into `UniProtKB:P18850` (`O15139`, `Q5VW62`, `Q6IPB5`, `Q9UEC9`, all encoding the identical 670 aa `P18850` `SV=3` polypeptide).
- **54 PANTHER 19.0 tree leaves** and the 660-column family MSA from `PANTHER19.0.sqlite` (`member_architectures.tsv` contains 58 rows = 54 tree leaves + 4 merged secondary human accessions).

## 2. Tree Topology and Paraphyly of `PTHR46164:SF3`

Root node `AN0` (`PANTHER:PTN005284906`, speciation event) bifurcates into two primary eukaryotic clades:

1. **Eumetazoa (`AN1` / `PANTHER:PTN001882766`, 49 leaves)**:
   - Vertebrate duplication node `AN5` (`PANTHER:PTN001119581`) separates `PTHR46164:SF1` (*ATF6-alpha*, 21 leaves) from `PTHR46164:SF2` (*ATF6-beta / CREBL1*, 18 leaves).
   - Basal to vertebrate duplication, 10 invertebrate Eumetazoan single-copy orthologs (including *Drosophila melanogaster* `Atf6` `Q8SX87` and *Caenorhabditis elegans* `atf-6` `Q20435`) retain the root subfamily label `PTHR46164:SF3` (`ATF6, ISOFORM C`).
2. **Dictyostelia / Amoebozoa (`AN97` / `PANTHER:PTN005284914`, duplication node, 5 leaves)**:
   - `AN97` splits into `AN98` / `PANTHER:PTN008192902` (`PTHR46164:SF4`, 2 leaves: *Dictyostelium discoideum* `bzpC` `Q54WU0` and *Dictyostelium purpureum* `F0Z8V5`) and `AN101` / `PANTHER:PTN005284913` (`PTHR46164:SF3`, 3 leaves: *D. discoideum* `bzpL` `Q54Q90` and *D. purpureum* `F0ZD08`, `F0ZD29`).

Consequently, `PTHR46164:SF3` (13 leaves total) is paraphyletic across Eumetazoa (10 leaves under `PTN001882766`) and Dictyostelia (3 leaves under `PTN005284913`).

## 3. Clade-by-Clade Sequence and Domain Architecture Summary

All MSA column numbers below are 1-based in the 660-column PANTHER 19.0 alignment anchored on human ATF6 (`UniProtKB:P18850`, 670 aa, `SV=3`).

| Subfamily & Clade | Tree Leaves | Invariant bZIP Core (`N316/R317/A320/S323/R324`, cols 293/294/297/300/301) | Heptad Leu `L355` (col 332) | N-terminal VN8 TAD (`[DN]F[DN]L[DN]L[MV]P`) | Post-bZIP KD19 >= 1.6 TM Span | Juxtamembrane S1P `R416` (col 401) | Luminal Cys Pair (`C467` col 455 / `C618` col 607) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `PTHR46164:SF1` (`PTN001882766` Eumetazoa) | 21 | 21/21 (100%) | 21/21 (100%) | 10/21 (`P18850`, `H2Q0H3`, `G3RD76`, `F6VAN0`, `G3V909`, `F1MDD8`, `A0A5G2Q9P8`, `A0A9L0REK9`, `A0A337SNW2`, `A0A8I3PUF6`) | 20/21 (`G1K9D2` has KD19 = 1.458 across `369..387:LCVLMLLVFVVWNHDKLRV`) | 21/21 (100%) | 21/21 `C` at col 455; 21/21 `C` at col 607 (21/21 both) |
| `PTHR46164:SF2` (`PTN001882766` Eumetazoa) | 18 | 18/18 (100%) | 18/18 (100%) | 0/18 (0%) | 18/18 (100%) | 18/18 (100%) | 17/18 `C` at col 455 (`F6XUS7` `S467`); 17/18 `C` at col 607 (`M3WNP0` C-terminally truncated at 628 aa); 16/18 both |
| `PTHR46164:SF3` (`PTN001882766` Eumetazoa) | 10 | 10/10 (100%) | 10/10 (100%) | 0/10 (0%) | 10/10 (100%) | 9/10 (`T1FK56` `N734`) | 10/10 `C` at col 455; 9/10 `C` at col 607 (`T1FK56` `G1120`); 9/10 both |
| `PTHR46164:SF3` (`PTN005284914` Dictyostelia) | 3 | 3/3 (100%) | 3/3 (100%) | 0/3 (0%) | 1/3 (`F0ZD08`; absent in `Q54Q90` KD19 = 0.532 and `F0ZD29` KD19 = 0.989) | 0/3 (0%: `Q54Q90` `S189`, `F0ZD08` `S366`, `F0ZD29` `-`) | 0/3 `C` at col 455; 0/3 `C` at col 607 (0/3 both) |
| `PTHR46164:SF4` (`PTN005284914` Dictyostelia) | 2 | 2/2 (100%) | 2/2 (100%) | 0/2 (0%) | 2/2 (`Q54WU0` `497..515`, `F0Z8V5` `450..468`) | 0/2 (0%: `Q54WU0` `N546`, `F0Z8V5` `P506`) | 0/2 `C` at col 455 (`Q54WU0` `S618`, `F0Z8V5` `S597`); 0/2 `C` at col 607 (both `-`) |
| **Total (`PTHR46164`)** | **54** | **54/54 (100%)** | **54/54 (100%)** | **10/54** | **51/54** | **48/54 (48/49 Eumetazoa vs 0/5 Dictyostelia)** | **48/49 & 47/49 Eumetazoa vs 0/5 & 0/5 Dictyostelia** |

## 4. Key Architectural Findings

### 4.1 Family-Wide Conservation of the bZIP DNA-Binding and Coiled-Coil Core (`54/54` Leaves)

Every single leaf (`54/54`, 100%) across all four subfamilies (`SF1`–`SF4`) and both primary clades (Eumetazoa and Dictyostelia) strictly conserves the five canonical DNA-contacting basic-region residues (`N316`, `R317`, `A320`, `S323`, `R324` in `P18850`, MSA cols 293, 294, 297, 300, 301; `N-R-x2-A-x2-S-R`) and leucine-zipper heptad `L355` (MSA col 332):

- `P18850` (human `ATF6`, `SF1`, 670 aa): `N316/R317/A320/S323/R324`, heptads `L334/L348/L355` (`FT DOMAIN 306..369`).
- `F6VAN0` (mouse `Atf6`, `SF1`, 656 aa) & `G3V909` (rat `Atf6`, `SF1`, 656 aa): `N303/R304/A307/S310/R311`, heptads `L321/L335/L342`.
- `Q99941` (human `ATF6B`, `SF2`, 703 aa): `N335/R336/A339/S342/R343`, heptads `L353/L367/L374` (`FT DOMAIN 325..388`).
- `O35451` (mouse `Atf6b`, `SF2`, 699 aa): `N332/R333/A336/S339/R340`, heptads `L350/L364/L371` (`FT DOMAIN 322..385`).
- `Q8SX87` (*Drosophila* `Atf6`, `SF3`, 741 aa): `N294/R295/A298/S301/R302`, heptads `L312/L326/L333` (`FT DOMAIN 286..337`).
- `Q20435` (*C. elegans* `atf-6`, `SF3`, 589 aa): `N256/R257/A260/S263/R264`, heptads `M274/L288/L295` (`FT DOMAIN 250..299`).
- `Q54Q90` (*D. discoideum* `bzpL`, `SF3`, 530 aa): `N65/R66/A69/S72/R73`, heptads `L83/L97/L118` (`FT DOMAIN 55..118`).
- `Q54WU0` (*D. discoideum* `bzpC`, `SF4`, 804 aa): `N425/R426/A429/S432/R433`, heptads `L443/Y457/L464` (`FT DOMAIN 415..478`).

### 4.2 Eumetazoan Type-II Transmembrane Sensor, S1P/S2P Proteolysis, and Luminal Disulfide Cysteines vs Dictyostelium Divergence

Across Eumetazoa (`PTN001882766`, 49 leaves), the family displays a conserved C-terminal transmembrane and luminal sensor module that is absent from Dictyostelia (`PTN005284914`, 5 leaves):

1. **Single-pass type-II transmembrane helix and S2P intramembrane helix-breaking residues**:
   - All 49 Eumetazoan proteins possess a hydrophobic transmembrane segment C-terminal to the leucine zipper (`48/49` exceed Kyte-Doolittle 19-aa mean >= 1.6, and the sole marginal vertebrate sequence `G1K9D2` still carries `369..387:LCVLMLLVFVVWNHDKLRV`, KD19 = 1.458). Intramembrane S2P-destabilizing `N391/P394` (`P18850`, cols 373/376) is conserved across vertebrate `SF1` (`N378/P381` in `F6VAN0`, `G3V909`) and `SF2` (`N410/P413` in `Q99941`; `N407/P410` in `O35451`), and as polar helix-breakers in invertebrate `SF3` (`N404/N407` in `Q8SX87`; `S341/N344` in `Q20435`).
   - In *D. discoideum* `bzpL` (`Q54Q90`, `PTHR46164:SF3`, 530 aa), the maximum 19-aa Kyte-Doolittle score anywhere C-terminal to the bZIP domain is `0.532` (`369..387:TINAGHHMIIPTESLILSS`), and `bzpL-uniprot.txt` contains zero `FT TRANSMEM` features; `Q54Q90` is a soluble low-complexity/poly-Asn nuclear bZIP protein lacking a transmembrane anchor.
   - In *D. discoideum* `bzpC` (`Q54WU0`, `PTHR46164:SF4`, 804 aa), `bzpC-uniprot.txt` likewise contains zero `FT TRANSMEM` features; although an unannotated hydrophobic stretch exists at `497..515` (`FSKNFGIILFLFLFGSFIL`, KD19 = 1.879), `Q54WU0` lacks both the juxtamembrane S1P `R-x-x-[L/R]` motif (`N546/V550` at cols 401/404; `fullseq_juxta_s1p=none`) and both luminal disulfide cysteines (`S618/-` at cols 455/607).
2. **Luminal juxtamembrane S1P recognition motif (`R416-x-x-L419`, cols 401..404)**:
   - `48/49` Eumetazoan leaves conserve the P4 arginine at MSA col 401 (`R416` in `P18850` `RRHLL`; `R403` in `F6VAN0`/`G3V909` `RRHLL`; `R437` in `Q99941` `RRHLL`; `R434` in `O35451` `QRHLL`; `R436` in *Drosophila* `Q8SX87` `NRRLL`; `R370` in *C. elegans* `Q20435`), whereas `0/5` Dictyostelium leaves carry arginine at col 401 (`Q54Q90` `S189`, `Q54WU0` `N546`, `F0Z8V5` `P506`, `F0ZD08` `S366`, `F0ZD29` gap).
3. **Luminal disulfide-forming cysteine pair (`C467` col 455 and `C618` col 607)**:
   - `48/49` Eumetazoan leaves conserve `C467` (col 455) and `47/49` conserve `C618` (col 607), including all 7 reviewed/reference Eumetazoan orthologs (`P18850` `C467/C618`, `F6VAN0` `C454/C604`, `G3V909` `C454/C604`, `Q99941` `C501/C647`, `O35451` `C498/C644`, `Q8SX87` `C508/C667`, `Q20435` `C400/C569`). By contrast, `0/5` Dictyostelium leaves retain either cysteine (`Q54Q90` has `S204/S339`; `Q54WU0` has `S618/-`).

### 4.3 Mammalian `SF1` (`ATF6`) vs `SF2` (`ATF6B`) Transactivation-Domain Divergence (VN8 Motif)

In eutherian `PTHR46164:SF1` (`10/21` `SF1` leaves: `P18850`, `H2Q0H3`, `G3RD76`, `F6VAN0`, `G3V909`, `F1MDD8`, `A0A5G2Q9P8`, `A0A9L0REK9`, `A0A337SNW2`, `A0A8I3PUF6`), the N-terminal transactivation domain contains the conserved VP16-like 8-amino-acid VN8 motif `[DN]F[DN]L[DN]L[MV]P` (`D61-F62-D63-L64-D65-L66-M67-P68` in human `P18850`; `N51-F52-D53-L54-D55-L56-M57-P58` in mouse `F6VAN0` and rat `G3V909`), which couples high-potency transcriptional activation with rapid proteasomal turnover. All `18/18` `PTHR46164:SF2` (`ATF6B`) leaves lack the VN8 consensus (`0/18`; aligned positions `64..71` in human `Q99941` are `D64-F65-G66-L67-D68-L69-S70-P71` and `61..68` in mouse `O35451` are `D61-F62-G63-L64-D65-L66-S67-P68`, substituting `D->G` and `M->S`), while retaining 5 conserved luminal N-glycosylation sites (`FT CARBOHYD` `476, 505, 610, 627, 676` in `Q99941`; `473, 502, 607, 624, 673` in `O35451`).

## 5. Full-Sequence vs PANTHER 19.0 MSA and UniProt Coordinate Reconciliation

1. **Full-sequence regex vs MSA projection**:
   - The `BZIP_BASIC_RE` full-sequence scan (`N[A-Z][A-Z][ASCR][A-Z][A-Z][CS]R`) matches `54/54` tree leaves at the exact start residue projected onto MSA col 293 (`N316` in `P18850`), with zero unaligned basic-motif insertions.
   - In mouse `Atf6b` (`O35451`), the juxtamembrane regex `R[A-Z]{2}[LR]` first matches `RMSR@424` (upstream of the canonical S1P site), whereas MSA cols 400..404 align `Q433-R434-H435-L436-L437` (`SITE 437..438`), confirming that `R434-H435-L436-L437` (`R-x-x-L` starting at `R434`, col 401) is the orthologous S1P site matching `Q99941` `R437-H438-L439-L440` (`SITE 440..441`).
   - In *C. elegans* `atf-6` (`Q20435`), MSA cols 401..404 carry `R370-S371-I372-T373` (substituting P1 `L->T`), while an overlapping juxtamembrane `R-x-x-R` dibasic motif sits immediately upstream at `R367-H368-G369-R370` (`RHGR@367`).
2. **PANTHER 19.0 sequence vs current UniProtKB sequence versions**:
   - Among the 25 indexed reference-proteome rows, 20 of the 21 tree leaves have 100% identical sequences between `PANTHER19.0.sqlite` and current UniProtKB, and 4 rows (`O15139`, `Q5VW62`, `Q6IPB5`, `Q9UEC9`) are secondary accessions merged into `P18850` (670 aa, `SV=3`).
   - Exactly 1 indexed leaf differs in sequence version: bovine `ATF6` (`UniProtKB:F1MDD8`, `PTHR46164:SF1`) is 657 aa in `PANTHER19.0.sqlite` (`N304/R305/A308/S311/R312`, `C455/C605`) vs 649 aa in current UniProtKB `SV=4` (an 8-aa N-terminal truncation shifting all downstream residue numbers by `-8` while preserving every bZIP, TM, S1P, and luminal Cys motif).
3. **Stale `FT TRANSMEM` coordinate in `UniProtKB:F6VAN0` (`genes/mouse/Atf6/Atf6-uniprot.txt`)**:
   - Mouse `Atf6` (`F6VAN0`, 656 aa, `SV=2`) has a `-13` aa N-terminal offset relative to human `ATF6` (`P18850`, 670 aa, `SV=3`), reflected in `FT DOMAIN 293..356` (human `306..369`) and `FT SITE 406..407` (human `419..420`). However, `Atf6-uniprot.txt` retains unshifted `FT TRANSMEM 378..398` (overlapping `FT REGION 391..429 /note="Disordered"`), whereas Kyte-Doolittle scanning and MSA projection place the true hydrophobic transmembrane helix of `F6VAN0` at `365..385` (`AVCVMIVLAFIMLNYGPMSML`; peak 19-aa window `366..384`, KD19 = 1.911, intramembrane `N378/P381`).
