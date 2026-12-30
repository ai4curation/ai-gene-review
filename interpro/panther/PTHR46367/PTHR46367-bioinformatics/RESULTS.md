# PTHR46367 (`ATAXIN-7-LIKE PROTEIN 3` / `SGF11`): domain and zinc-finger conservation across Unikonts

`analyze.py` (tabular output in `survey.tsv`) surveys all 38 leaves of the PANTHER 19.0 `PTHR46367` tree (`PANTHER19.0.sqlite`) together with two experimentally characterized Swiss-Prot orthologs classified in InterPro `IPR051078` (`PTHR46367:SF1`) that lie outside the 38-leaf PANTHER reference-proteome tree: *Saccharomyces cerevisiae* `SGF11` (`UniProtKB:Q03067`, sequence version 1, 99 aa) and *Drosophila melanogaster* `Sgf11` (`UniProtKB:Q9VVR6`, sequence version 2, 196 aa). All inputs are read from local cached data without network calls or hardcoded coordinates.

## Structural motifs surveyed

1. **`ZnF-Sgf11` C2HC zinc finger (`C-x(2)-C-x(11)-H-x(3)-C`)**: In the *S. cerevisiae* SAGA deubiquitinating module (DUBm) crystal structures (`PDB:3MHS`, `PDB:3MHH`, `PDB:4ZUX`), the C-terminal zinc finger of Sgf11 coordinates a structural Zn2+ ion via `Cys73`, `Cys76`, `His88`, and `Cys92` (`73-92:CENCGRDVSANRLAAHLQRC`).
2. **Nucleosome acidic-patch basic cluster (`c2+2`, `c2+8`, `h1+3`)**: Within the `ZnF-Sgf11` helix-turn-knuckle, *S. cerevisiae* Sgf11 positions `Arg78`, `Arg84`, and `Arg91` dock directly into the H2A/H2B acidic patch on the nucleosome disk (`PDB:4ZUX`). `analyze.py` records the residues at the three structurally equivalent offsets (`c2+2`, `c2+8`, `h1+3`) in each protein's own 1-based numbering.
3. **Upstream Sgf73/ATXN7-linker motif**: Between the N-terminal Sus1/ENY2-binding amphipathic helix and the `ZnF-Sgf11` finger sits a short conserved linker segment (`57:DING` in *S. cerevisiae* `Q03067`; `67:PGLDIFG` in human `Q14CW9`; `90:PNLDIFG` in *D. melanogaster* `Q9VVR6`).
4. **C-terminal `SCA7` C3H zinc finger (`C-x(10)-C-x(5)-C-x(2)-H`)**: In the solution NMR structure of the human ATXN7L3 SCA7 domain (`PDB:2KKT`), a second zinc ion is coordinated by `Cys209`, `Cys220`, `Cys226`, and `His229` (`209-229:CGVISEHTKKMCTRSLRCPQH`).

## Universal retention of `ZnF-Sgf11` and diagnosis of a PANTHER MSA misalignment in Amoebozoa

- **Full-sequence `ZnF-Sgf11` retention (`38/38` tree leaves + `2/2` out-of-tree reviewed orthologs)**: Every surveyed protein (`40/40`, 100%) contains an intact `C-x(2)-C-x(11)-H-x(3)-C` `ZnF-Sgf11` motif:
  - Human `ATXN7L3` (`Q14CW9`, 347 aa): `Cys86`, `Cys89`, `His101`, `Cys105` (`86-105:CPNCSRSIAASRFAPHLEKC`); basic triad `Arg91`, `Arg97`, `Lys104` (`3/3` R/K); linker `67:PGLDIFG`.
  - Mouse `Atxn7l3` (`A2AWT3`, 347 aa): `Cys86`, `Cys89`, `His101`, `Cys105` (`86-105:CPNCSRSIAASRFAPHLEKC`); basic triad `Arg91`, `Arg97`, `Lys104` (`3/3` R/K); linker `67:PGLDIFG`.
  - Zebrafish `atxn7l3` (`A1L209`, 367 aa): `Cys86`, `Cys89`, `His101`, `Cys105` (`86-105:CPNCSRSIAASRFAPHLEKC`); basic triad `Arg91`, `Arg97`, `Lys104` (`3/3` R/K); linker `67:PGVDIFG`.
  - *D. melanogaster* `Sgf11` (`Q9VVR6`, 196 aa): `Cys108`, `Cys111`, `His123`, `Cys127` (`108-127:CPNCDRLVAAARFAPHLEKC`); basic triad `Arg113`, `Arg119`, `Lys126` (`3/3` R/K); linker `90:PNLDIFG`.
  - *S. cerevisiae* `SGF11` (`Q03067`, 99 aa): `Cys73`, `Cys76`, `His88`, `Cys92` (`73-92:CENCGRDVSANRLAAHLQRC`); basic triad `Arg78`, `Arg84`, `Arg91` (`3/3` R/K); linker `57:DING`.
  - Basidiomycota leaves (`Q5KH30`, `A0A0D1E552`, `E3JYU8`): `C127,C130,H142,C146`, `C101,C104,H116,C120`, and `C108,C111,H123,C127`, each retaining `3/3` R/K basic residues (`Arg`, `Arg`, `Lys`) at `c2+2`, `c2+8`, `h1+3`.
  - *Dictyostelium discoideum* `DDB_G0287951` (`Q54JM6`, 1447 aa) and *Dictyostelium purpureum* `F0ZIF9` (1144 aa): `Q54JM6` carries `Cys1145`, `Cys1148`, `His1160`, `Cys1164` (`1145-1164:CIKCNGSVISSRYAPHLEKC`), upstream Sus1-helix + linker `1127:PGLDIFG`, and basic residues `Arg1156` (`c2+8`) and `Lys1163` (`h1+3`) plus C-terminal `Arg1169`/`Arg1172`/`Arg1175`; `F0ZIF9` carries `Cys934`, `Cys937`, `His949`, `Cys953` (`934-953:CIKCNCPVISSRYAPHLEKC`), linker `916:PGLDIFG`, and `Arg945`/`Lys952`.
