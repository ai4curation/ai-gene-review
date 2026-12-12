# Non-Circular Sequence and Structural Domain Survey of PANTHER:PTHR23069

## Overview and Survey Scope

`PANTHER:PTHR23069` (*AAA DOMAIN-CONTAINING*) is a conserved eukaryotic family of multidomain type II AAA+ ATPases spanning 171 reference-proteome leaves across 89 species under Eukaryota root `PANTHER:PTN000552695` (`Unikonts` `PANTHER:PTN000552696`, 71 leaves; `Bikonts` `PANTHER:PTN007729233`, 100 leaves), partitioned into six PANTHER 19.0 subfamilies (`PTHR23069:SF0`, `PTHR23069:SF4`, `PTHR23069:SF5`, `PTHR23069:SF7`, `PTHR23069:SF10`, and `PTHR23069:SF11`).

Using `member_survey.py` (with zero GO annotation input), we surveyed 36 unique UniProtKB entries (`member_architectures.tsv`) covering all 11 reviewed Swiss-Prot proteins in `PTHR23069-entries.csv`, all 28 reference-proteome proteins in `panther-members-19.0.tsv`, and representative tree leaves for `PTHR23069:SF10` (`B6K1H7`), `PTHR23069:SF11` (`M4EUG7`, `A0A078FD79`), green-algal `PTHR23069:SF7` (`A0A2K3DMH1`), and the Bikont root seed `Q385D4` (*Trypanosoma brucei*).

## 1. Domain Architecture Across Clades and Subfamilies

Across the 36 surveyed proteins, four distinct domain-architectural regimes are resolved strictly from InterPro/Pfam/PROSITE signatures and primary sequences:

1. **Canonical Tandem-AAA+ + C-terminal Bromodomain Architecture (`SF0`, `SF4`, `SF5`, `SF10`, `SF11`; 31/36 surveyed members)**:
   - Comprises an N-terminal low-complexity acidic region, an active `AAA1` (D1) ATPase module (`IPR003593` `AAA+_ATPase`, `IPR003959` `ATPase_AAA_core`, `IPR041569` `AAA_lid_3`), a catalytically degenerate `AAA2` (D2) structural ring, a C-terminal bromodomain (`IPR001487` `Bromodomain` / `IPR036427` `Bromodomain-like_sf`), and a C-terminal helical linker/collar domain (`IPR061960` `ATAD2_C` in metazoan and fission yeast orthologs) that packs back into the split `AAA2` helical bundle.
   - Note on canonical mouse Swiss-Prot `Atad2` (`UniProtKB:Q8CDM1`, `SV=1`, 1040 aa): starts at `MSLLKMRR...` and represents the separate testis-predominant short transcript isoform `ATAD2S` lacking the first 350 residues of full-length 1390-aa human `ATAD2` (`UniProtKB:Q6PL18`, `SV=1`) and the 1364-aa somatic/ES-cell mouse `ATAD2L` isoform (`AAH94613.1` / `NP_081711.2`), shifting all downstream domain and residue coordinates in `Q8CDM1` by `-345` to `-351` residues (`AAA1` Walker A at `122..129`, bromodomain at `629..741`) while preserving the entire `AAA1`, `AAA2`, bromodomain, and C-terminal architecture intact. Similarly, Sumatran orangutan `Q5RDX4` (`SV=1`, 1091 aa) lacks the N-terminal 299-aa acidic segment (`AAA1` Walker A at `298..305`, bromodomain at `811..923`).
2. **Kinetoplastid Tandem-AAA+ + Divergent Bromodomain-Like Bundle (`Q385D4`, *Trypanosoma brucei*, `PTHR23069:SF0`)**:
   - Retains `IPR003593`/`IPR003959`/`IPR041569` (`AAA1`), the degenerate `AAA2` module, and a C-terminal `IPR036427` (`Bromodomain-like_sf`) four-helix bundle, but lacks the canonical `IPR001487`/`PF00439` bromodomain profile.
