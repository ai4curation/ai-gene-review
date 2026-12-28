# PANTHER:PTHR42861 Sequence, Active-Site, and Phylogenetic Architecture Survey

## 1. Scope and Non-Circular Methodology

`interpro/panther/PTHR42861/PTHR42861-bioinformatics/analyze.py` surveys all **109 Swiss-Prot entries** in `PTHR42861-entries.csv` alongside all **925 leaves** of the PANTHER 19.0 `PTHR42861` phylogenetic tree (`.cache/panther_release/PANTHER19.0.sqlite`) using only native ungapped UniProt sequences, PANTHER tree topology, alignment match-column embedding (`embed_row` / `column_of_position`), and PANTHER subfamily ontology labels (`panther.obo`). No GOA or PAINT annotations are read. Per-protein native coordinates are written to `survey.tsv`.

## 2. Phylogenetic Partition of the 925-Leaf PANTHER 19.0 `PTHR42861` Tree

Despite its official label (`CALCIUM-TRANSPORTING ATPASE`), `PANTHER:PTHR42861` is a multi-subclass P-type ATPase superfamily tree uniting four functionally distinct eukaryotic cation-pump classes plus prokaryotic P2-like cation ATPases:

| Clade Root (`AN` / `PTN`) | Evolutionary Event & Taxon | Leaves | Major Subfamilies | Canonical Transport Specificity | Catalytic Core Intact (`DKTGTLT` / `xGEx` / `xGDGx[ND]D`) |
| --- | --- | ---: | --- | --- | --- |
| `AN3` (`PTN000644055`) | Speciation (`Archaea-Eukaryota`; `AN4` `PTN000644064` = 500 eukaryotic leaves) | 505 | `SF58`, `SF25`, `SF124`, `SF54`, `SF20`, `SF68`, `SF26` (`PMA1`/`PMA2`), `SF156` (`AHA2`), `SF67` (`AHA3`) | **Class P3A plasma-membrane H+-exporting ATPase** (`EC 7.1.2.1`) | 478 `DKTGT` Asp / 489 `xGEx` Glu / 493 `xGDGx[ND]D` |
| `AN1086` (`PTN000643382`) | Speciation (`Eukaryota`, daughter of `AN944` duplication) | 285 | `SF127` (invertebrate/protist `SERCA`), `SF102` & `SF4` (plant `ECA1`–`ECA4`), `SF18` (`ATP2A2`), `SF24` (`ATP2A1`), `SF6` (`ATP2A3`) | **Class P2A sarco/endoplasmic reticulum 2 Ca2+ : 2–3 H+ ATPase (SERCA)** (`EC 7.2.2.10`) | 267 `DKTGT` Asp / 268 `xGEx` Glu / 277 `xGDGx[ND]D` |
| `AN945` (`PTN000643689`) | Speciation (`Eukaryota`, daughter of `AN944` duplication) | 72 | `SF29` (fungal/invertebrate `PMR1` / `SPoCk`), `SF2` (`ATP2C1` / `SPCA1`), `SF23` (`ATP2C2` / `SPCA2`) | **Class P2A Golgi secretory-pathway Ca2+/Mn2+-ATPase (SPCA)** (`EC 7.2.2.10` / `EC 7.2.2.22`) | 72/72 (100%) intact across all three catalytic motifs |
| `AN1625` (`PTN000643667`) | Speciation (`Eukaryota`, daughter of `AN944` duplication) | 42 | `SF14` (`ENA1`/`ENA2`/`ENA5`, *S. pombe* `cta3`, bryophyte `ENA1`), `SF12`, `SF77`, `SF85` | **Class P2D fungal/bryophyte plasma-membrane Na+/K+/Li+-efflux ATPase (ENA)** (`EC 7.2.2.6`) | 42/42 (100%) intact across all three catalytic motifs |
| `AN1704` (`PTN000643764`) | Speciation (`Eubacteria`) | 18 | `SF14` (*Listeria* `lmo0841`, *Mycoplasmoides* `pacL`) | **Bacterial P2-type Ca2+-transporting ATPase** | 18/18 (100%) intact across all three catalytic motifs |
| `AN1703` (`PTN000643762`) | Archaeal leaf (`UniProtKB:Q8TMZ3`, *Methanosarcina acetivorans* `MA_2501`) | 1 | `SF14` | **Archaeal P2-like cation ATPase** lacking `PEGLP` `Glu` (`Thr302`) and TM6 `Asp` (`Ser773`) | 1/1 intact (`Glu186`, `Asp344`, `Asp673`/`Asp677`) |
| `AN1734` (`PTN009165384`) | Basal duplication (*Helianthus annuus* `A0A9K3P373`, `A0A251VQ18`) | 2 | `SF150` | Divergent plant P-type ATPase outgroup | 2/2 retain `DKTGT` Asp and `xGEx` Glu |

