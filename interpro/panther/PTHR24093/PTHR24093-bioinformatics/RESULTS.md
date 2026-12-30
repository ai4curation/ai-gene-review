# Non-circular sequence, active-site, and domain-architecture survey of PANTHER:PTHR24093

## 1. Scope and Non-Circular Methodology

`PANTHER:PTHR24093` (*CATION TRANSPORTING ATPASE*) in PANTHER 19.0 comprises **883 leaf sequences across 118 species and 63 subfamilies** rooted at pre-LUCA duplication node `PTN000642960`. To avoid circularity with Gene Ontology or PAINT annotations, `interpro/panther/PTHR24093/PTHR24093-bioinformatics/analyze.py` reads **zero** `*-goa.tsv` and **zero** `*-paint.tsv` files. Instead, it analyzes:

1. Ungapped canonical amino-acid sequences and pinned sequence versions (`SV`) for all **42 reviewed UniProtKB/Swiss-Prot entries** in `PTHR24093-entries.csv` plus **13 clade-spanning reference-proteome controls** (`survey.tsv`, 55 total proteins).
2. All **883 full-length ungapped leaf sequences** and internal speciation/duplication nodes in `PANTHER19.0.sqlite`.

All coordinates reported below and in `survey.tsv` are **1-based native Met1-inclusive positions** verified directly against ungapped canonical sequences.

---

## 2. Deep Phylogenetic Architecture of `PANTHER:PTHR24093`

Across all 883 PANTHER 19.0 leaves and 55 surveyed reference proteins, **0/883 (0.0%)** carry N-terminal `GMxCXXC` / `[GAV]MTCxxC` heavy-metal-associated (`HMA`) ferredoxin folds (`hma_gmxcxxc_count = 0` in 55/55 surveyed proteins), confirming that `PTHR24093` contains **no P1B heavy-metal (`Cu+`/`Zn2+`/`Cd2+`) ATPases**. Instead, the pre-LUCA root `PTN000642960` bifurcates into two ancient P-type cation-pump radiations with distinct substrate specificities, stoichiometries, regulatory autoinhibitory tails, and target membranes:

| Clade (`AN` / `PTN`) | Taxonomic Span | Leaves (Subfamilies) | `DKTGT` Asp (`D`) | TM4 Central Residue | TM6 Site II `Asp` Position | Regulatory Tail Architecture | Experimentally Established Substrate & Compartment |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **`PTN000756715` (`AN1516`)** | LUCA (`Bacteria` + `Amoebozoa` + `Angiospermae`) | 30 (`SF128` [28], `SF525` [2]) | 29/30 (`D`) | `E` (10: bacterial `MgtA`/`MgtB` + *Dictyostelium* `PEMLP`), `Q` (14: angiosperm `PQMLP`), `N` (3) | `D` (10: `IQNLL[YM]D`), `S` (10: `TQNFIYS`), `N` (4) | Short N-tail (90–237 aa), short C-tail (253–254 aa); `0` N- or C-CaMBD | **P3B `Mg2+`-importing ATPases** (`E. coli` `MgtA` `P0ABB8`, *Salmonella* `MgtB` `P22036`) at bacterial plasma membrane; uncharacterized angiosperm `PQMLP` clade (`K7L6G0`) |
| **`PTN001185452` (`AN1483`)** | Eubacteria | 20 (`SF506` [12], `SF508` [5], `SF513` [3]) | 19/20 (`D`) | `E` (17: `PEGLP`/`PEGLV`/`PEGMP`), `K` (1: `S. pneumoniae` `CaxP` `Q8DNY2` `PKGIA`) | `D` (6: `SF513` `LVN[LM]LTD`), `S` (2: `WLNMINS`), `A` (1: `CtpF` `WINMTTA`) | `SF506`/`SF508`: compact (778–905 aa); `SF513` (`CtpI`/`CtpH`): ~800–896 aa non-HMA N-extension (1539–1632 aa total); `0` CaMBD | Bacterial `Ca2+` exporters/importers (`M. tuberculosis` `CtpF` `P9WPS9`, `CtpE` `P9WPT1`, `S. pneumoniae` `CaxP` `Q8DNY2`) and uncharacterized giant Actinobacterial `CtpI`/`CtpH` (`SF513`) |
| **`PTN008394370` (`AN1466`)** | Eukaryota (`Fungi` + `Chlorophyta` + `Amoebozoa`) | 9 (`SF506` [9]) | 9/9 (`D`) | `E` (7: `PEGLP`) | `S` (2: `LVNLITS`) / divergent (7) | Compact C-tail (~294–393 aa); `0` CaMBD | Divergent eukaryotic P2A/Pma1-like cation pumps (`A7E5Q3`, `A0A2K3DFJ0`) |
| **`PTN001184744` (`AN6`)** | Metazoa + Choanoflagellida (under `PTN000643814`) | 120 (`SF369` [27], `SF245` [23], `SF377` [22], `SF284` [21], `SF435` [19], `SF253`, `SF451`, `SF523`) | 115/120 (`D`) | `E` (115: `PEGLP`) | `D` (110: `W[VI]NLIMD`), `N` (1) | **Extended C-terminal tail (414–465 aa post-`GDGxND`) with amphipathic Trp `C-CaMBD` (`91/120`)** and canonical `b`-splice class I PDZ motif `-ETS[LV]` | **Animal plasma-membrane `PMCA` `Ca2+` exporters** (`ATP2B1`–`ATP2B4`, *C. elegans* `mca-3`, *Drosophila* `PMCA`); obligate vertebrate `NPTN`/`BSG` heteromers |
| **`PTN002515583` (`AN232`)** | Fungi (under `PTN000643846`) | 26 (`SF369` [19], `SF346` [3], `SF423` [2], `SF424` [2]) | 25/26 (`D`) | `E` (25: `PEGLP`) | `D` (24: `W[VI]NLIMD`), `N` (1) | **Truncated/divergent C-tail (`0/26` C-CaMBD, `0/26` N-CaMBD)** | **Fungal vacuolar-membrane `PMC1` `Ca2+` pumps** (*S. cerevisiae* `PMC1` `P38929`, *S. pombe* `pmc1` `Q9HDW7`, *C. neoformans* `PMC1` `J9VQQ3`) sequestering cytosolic `Ca2+` into the vacuole |
| **`PTN002378557` (`AN280`)** | Amoebozoa (under `PTN000643814`) | 12 (`SF369` [8], `SF425` [2], `SF477` [2]) | 11/12 (`D`) | `E` (10: `PEGLP`) | `D` (10: `WVNLIMD`) | **Calmodulin-independent C-tail (`0/12` C-CaMBD, `0/12` N-CaMBD)** | **Contractile-vacuole `Ca2+` ATPases** (*D. discoideum* `patA` `P54678`) |
| **`PTN007772957` (`AN298`)** | Viridiplantae + SAR Bikonts (under `PTN000643814`) | 666 (`SF369` [128], `SF434` [93], `SF462` [55], `SF474` [50], `SF509` [41], `SF438`, `SF467`, `SF520`, `SF530`, `SF455`, ...) | 577/666 (`D`) | `E` (566: `PEGLP`) | `D` (525: `WVN[LM]IMD`), `N` (1) | **Domain-swapped N-terminal tail (267–321 aa pre-`TGES`) carrying amphipathic Trp `N-CaMBD` (`130` leaves)** + short C-tail (255–290 aa post-`GDGxND`) | **Plant/protist `ACA` P2B `Ca2+` pumps across four distinct membranes**: plastid inner envelope (`ACA1` `SF467`), ER (`ACA2` `SF474`), vacuolar tonoplast (`ACA4` `SF438`, `ACA11` `SF462`), and plasma membrane (`ACA8` `SF369`, `ACA9` `SF520`, `ACA10` `SF530`, `ACA12` `SF455`) |

*(Note: Missing `DKTGT`/`PEGLP` counts in large reference-proteome clades correspond to partial genome-annotation fragments in PANTHER 19.0 rather than evolved pseudoenzymes; 55/55 full-length surveyed proteins in `survey.tsv` retain the catalytic `DKTGT` aspartate.)*