3. **Viridiplantae `PTHR23069:SF7` N-terminal `EPHD` + Tandem-AAA+ Clade Lacking a Bromodomain (`PANTHER:PTN000552771`, 43 tree leaves; 3/36 surveyed members: `Q9LIM2` *Arabidopsis thaliana* `BRP1`/`At3g15120`, `A0A2K1YK63` *Populus trichocarpa*, `A0A2K3DMH1` *Chlamydomonas reinhardtii*)**:
   - Following the ancestral Viridiplantae duplication `PANTHER:PTN004599801`, sister clade `PANTHER:PTN004599858` (`SF0` + *Brassica* `SF11`, 54 leaves, including *A. thaliana* `At1g05910`/`BRAT1` `F4IAE9`) retained the canonical C-terminal bromodomain (`IPR001487`), whereas `PANTHER:PTN000552771` (`PTHR23069:SF7`, 43 leaves) completely lost the C-terminal bromodomain (`IPR001487`/`IPR036427` absent in all surveyed `SF7` members) and acquired an N-terminal extended PHD zinc-finger domain (`IPR034732` `EPHD` / `PF13771` `zf-HC5HC2H` / `PS51805`, e.g. `528..640` in `Q9LIM2` and `254..375` in `A0A2K1YK63`) upstream of the conserved `AAA1`–`AAA2` core.
4. **Out-of-Tree Microsporidian Spore Wall Precursor Recruited by Low-Complexity HMM Bias (`UniProtKB:Q95WA4`, *Encephalitozoon intestinalis* `SWP2`, `PTHR23069:SF0` in `PTHR23069-entries.csv`)**:
   - `UniProtKB:Q95WA4` (1002 aa, `SV=1`, not a leaf of the 171-leaf PANTHER reference-proteome tree) is a secreted spore wall precursor with an N-terminal signal peptide (`FT SIGNAL 1..18`) and 50+ tandem copies of a 12-residue acidic repeat (`EEGEDKDNTGEG` across `349..1002`). `Q95WA4` lacks `IPR003593`, `IPR003959`, `IPR027417`, `IPR041569`, `IPR001487`, `IPR036427`, and `IPR034732`, and contains zero Walker A, pore-loop, Walker B, Sensor-1, arginine-finger, or bromodomain motifs; its `IPR045199`/`PTHR23069:SF0` match is a compositional false positive driven by acidic repeats matching the disordered acidic N-terminus of ATAD2/Yta7 proteins.

## 2. Conservation of Active `AAA1` (D1) Versus Catalytically Degenerate `AAA2` (D2)

Excluding the non-homologous microsporidian spore wall repeat protein `Q95WA4`, **35 out of 35 (100%)** eukaryotic `PTHR23069` proteins across all six subfamilies (`SF0`, `SF4`, `SF5`, `SF7`, `SF10`, `SF11`) strictly conserve the complete `AAA1` (D1) catalytic machinery and central pore-loop 1 aromatic staircase, while **35 out of 35 (100%)** exhibit complete catalytic degeneration of the `AAA2` (D2) nucleotide-binding pocket:

- **Anchor coordinates on human `ATAD2` (`UniProtKB:Q6PL18`, `SV=1`, 1390 aa)**:
  - **Walker A P-loop (`467..474`, `GPPGTGKT`)**: invariant catalytic lysine **`Lys473`** (`35/35` Lys).
  - **Central pore-loop 1 staircase (`504..508`, `KWVGE`)**: conserved aromatic **`Trp505`** (`32/35` Trp across `SF0`, `SF4`, `SF5`, `SF10`, `SF11`; conservatively substituted to **`Tyr`** in `KYVGD`/`KYHGD` across `3/3` Viridiplantae `SF7` members: `Tyr808` in `Q9LIM2`, `Tyr541` in `A0A2K1YK63`, `Tyr415` in `A0A2K3DMH1`).
  - **Walker B motif (`527..534`, `IIFFDEID`)**: Mg2+-coordinating **`Asp531`** and catalytic water-activating **`Glu532`** (`35/35` Asp-Glu).
  - **Sensor-1 (`574..578`, `TNRLD`)**: invariant polar **`Asn575`** (`35/35` Asn).
  - **Trans-acting arginine fingers (`586..591`, `RPGRFD`)**: invariant **`Arg586`** and **`Arg589`** (`35/35` Arg/Arg).