In addition, **4 bacterial entries** in `PTHR42861-entries.csv` (`UniProtKB:P0ABB8` *E. coli* `MgtA`, `UniProtKB:P36640` *S. typhimurium* `MgtA`, `UniProtKB:P22036` *S. typhimurium* `MgtB`, and `UniProtKB:P9WPT1` *M. tuberculosis* `CtpE`) were reassigned in PANTHER 19.0 from `PTHR42861` to **`PANTHER:PTHR24093`**, explaining why `PTHR42861-paint.tsv` retains cross-tree rows for `PTN000642960` (`PTHR24093:AN0`) and `PTN000643812` (`PTHR24093:AN1`).

## 3. Partition of the 109 Swiss-Prot Entries in `PTHR42861-entries.csv`

| Structural Class | Swiss-Prot Count | Representative Members (Native Coordinates) | Defining Cytosolic & Transmembrane Sequence Signature |
| --- | ---: | --- | --- |
| `P2A_SERCA_Ca` | 36 | Human `ATP2A1` (`O14983`), `ATP2A2` (`P16615`), `ATP2A3` (`Q93084`); Rat `Atp2a2` (`P11507`); Fly `SERCA` (`P22700`); *T. gondii* `SERCA` (`A0A125YIC2`); *A. thaliana* `ECA1` (`P92939`) | Intact `TGES` + `DKTGTLT` + `TGDGVND`; TM4 `PEGLP` `Glu` (`Glu309` in `O14983`); **dual Ca2+ Site I + Site II** with TM5 `SN[IV]GEVV` `Glu` (`Glu771`), TM6 `N..TDGLPAT` (`Asn796`/`Thr799`/`Asp800`), and TM8 `Glu` (`Glu908`) |
| `P3A_H_ATPase` | 34 | *S. cerevisiae* `PMA1` (`P05030`), `PMA2` (`P19657`); *A. thaliana* `AHA2` (`P19456`), `AHA3` (`P20431`); *L. donovani* `H1A` (`P11718`), `H1B` (`P12522`) | Intact `TGES` + `DKTGTLT` + `TGDGVND`; hydrophobic TM4 `PIALP`/`PVGLP` (`Ile287` in `AHA2`, `Val336` in `PMA1`, `Ile309` in `H1A` — **no `PEGLP` `Glu`**); positively charged TM5 proton-backflow barrier `Arg` (`Arg655` in `AHA2`, `Arg695` in `PMA1`, `Arg666` in `H1A`); single TM6 proton-acceptor `Asp` (`Asp684` in `AHA2`, `Asp730` in `PMA1`, `Asp714` in `H1A`) |
| `P2A_SPCA_Ca_Mn` | 12 | Human `ATP2C1` (`P98194`), `ATP2C2` (`O75185`); *S. cerevisiae* `PMR1` (`P13586`); *S. pombe* `pmr1` (`O59868`) | Intact `TGE[T/A/N]` + `DKTGTLT` + `TGDGVND`; TM4 `PEGLP` `Glu` (`Glu308` in `P98194`); **complete loss of Site I** (TM5 `STSI[AS]AL` / `STSVAAL` neutral `Ser`/`Ala`/`Val` replacing SERCA `Glu771`; TM8 `Val816`/`Val847`/`Val853` replacing SERCA `Glu908`); **single high-affinity Site II** in TM6 (`Asn738`, `Met741`, `Asp742` in `P98194`) plus **invariant TM6 `+5` `Gln` Mn2+-selectivity determinant** (`Gln747` in `P98194`, `Gln777` in `O75185`, `Gln783` in `P13586`; 72/72 = 100% of `AN945` leaves) |
| `Bacterial_P2_cation` | 11 | *L. monocytogenes* `lmo0841` (`Q8Y8Q5`), *M. genitalium* `pacL` (`P47317`), *M. tuberculosis* `CtpE` (`P9WPT1`, moved to `PTHR24093`) | Intact `TGES` + `DKTGTLT` + `TGDGVND`; TM4 `PEGL[PV]` `Glu` (`Glu292` in `Q8Y8Q5`, `Glu259` in `P9WPT1`), lacking eukaryotic SERCA dual-site `TM5 Glu` + `TM8 Glu` pair |
| `P2D_ENA_Na_K` | 7 | *S. cerevisiae* `ENA1` (`P13587`), `ENA2` (`Q01896`), `ENA5` (`Q12691`); *S. pombe* `cta3` (`P22189`); *P. patens* `ENA1` (`Q7XB51`); *M. polymorpha* `ENA1` (`C1L360`) | Intact `TGES` + `DKTGTLT` + `TGDGVND`; fungal `ENA1`/`ENA2`/`ENA5` replace TM4 `PEGLP` `Glu` with polar `Ser` (`Ser327` in `P13587`), and all members replace TM6 Site II `Asp` with polar `Ser`/`Cys` (`Ser860` + `Met865` in `P13587`; `Ser806` + `Met811` in `P22189`) and TM8 `Glu` with `Ile` (`Ile956` in `P13587`), abolishing Ca2+ Site I/II coordination to mediate Na+/K+/Li+ efflux |
| `Bacterial_P3B_MgtAB_Mg` | 5 | *E. coli* `MgtA` (`P0ABB8`, `P0ABB9`), *S. typhimurium* `MgtA` (`P36640`, `D0ZTB2`), `MgtB` (`P22036`) (moved to `PTHR24093`) | Intact `[TS]GES` + `DKTGTLT` + `[ML]GDGIND`; distinct TM4 `PEMLP` (`Glu331` in `P0ABB8`, `Glu337` in `P22036`) specialized for bacterial `Mg2+` import (`EC 7.2.2.14`) |
| `Truncated_or_fusion_noncatalytic` | 4 | `P15718`, `P23980`, `P86911`, `Q7M290` | Catalytically incomplete fragments or retrotransposon capture (detailed below) |