---

## 3. Native Catalytic, Cation-Binding, and Regulatory Coordinates Across Key Proteins

Anchored on human **PMCA1 (`ATP2B1`, `UniProtKB:P20020`, `SV=4`, 1220 aa)** — for which the 4.1 Å cryo-EM structure in obligate 1:1 complex with neuroplastin (`NPTN`, `PDB:6A69`) defines the single-Site-II `1 Ca2+ : 1 ATP` transport pathway and TM10 subunit interface — native motif positions across representative members are:

| Accession (`SV`) | Gene (Organism) | Subfamily | Length | A-domain `[TS]GE[SATFP]` | TM4 Motif (`X` Pos) | P-domain `DKTGT` (`Asp` Pos) | P-domain `GDGxND` (`Asp1`/`Asp2`) | TM6 Site II Dyad (`Asn`/`Asp` Pos) | N-CaMBD (Pos) | C-CaMBD `Trp` (Pos & Motif) | C-PDZ |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| `P20020` (`4`) | `ATP2B1` (*H. sapiens*) | `SF245` | 1220 | `244-TGES-247` | `PEGLP` (`Glu433`) | `DKTGTLT` (`Asp475`) | `TGDGTND` (`797`/`801`) | `WVNLIMD` (`Asn891`/`Asp895`) | `-` | `Trp1107` (`WFRGLNR`) | `ETSL` |
| `Q01814` (`2`) | `ATP2B2` (*H. sapiens*) | `SF377` | 1243 | `242-TGES-245` | `PEGLP` (`Glu457`) | `DKTGTLT` (`Asp499`) | `TGDGTND` (`820`/`824`) | `WVNLIMD` (`Asn914`/`Asp918`) | `-` | `Trp1130` (`WFRGLNR`) | `ETSL` |
| `Q16720` (`3`) | `ATP2B3` (*H. sapiens*) | `SF284` | 1220 | `245-TGES-248` | `PEGLP` (`Glu431`) | `DKTGTLT` (`Asp473`) | `TGDGTND` (`794`/`798`) | `WVNLIMD` (`Asn888`/`Asp892`) | `-` | `Trp1104` (`WFRGLNR`) | `ETSL` |
| `P23634` (`2`) | `ATP2B4` (*H. sapiens*) | `SF435` | 1241 | `240-TGES-243` | `PEGLP` (`Glu423`) | `DKTGTLT` (`Asp465`) | `TGDGTND` (`785`/`789`) | `WVNLIMD` (`Asn879`/`Asp883`) | `-` | `Trp1093` (`WFRGLNR`) | `ETSV` |
| `Q95XP5` (`1`) | `mca-3` (*C. elegans*) | `SF369` | 1234 | `214-TGES-217` | `PEGLP` (`Glu390`) | `DKTGTLT` (`Asp432`) | `TGDGTND` (`765`/`769`) | `WVNLIMD` (`Asn859`/`Asp863`) | `-` | `Trp1070` (`WVRGLTR`) | `-` |
| `G5EFR6` (`1`) | `mca-1` (*C. elegans*) | `SF253` | 1252 | `273-TGES-276` | `PEGLP` (`Glu437`) | `DKTGTLT` (`Asp479`) | `TGDGTND` (`822`/`826`) | `WINLIMD` (`Asn916`/`Asp920`) | `-` | `Trp1132` (`WVRGMFI`) | `-` |
| `P38929` (`1`) | `PMC1` (*S. cerevisiae*) | `SF369` | 1173 | `243-TGES-246` | `PEGLP` (`Glu403`) | `DKTGTLT` (`Asp445`) | `TGDGTND` (`841`/`845`) | `WINLIMD` (`Asn937`/`Asp941`) | `-` | `-` (absent; 328-aa C-tail) | `-` |
| `Q9HDW7` (`1`) | `pmc1` (*S. pombe*) | `SF369` | 1292 | `366-TGET-369` | `PEGLP` (`Glu503`) | `DKTGTLT` (`Asp545`) | `TGDGTND` (`881`/`885`) | `WVNLIMD` (`Asn977`/`Asp981`) | `-` | `-` (absent) | `-` |
| `P54678` (`2`) | `patA` (*D. discoideum*) | `SF369` | 1115 | `218-TGES-221` | `PEGLP` (`Glu343`) | `DKTGTLT` (`Asp385`) | `TGDGTND` (`678`/`682`) | `WVNLIMD` (`Asn796`/`Asp800`) | `-` | `-` (absent) | `-` |
| `Q37145` (`3`) | `ACA1` (*A. thaliana*) | `SF467` | 1020 | `290-TGES-293` | `PEGLP` (`Glu414`) | `DKTGTLT` (`Asp456`) | `TGDGTND` (`758`/`762`) | `WVNMIMD` (`Asn852`/`Asp856`) | `22-LQRWRKLCWIVKNPKRRFR-40` | `-` (258-aa C-tail) | `-` |
| `O81108` (`1`) | `ACA2` (*A. thaliana*) | `SF474` | 1014 | `288-TGES-291` | `PEGLP` (`Glu412`) | `DKTGTLT` (`Asp454`) | `TGDGTND` (`755`/`759`) | `WVNMIMD` (`Asn849`/`Asp853`) | `20-LEKWRNLCGVVKNPKRRFR-38` | `-` (255-aa C-tail) | `-` |
| `O22218` (`1`) | `ACA4` (*A. thaliana*) | `SF438` | 1030 | `285-SGES-288` | `PEGLP` (`Glu409`) | `DKTGTLT` (`Asp451`) | `TGDGTND` (`749`/`753`) | `WVNMIMD` (`Asn843`/`Asp847`) | `20-RQRWRSSVSIVK-31` | `-` (277-aa C-tail) | `-` |
| `Q9M2L4` (`1`) | `ACA11` (*A. thaliana*) | `SF462` | 1025 | `285-SGES-288` | `PEGLP` (`Glu409`) | `DKTGTLT` (`Asp451`) | `TGDGTND` (`746`/`750`) | `WVNMIMD` (`Asn840`/`Asp844`) | `20-RQRWRSSVGLVK-31` | `-` (275-aa C-tail) | `-` |
| `Q9LF79` (`1`) | `ACA8` (*A. thaliana*) | `SF369` | 1074 | `308-TGES-311` | `PEGLP` (`Glu440`) | `DKTGTLT` (`Asp482`) | `TGDGTND` (`785`/`789`) | `WVNLIMD` (`Asn879`/`Asp883`) | `44-LQQWRKAALVLNASRRFR-61` | `-` (285-aa C-tail) | `-` |
| `P9WPS9` (`1`) | `ctpF` (*M. tuberculosis*) | `SF506` | 905 | `174-TGES-177` | `PEGLP` (`Glu291`) | `DKTGTLT` (`Asp333`) | `TGDGVND` (`643`/`647`) | `WINMTTA` (`Asn737`/`Ala741`) | `-` | `-` (258-aa C-tail) | `-` |
| `Q8DNY2` (`1`) | `caxP` (*S. pneumoniae*) | `SF508` | 778 | `150-TGES-153` | `PKGIA` (`Lys256`) | `DKTGTIT` (`Asp298`) | `TGDGVND` (`532`/`536`) | divergent (`Ile629`) | `-` | `-` (242-aa C-tail) | `-` |
| `P9WPS5` (`1`) | `ctpI` (*M. tuberculosis*) | `SF513` | 1632 | `897-TGES-900` | `PEGLP` (`Glu1011`) | `DKTGTLT` (`Asp1053`) | `VGDGAND` (`1340`/`1344`) | `LVNLLTD` (`Asn1435`/`Asp1439`) | `-` | `-` (288-aa C-tail) | `-` |
| `P0ABB8` (`1`) | `mgtA` (*E. coli*) | `SF525` | 898 | `213-TGES-216` | `PEMLP` (`Glu331`) | `DKTGTLT` (`Asp373`) | `MGDGIND` (`641`/`645`) | `IQNLLYD` (`Asn734`/`Asp738`) | `-` | `-` (253-aa C-tail) | `-` |
| `P22036` (`3`) | `mgtB` (*S. typhimurium*) | `SF128` | 908 | `210-SGES-213` | `PEMLP` (`Glu337`) | `DKTGTLT` (`Asp379`) | `LGDGIND` (`650`/`654`) | `IQNLMYD` (`Asn743`/`Asp747`) | `-` | `-` (254-aa C-tail) | `-` |
| `K7L6G0` (`1`) | `GLYMA_08G132600` (*G. max*) | `SF128` | 752 | `91-TGES-94` | `PQMLP` (`Gln168`) | `DKTGTLT` (`Asp210`) | `LGDGVND` (`494`/`498`) | `TQNFIYS` (`Asn587`/`Ser591`) | `-` | `-` (254-aa C-tail) | `-` |