- **Universal `AAA2` (D2) catalytic degeneration (`35/35` eukaryotic AAA+ members)**:
  - None of the 35 members retains a canonical `GxxGxGK[TS]` Walker A lysine or `hhhhDE[IVL]D` Walker B catalytic glutamate in `AAA2`. In human `ATAD2` (`Q6PL18`), the `AAA2` P-loop-equivalent segment (`798..805`, `GEPGFGQG`) replaces the essential Walker A `Lys-Thr` dyad with `Gln804-Gly805`, and the Walker B-equivalent beta-strand (`890..897`, `VLLLATSD`) replaces `DEID` with `ATSD` (lacking both the Mg2+-binding Asp and catalytic Glu). Orthologous `AAA2` degeneration is present in human `ATAD2B` (`Q9ULI0`: `772..779` `GERGSGQT`, `863..870` `IFLLSTSE`), mouse `Atad2` (`Q8CDM1`: `453..460` `GEPGFGQS`, `545..552` `VLLLATSE`), *C. elegans* `lex-1` (`P54816`: `750..757` `LADGGQTS`, `834..841` `ILFLSTLD`), *S. cerevisiae* `YTA7` (`P40340`: `779..786` `GPKGNGQQ`, `877..884` `ILLLCLAE`), and *S. pombe* `abo1` (`O14114`: `624..631` `GRKGLGQT`, `712..719` `ILFLALSS`), establishing `AAA2` across the entire family as a nucleotide-free structural hexamerization scaffold.

| Member | Subfamily | Organism | SV | `AAA1` Walker A `Lys` | `AAA1` Pore-Loop 1 | `AAA1` Walker B `Glu` | `AAA1` Sensor-1 `Asn` | `AAA1` Arg Fingers | `AAA2` Walker A/B State |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `Q6PL18` (`ATAD2`) | `PTHR23069:SF4` | *Homo sapiens* | 1 | `K473` | `W505` | `E532` | `N575` | `R586`/`R589` | Degenerate (`GEPGFGQG` / `VLLLATSD`) |
| `Q9ULI0` (`ATAD2B`) | `PTHR23069:SF5` | *Homo sapiens* | 4 | `K447` | `W479` | `E506` | `N549` | `R560`/`R563` | Degenerate (`GERGSGQT` / `IFLLSTSE`) |
| `Q8CDM1` (`Atad2`) | `PTHR23069:SF4` | *Mus musculus* | 1 | `K128` | `W160` | `E187` | `N230` | `R241`/`R244` | Degenerate (`GEPGFGQS` / `VLLLATSE`) |
| `P54816` (`lex-1`) | `PTHR23069:SF0` | *C. elegans* | 3 | `K438` | `W470` | `E497` | `N540` | `R551`/`R554` | Degenerate (`LADGGQTS` / `ILFLSTLD`) |
| `P40340` (`YTA7`) | `PTHR23069:SF0` | *S. cerevisiae* | 2 | `K460` | `W492` | `E519` | `N562` | `R573`/`R576` | Degenerate (`GPKGNGQQ` / `ILLLCLAE`) |
| `O14114` (`abo1`) | `PTHR23069:SF10` | *S. pombe* | 1 | `K313` | `W345` | `E372` | `N415` | `R426`/`R429` | Degenerate (`GRKGLGQT` / `ILFLALSS`) |
| `Q9C0W2` (`abo2`) | `PTHR23069:SF0` | *S. pombe* | 1 | `K419` | `W451` | `E478` | `N521` | `R532`/`R535` | Degenerate (no `GKT` / no `DEID`) |
| `F4IAE9` (`At1g05910`) | `PTHR23069:SF0` | *A. thaliana* | 1 | `K428` | `W460` | `E487` | `N530` | `R541`/`R544` | Degenerate (no `GKT` / no `DEID`) |
| `M4EUG7` (`Bra032449`) | `PTHR23069:SF11` | *B. campestris* | 1 | `K433` | `W465` | `E492` | `N535` | `R546`/`R549` | Degenerate (no `GKT` / no `DEID`) |
| `Q9LIM2` (`BRP1`) | `PTHR23069:SF7` | *A. thaliana* | 1 | `K776` | `Y808` | `E835` | `N878` | `R889`/`R892` | Degenerate (no `GKT` / no `DEID`) |
| `Q385D4` (`Tb11.02.4210`) | `PTHR23069:SF0` | *T. brucei* | 1 | `K345` | `W378` | `E405` | `N448` | `R459`/`R462` | Degenerate (no `GKT` / no `DEID`) |
| `Q95WA4` (`SWP2`) | `PTHR23069:SF0`* | *E. intestinalis* | 1 | `-` (`T473`) | `-` (`D505`) | `-` | `-` | `-` | Absent (secreted acidic repeat protein) |