## 4. Catalytically Incomplete Outliers in `PTHR42861-entries.csv`

Four of the 109 Swiss-Prot records (3.7%) lack one or more essential P-type ATPase catalytic loops and cannot execute a Post-Albers ATP-hydrolysis/ion-transport cycle:

1. **`UniProtKB:P15718`** (*Zea mays* Bs1 retrotransposon Pol polyprotein, 740 aa): Retroviral-like polyprotein that captured a partial plant plasma-membrane ATPase exon containing a degenerate `D646-K-T-G-T-L-P` sequence (`Pro652` substituting `Thr652`) while lacking the A-domain `TGE` phosphatase loop, the P-domain `TGDGVND` Mg2+-binding hinge, and the transmembrane ion-binding bundle.
2. **`UniProtKB:P23980`** (*Solanum lycopersicum* `LHA2`, 704 aa): N-terminally truncated partial cDNA record starting in TM3–TM4 (`Ile39` `PIAMP`, `Asp81` `DKTGTLT`, `Asp340`/`Asp344` `TGDGVND`) that completely lacks TM1–TM2 and the cytoplasmic A-domain `TGES` dephosphorylation loop.
3. **`UniProtKB:P86911`** (*Chionoecetes opilio* calcium-transporting ATPase fragment, 143 aa): Short N-terminal/A-domain proteolytic/cDNA fragment retaining `Glu60` (`TGES`) but lacking TM4–TM10, the `DKTGTLT` phosphorylation aspartate, and `TGDGVND`.
4. **`UniProtKB:Q7M290`** (*Avena sativa* plasma membrane ATPase fragment, 110 aa): Short cytoplasmic fragment retaining `Glu37` (`TGES`) and `Asp72`/`Asp76` (`TGDGVND`) but lacking the `DKTGTLT` phosphorylation site and all transmembrane helices.

Note also within the 925-leaf PANTHER tree that *Arabidopsis thaliana* `At4g11730` (`UniProtKB:Q9T0E0`, `AN335` in `PTHR42861:SF67`, 813 aa) carries an atypical `TGEF` (`Glu185`), `PLAMP` (`Leu289`), `IGDGVDD` (`Asp503`/`Asp507`), and `Glu596` in place of the canonical P3A TM6 `Asp` (`Asp684` in `AHA2`), consistent with a degenerated P3A paralog.