---

## 4. Key Mechanistic Conclusions for Family and Gene Curation

1. **Single-Site-II `1 Ca2+ : 1 ATP` Stoichiometry in Eukaryotic P2B Pumps (`PTN000643814`)**: Unlike two-site SERCA (`P2A`, `2 Ca2+ : 1 ATP`), eukaryotic P2B pumps (`ATP2B1`–`ATP2B4`, `mca-3`, `PMC1`, `ACA*`) replace the acidic SERCA Site I ligands in TM5 and TM8 with neutral side chains (`Ala866` in TM5 and `Gln983`/`Thr` in TM8 of human `ATP2B1`), retaining only **Site II** coordinated by TM4 **`Glu433`** (`PEGLP`), TM6 **`Asn891`** and **`Asp895`** (`WVNLIMD`), and backbone carbonyls of `Val430`/`Ile435`.
2. **Mixed Subfamily `PTHR24093:SF369` Unites Plasma-Membrane (`mca-3`, `ACA8`) and Intracellular Vacuolar (`PMC1`, `pmc1`, `patA`) Pumps**: Because PANTHER classifies pre-duplication / basal P2B pumps across kingdoms into `PTHR24093:SF369` (`182` leaves), `SF369` mixes metazoan plasma-membrane `PMCA`/`mca-3` (`Q95XP5`, with C-terminal `CaMBD` `Trp1070`) and plant plasma-membrane `ACA8` (`Q9LF79`, with N-terminal `CaMBD` `44-LQQWRKAALVLNASRRFR-61`) alongside fungal vacuolar-membrane `PMC1`/`pmc1` (`P38929`, `Q9HDW7`, `J9VQQ3`) and amoebozoan contractile-vacuole `patA` (`P54678`), which **completely lack both N- and C-terminal `CaMBD` helices (`0/26` in `PTN002515583`, `0/12` in `PTN002378557`)** and sequester cytosolic `Ca2+` into vacuoles rather than across the plasma membrane.
3. **PANTHER Subfamily Naming Artifact in Plant `ACA` Endomembrane Subfamilies (`SF474`, `SF438`, `SF462`, `SF467`)**: Several plant subfamilies carry legacy `"PLASMA MEMBRANE-TYPE"` labels reflecting P2B sequence homology despite experimentally demonstrated localization to the **endoplasmic reticulum** (`ACA2` `O81108`, `SF474`), **plant vacuolar tonoplast** (`ACA4` `O22218`, `SF438`; `ACA11` `Q9M2L4`, `SF462`), and **plastid inner envelope** (`ACA1` `Q37145`, `SF467`).
4. **Basal `PTN000756715` (`SF128`/`SF525`) Is a `Mg2+` Pump (`P3B`) Clade, Not a `Ca2+` Pump Clade**: Bacterial `MgtA` (`P0ABB8`, `P36640`) and `MgtB` (`P22036`) carry `PEMLP` in TM4 and `IQNLL[YM]D` in TM6 and mediate `Mg2+` import (`GO:0015444`), whereas 14/18 angiosperm `SF128` leaves (`PTN004669075`, e.g., `K7L6G0` and *Populus* `A0A2K2AGZ8`) substitute the TM4 `Glu` with neutral **`Gln`** (`PQMLP`) and TM6 `Asp` with **`Ser`** (`TQNFIYS`).