## 3. Bromodomain Acetyl-Lysine Pocket Conservation and Lineage-Specific Loss

In human `ATAD2` (`UniProtKB:Q6PL18`, `SV=1`, bromodomain `980..1092`), specific coordination of acetylated lysine side chains on histone tails depends on the canonical bromodomain pocket triad:
- **ZA-loop conserved tyrosine `Tyr1021`** (`PDYVTVIKQPMD`, coordinating the ordered pocket-base water network),
- **BC-loop aromatic wall `Tyr1063`** and **canonical amide hydrogen-bond donor `Asn1064`** (`LICSNALEYNP` across `1055..1065`), flanked by the `RVF` shelf (`Arg1007-Val1008-Phe1009`) and gatekeeper `Ile1074`.

Sequence comparison across all 36 surveyed proteins reveals that the canonical `Tyr` + `Tyr-Asn` acetyl-lysine-binding pocket is **ancestral in both Metazoa and Viridiplantae** (`25/36` surveyed members) but underwent **complete substitution or domain replacement in Fungi, Dictyostelida, Kinetoplastida, and Viridiplantae `SF7`**:

1. **Clades Retaining the Intact Canonical `ZA`-Loop `Tyr` + `BC`-Loop `Tyr-Asn` KAc Pocket (`25/36` surveyed members)**:
   - **Vertebrate `ATAD2` (`PTHR23069:SF4`, `9/9`)**: `Q6PL18` (`Y1021`, `Y1063-N1064`), mouse `Q8CDM1` (`Y670`, `Y712-N713`), orangutan `Q5RDX4` (`Y852`, `Y894-N895`), rat `A0A8I5ZNS1`, bovine `E1BC78`, chicken `A0A8V0XR41`, and *Xenopus* `A0A6I8RDE6`, `A0A8J1KZ22`, `A0A8J1L5R7` (`100%` `LICSNALEYNP`).
   - **Vertebrate `ATAD2B` (`PTHR23069:SF5`, `9/9`)**: human `Q9ULI0` (`SV=4`: `Y995`, `Y1037-N1038` in `LICSNALEYNP`; note alternative splice isoform `Q9ULI0-2` deletes `988..992` within the ZA loop), mouse `E9Q166` (`Y997`, `Y1039-N1040`), rat `A0A096MJU1`, bovine `F1MEY1`, chicken `A0A1D5PXZ4`, *Xenopus* `A0A6I8QUY6`/`A0A1L8GBQ6`/`A0A8J1KW60`, and zebrafish `E7FE14` (`100%` `LICSNALEYNP`).
   - **Nematode `lex-1` (`PTHR23069:SF0`, `2/2`)**: *C. elegans* `P54816` (`SV=3`: `Y951` in `EDYYEIIETPIC`, `Y993-N994` in `LIQTNALEYNP`) and *C. briggsae* `A8X0L9` (`SV=2`: `Y965`, `Y1007-N1008` in `LIQSNALEYNP`).
   - **Viridiplantae Canonical Bromodomain Clade (`PANTHER:PTN004599858`, covering plant `PTHR23069:SF0` + *Brassica* `PTHR23069:SF11`, `5/5`)**: *A. thaliana* `At1g05910` (`F4IAE9`, `SV=1`: `Y930` in `PNYRSIIQIPMD`, `Y972-N973` in `LIVRNAKAYNG`), *P. trichocarpa* `A0A2K1X2I5` (`Y926`, `Y968-N969`) and `B9HH62` (`Y943`, `Y985-N986`), *B. campestris* `M4EUG7` (`SF11`: `Y935`, `Y977-N978` in `LIVKNAKAYNG`), and *B. napus* `A0A078FD79` (`SF11`: `Y917`, `Y959-N960` in `LIVKNAKAYNG`).