## 5. Exact Native Residue Coordinates Across the Six Target Genes and Clade Anchors

| Protein | Gene / Species | Clade / Subfamily | Length | A-domain `TGE` `Glu` | TM4 Gate | P-domain `DKTGT` `Asp` | P-domain `xGDGxND` `Asp` Pair | SERCA TM5 Site I | TM6 Site II / Selectivity | P3A TM6 H+ `Asp` | SERCA TM8 Site I |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- |
| `UniProtKB:O14983` | `ATP2A1` (human) | SERCA (`SF24`) | 1001 | `Glu183` (`TGES`) | `Glu309` (`PEGLP`) | `Asp351` | `Asp703` / `Asp707` | `Glu771` (`SNVGEVV`) | `Asn796`, `Thr799`, `Asp800` (`+5`: `Thr805`) | (`Asp813`) | `Glu908` |
| `UniProtKB:P16615` | `ATP2A2` (human) | SERCA (`SF18`) | 1042 | `Glu183` (`TGES`) | `Glu309` (`PEGLP`) | `Asp351` | `Asp702` / `Asp706` | `Glu770` (`SNVGEVV`) | `Asn795`, `Thr798`, `Asp799` (`+5`: `Thr804`) | (`Asp812`) | `Glu907` |
| `UniProtKB:Q93084` | `ATP2A3` (human) | SERCA (`SF6`) | 999 | `Glu183` (`TGES`) | `Glu309` (`PEGLP`) | `Asp351` | `Asp703` / `Asp707` | `Glu771` (`SNVGEVV`) | `Asn796`, `Thr799`, `Asp800` (`+5`: `Thr805`) | (`Asp813`) | `Glu908` |
| `UniProtKB:P98194` | `ATP2C1` (human) | SPCA (`SF2`) | 919 | `Glu191` (`TGET`) | `Glu308` (`PEGLP`) | `Asp350` | `Asp644` / `Asp648` | absent (`Ser710`/`Ala713`) | `Asn738`, `Met741`, `Asp742`, **`Gln747`** | gap (`-`) | absent (`Val816`) |
| `UniProtKB:O75185` | `ATP2C2` (human) | SPCA (`SF23`) | 946 | `Glu222` (`TGEA`) | `Glu337` (`PEGLP`) | `Asp379` | `Asp674` / `Asp678` | absent (`Ser740`/`Ala743`) | `Asn768`, `Met771`, `Asp772`, **`Gln777`** | gap (`-`) | absent (`Val847`) |
| `UniProtKB:P13586` | `PMR1` (yeast) | SPCA (`SF29`) | 950 | `Glu205` (`TGEN`) | `Glu329` (`PEGLP`) | `Asp371` | `Asp680` / `Asp684` | absent (`Ser746`/`Val747`) | `Asn774`, `Met777`, `Asp778`, **`Gln783`** | gap (`-`) | absent (`Val853`) |
| `UniProtKB:P13587` | `ENA1` (yeast) | ENA (`SF14`) | 1091 | `Glu182` (`TGES`) | `Ser327` (`PSSLV`) | `Asp369` | `Asp757` / `Asp761` | absent (`Asn823`) | `Ile856`, `Thr859`, `Ser860`, `Met865` | gap (`-`) | absent (`Ile956`) |
| `UniProtKB:P05030` | `PMA1` (yeast) | P3A (`SF26`) | 918 | `Glu233` (`TGES`) | `Val336` (`PVGLP`) | `Asp378` | `Asp634` / `Asp638` | `Arg695` (`YRIA` H+ barrier) | `Ala711`, `Asp714`, `Asn715` | **`Asp730`** | absent (`Ile807`) |
| `UniProtKB:P19456` | `AHA2` (*Arabidopsis*) | P3A (`SF156`) | 948 | `Glu184` (`TGES`) | `Ile287` (`PIAMP`) | `Asp329` | `Asp588` / `Asp592` | `Arg655` (`RIVF` H+ barrier) | gap, `Phe669`, `Asp670` | **`Asp684`** | absent (`Ile769`) |