- **PANTHER 19.0 MSA column discrepancy (`36/38` vs `38/38`)**: Reading only the PANTHER 19.0 MSA columns aligned to human `Q14CW9` `Cys86`/`Cys89`/`His101`/`Cys105` reports `CCHC` in `36/38` Opisthokont leaves (`AN17`–`AN68`), while reporting `DRRR` in `AN70` (`Q54JM6`) and `EIRT` in `AN71` (`F0ZIF9`). Inspection of the unaligned sequences shows that both *Dictyostelium* proteins carry ~860–1080 aa N-terminal low-complexity extensions (`poly-S/T/Q/N/D/E/R`) that caused the PANTHER profile aligner to place low-complexity N-terminal repeats across the `ZnF-Sgf11` alignment columns, relegating the true `PGLDIFG` + `ZnF-Sgf11` core (`1081..1175` in `Q54JM6`; `870..965` in `F0ZIF9`) to unaligned lowercase insertion states. Evaluating full sequences resolves this alignment artifact and confirms universal retention of `ZnF-Sgf11` across all 38 PANTHER tree leaves.

## Phylogenetic distribution of the C-terminal `SCA7` C3H zinc finger (`26/38` tree leaves)

The `C-x(10)-C-x(5)-C-x(2)-H` `SCA7` zinc finger is present in `26/38` PANTHER 19.0 tree leaves (`0/2` out-of-tree Diptera/Saccharomycotina entries):

- **Present in Amoebozoa (`2/2`)**: *D. discoideum* `Q54JM6` (`C1315,C1326,C1332,H1335`; `1315-1335:CGVVSNNTGKMCTKTLKCPQH`) and *D. purpureum* `F0ZIF9` (`C1046,C1057,C1063,H1066`; `1046-1066:CGVISNNTGKMCTKTLKCPQH`).
- **Present across non-fungal basal Metazoa, Crustacea, Ambulacraria, Cephalochordata, and Vertebrata (`24/33` metazoan leaves)**:
  - Placozoa (*Trichoplax adhaerens* `B3S8N8`: `C249,C260,C266,H269`), Cnidaria (*Nematostella vectensis* `A7RRY5`: `C232,C243,C249,H252`), Branchiopoda (*Daphnia pulex* `E9GYN8`: `C309,C320,C326,H329`), Echinodermata (*Strongylocentrotus purpuratus* `A0A7M7HJ15`: `C231,C242,C248,H251`), Cephalochordata (*Branchiostoma floridae* `C3YL49`: `C207,C218,C224,H227`), and `19/23` vertebrate leaves including human `Q14CW9` (`C209,C220,C226,H229`), mouse `A2AWT3` (`C209,C220,C226,H229`), and zebrafish `A1L209` (`C212,C223,C229,H232`).
- **Absent in Fungi and selected bilaterian lineages / truncated paralog models (`12/38` tree leaves + `2/2` out-of-tree entries)**:
  - Fungi (`0/3` Basidiomycota tree leaves `Q5KH30`, `A0A0D1E552`, `E3JYU8`; `0/1` Saccharomycotina `Q03067`).
  - Lophotrochozoa (*Helobdella robusta* `T1FN97`, `T1FYM5`), Holometabola insects (*Tribolium castaneum* `A0A139WI52`, `D6WTZ6` and *D. melanogaster* `Q9VVR6`), and Tunicata (*Ciona intestinalis* `F6SEM6`).
  - Four vertebrate gene models/paralogs lacking the canonical C-terminal SCA7 region: short teleost paralogs/fragments `H2LLI5` (175 aa, *Oryzias latipes*, where paralog `A0A3B3HRP3` 374 aa retains `SCA7`) and `E7FC00` (175 aa) / `A0A8M2B264` (217 aa) in *Danio rerio* (where `A1L209` 367 aa retains `SCA7`), plus *Ornithorhynchus anatinus* `F7B178` (499 aa divergent C-terminus).

Because both Amoebozoa (`PTN001050395`) and diverse Metazoa share the identical coupled `ZnF-Sgf11` + `SCA7` (`CGV[IV]S...MCT...CPQH`) two-finger architecture, both zinc fingers were already coupled at the Unikont root (`PTN002309338`), with independent C-terminal losses of the `SCA7` domain in Fungi and in specific bilaterian lineages (such as Holometabola insects, leeches, and tunicates).