2. **Ascomycete Fungal Non-Canonical Bromodomains Lacking the Acetyl-Lysine-Coordinating `Tyr` + `Tyr-Asn` Pocket (`5/5` surveyed fungal members across `SF0` and `SF10`)**:
   - ***S. cerevisiae* `YTA7` (`UniProtKB:P40340`, `SV=2`, `PTHR23069:SF0`, bromodomain `974..1101`)**: carries a 26-residue ZA-loop insertion, replaces the conserved ZA-loop `Tyr` (`Tyr1021` in `Q6PL18`) with **`Ser1016`** (`EPETSNDP`), and replaces the canonical BC-loop `Tyr1063-Asn1064` (`YN`) dipeptide with **`Ile1078-Gly1079`** (`LIYRDANTIGDR` across `1070..1081`).
   - ***S. pombe* `abo1` (`UniProtKB:O14114`, `SV=1`, `PTHR23069:SF10`, bromodomain `794..922`) and *S. japonicus* `B6K1H7` (`PTHR23069:SF10`)**: in `O14114`, the ZA-loop `Tyr` position is substituted (`His836` in `DPETGHSY`) and the canonical BC-loop `Tyr-Asn` dyad is replaced by **`Leu899-Glu900`** (`LILRDALQLED` across `891..901`; `Leu929-Gly930` in `B6K1H7`).
   - ***S. pombe* `abo2` (`UniProtKB:Q9C0W2`, `SV=1`, `PTHR23069:SF0`, bromodomain `897..1026`) and *Candida albicans* `A0A1D8PP04` (`PTHR23069:SF0`, bromodomain `944..1079`)**: both lack the ZA-loop `Tyr...PMD` motif and replace the canonical BC-loop `Tyr-Asn` dyad with **`Ser1003-Gly1004`** (`MIKQDAILSGD` in `Q9C0W2`) and **`Ser1056-Gly1057`** (`MIVKDCIVSGD` in `A0A1D8PP04`), respectively.
3. **Amoebozoan, Kinetoplastid, Viridiplantae `SF7`, and Microsporidian Exceptions (`6/36` surveyed members)**:
   - *Dictyostelium discoideum* `Q54TZ0` (`SF0`): substitutes the BC-loop `Tyr-Asn` position with `Leu1366-Tyr1367` (`LIVTNTELYYHF`).
   - *Trypanosoma brucei* `Q385D4` (`SF0`): divergent `IPR036427` helical bundle lacking canonical ZA-loop `Tyr` and BC-loop `Tyr-Asn` motifs.
   - Viridiplantae `PTHR23069:SF7` (`Q9LIM2`, `A0A2K1YK63`, `A0A2K3DMH1`): bromodomain completely absent (`N_TERM_EPHD_NO_BROMODOMAIN`).
   - *Encephalitozoon intestinalis* `Q95WA4` (`SWP2`): non-homologous secreted acidic-repeat spore wall protein lacking both AAA+ and bromodomain folds.
