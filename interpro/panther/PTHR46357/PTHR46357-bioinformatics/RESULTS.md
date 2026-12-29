# Sequence & Domain-Architecture Analysis of `PANTHER:PTHR46357` (*TRANSCRIPTIONAL REGULATOR ATRX*)

## 1. Scope & Non-Circularity Methodology

This analysis evaluates intrinsic protein sequences, phylogenetic clade structure, zinc-coordinating and histone-pocket residues, partner-interaction short linear motifs, and SNF2 ATPase/helicase catalytic motifs across all **26 PANTHER 19.0 reference-proteome leaves** of `PTHR46357` (all assigned to the single subfamily `PTHR46357:SF1`, root `PANTHER:PTN002923542`, `Eumetazoa`) plus the **4 additional Swiss-Prot entries** in `PTHR46357-entries.csv` not present in the 26-leaf PANTHER tree (`Q7YQM3` `PONPY`, `P70486` `RAT`, `P82798` `NOTEU`, and `P83946` `NOTEU` `ATRY`).

All residue coordinates are derived strictly from `.cache/panther_release/PANTHER19.0.sqlite` (`embed_row` against `.cache/uniprot_seq/*.seq`), `.cache/panther_trees/PTHR46357.json`, and `PTHR46357-entries.csv` without reading any Gene Ontology annotations (`DR   GO;`, `*-goa.tsv`, QuickGO, or `PTHR46357-paint.tsv`).

---

## 2. Major Architectural Finding: Gene-Fission Split Inside `PTHR46357:SF1`

Because PANTHER's `PTHR46357` profile HMM is nucleated on the N-terminal **ADD (ATRX-DNMT3-DNMT3L) zinc-finger histone-reader region** and its trimmed 1523-column PANTHER 19.0 alignment omits `P46100` residues `1525–2079` (the entire SNF2 DEXDc and Helicase-C catalytic lobes), `PTHR46357:SF1` combines two fundamentally distinct protein architectures under a single subfamily (`PTN002923542`, `Eumetazoa`):

1. **Full-length `ADD + SNF2-ATPase` chromatin remodelers (`17/26` PANTHER tree leaves)**:
   - **`Euteleostomi` (`AN3`, `PANTHER:PTN002923543`, `16/16` leaves, `2053–2492 aa`)**: Every vertebrate member (`HUMAN` `P46100` [2492 aa], `PANTR` `Q7YQM4` [2492 aa], `GORGO` `A0A2I2Z161` [2492 aa], `MACMU` `F6ZEI1` [2490 aa], `MOUSE` `Q61687` [2476 aa], `PIG` `F1RPI9` [2486 aa], `FELCA` `M3WTQ4` [2486 aa, deleted in live UniProt], `CANLF` `A0A8I3Q6A6` [2482 aa], `MONDO` `A0A5F8H9H2` [2389 aa], `ORNAN` `A0A6I8P4Y2` [2482 aa], `CHICK` `A0A8V0YT68` [2427 aa], `ANOCA` `H9GEE5` [2338 aa], `XENLA` `A0A8J1LM63` [2366 aa], `ORYLA` `H2LNL2` [2095 aa], `DANRE` `A0A8M9QKH6` [2053 aa, live UniProt SV=2], and `LEPOC` `W5N8A9` [2427 aa]) retains **both** the complete 12-cysteine ADD domain (`16/16`) with an invariant `Tyr-Tyr-Asp-Gln` H3K9me3 pocket (`16/16`) and `Asp-Asp-Glu` H3K4me0 pocket (`16/16`), **and** the complete C-terminal SNF2 ATPase/helicase motor (`CMGLGKTL` Walker A, `DEGH[IV]LK` DEXHc motif II, and `ST[KR]AGSL[GC]INLV` Helicase-C motif V in `16/16`), as well as the vertebrate-specific **DAXX-binding motif `DPENR[IY]` (`16/16` in `Euteleostomi`, `0/10` outside `Euteleostomi`)**.
   - **Basal deuterostome (`STRPU` `AN37`, `PANTHER:PTN002245120`, `A0A7M7NHG7`, `2270 aa`)**: One of four *Strongylocentrotus purpuratus* paralogs is a full-length `ADD + SNF2` ATRX ortholog (`12/12` ADD cysteines `C198..C294`, `F230,Y231,G234,E246` H3K9me3 aromatic cage, `D239,E244,E245` acidic H3K4me0 pocket, `CMGLGKTL@1381` with Walker A `K1386`, `DEGHMLK@1503`, and `STRAGSLGTNLI@1928`), confirming that the composite `ADD + SNF2` architecture was already present in `Deuterostomia` (`AN2`, `PANTHER:PTN000085197`) but lacks the vertebrate `DPENR[IY]` DAXX-interaction motif.
2. **Non-catalytic `ADD-only` gene-fission proteins and lineage-specific paralogs (`8/26` PANTHER tree leaves) plus `1/26` truncated fragment (`9/26` leaves lacking the SNF2 motor)**:
   - **`Protostomia` (`AN39`, `PANTHER:PTN002923565`, `5/5` leaves, `643–1610 aa`)**: All five protostome leaves completely lack the C-terminal SNF2 ATPase/helicase motor (`0/5` have `CMGLGKTL`, `DEGH[IVLM]LK`, or `ST[KR]AGSL[GC][TI]NL[VAI]`). In Diptera (`DROME` `ADD1` `A1Z8R2` [1199 aa], `ANOGA` `A0A1S4H7E3` [1610 aa]) and Crustacea (`DAPPU` `E9GMQ3` [918 aa]), gene fission separated the ancestral N-terminal ADD histone-reader module (`ADD1`/`CG8290`, in `PTHR46357`) from the C-terminal SNF2 ATPase motor (`XNP`/`dATRX`, outside `PTHR46357`). `DROME` `A1Z8R2`, `ANOGA` `A0A1S4H7E3`, and `DAPPU` `E9GMQ3` preserve `12/12` ADD Zn-coordinating cysteines and a functional `Phe-Tyr` H3K9me2/3 pocket (`F100,Y101` in `A1Z8R2`; `F78,Y79` in `A0A1S4H7E3`; `F267,Y268` in `E9GMQ3`). Leech `HELRO` `T1FQM6` (`AN47`, `PANTHER:PTN002923576`, 684 aa) retains `12/12` ADD cysteines (`C30..C128`) but substitutes the H3K9me3 pocket dyad to `L62,H63` (`NO` aromatic pocket) and lacks SNF2. Tick `IXOSC` `B7PTU4` (`AN46`, `PANTHER:PTN002909939`, 643 aa, deleted in live UniProt) lacks three PHD cysteines (`9/12` Cys), carries `R34,Y35` at the H3K9 pocket, and lacks SNF2.
   - **`Cnidaria` (`NEMVE` `AN48`, `PANTHER:PTN002923577`, `A7RVR7`, `1527 aa`)**: Cnidarian *Nematostella vectensis* `A7RVR7` preserves all `12/12` ADD cysteines (`C244..C342`), the `Y275,Y276,G279,Q291` H3K9me3 pocket, and the `D284,E289,E290` H3K4me0 pocket, but completely lacks the SNF2 ATPase/helicase domain (`NONE` for Walker A, DEXHc, and Helicase-C).
   - **Sea urchin non-SNF2 paralogs and fragment in `AN34` (`PANTHER:PTN008707565`)**: Alongside full-length `A0A7M7NHG7` (`AN37`, `PANTHER:PTN002245120`, 2270 aa), *S. purpuratus* carries two `ADD-only` paralogs lacking the SNF2 motor (`A0A7M7SWH7` [`AN36`, `PANTHER:PTN008707568`, 1101 aa, `12/12` Cys, `F391,Y392` pocket] and `A0A7M7NJI2` [`AN38`, `PANTHER:PTN008707566`, 629 aa, `12/12` Cys, divergent `L195,Y196` pocket]) plus one truncated 775-aa fragment (`A0A7M7LW45` [`AN35`, `PANTHER:PTN008707567`], retaining only the final `2/12` ADD cysteines `C20,C23`, deleting the entire `Tyr203..Gln219` H3K9me3/H3K4me0 pocket, and lacking the SNF2 motor).
3. **Additional Swiss-Prot entries in `PTHR46357-entries.csv` outside the 26-leaf PANTHER tree (`4` entries)**:
   - `Q7YQM3` (`PONPY` `ATRX`, 2492 aa): Full-length orangutan `ADD + DAXX-motif + SNF2` ortholog (`DPENRI@1266`, `CMGLGKTL@1595`, `DEGHILK@1719`, `STKAGSLGINLV@2116`).
   - `P70486` (`RAT` `Atrx`, 527 aa): Partial internal Swiss-Prot sequence retaining the central DAXX-binding motif (`DPENRI@367`) while lacking both the N-terminal ADD domain and the C-terminal SNF2 ATPase motor.
   - `P82798` (`NOTEU` `ATRX`, 497 aa): Partial N-terminal marsupial Swiss-Prot fragment retaining the ADD domain (`18` N-terminal cysteines and `YY` pocket) but terminating before the DAXX-binding and SNF2 ATPase regions.
   - `P83946` (`NOTEU` `ATRY`, 96 aa): Partial Y-linked marsupial paralog fragment lacking both the ADD domain and the SNF2 catalytic motor.

---

## 3. Clade Summary Table (26 PANTHER 19.0 Tree Leaves)

| Clade | Node (`AN` / `PTN`) | Leaves | Length Range (aa) | `12/12` ADD Cys | Intact `[Y/F]-Y` H3K9 Pocket | `DPENR[IY]` DAXX Motif | Intact SNF2 Motor (`CMGLGKTL` + `DEGH` + HelC-V) |
|---|---|---:|---|---:|---:|---:|---:|
| `Euteleostomi` | `AN3` / `PTN002923543` | 16 | 2053–2492 | 16/16 | 16/16 | 16/16 | 16/16 |
| *S. purpuratus* duplication | `AN34` / `PTN008707565` | 4 | 629–2270 | 3/4 | 2/4 | 0/4 | 1/4 (`A0A7M7NHG7`) |
| `Protostomia` | `AN39` / `PTN002923565` | 5 | 643–1610 | 4/5 | 3/5 | 0/5 | 0/5 |
| `Cnidaria` (*N. vectensis*) | `AN48` / `PTN002923577` | 1 | 1527 | 1/1 | 1/1 | 0/1 | 0/1 |
| **Total PANTHER Tree** | `AN0` / `PTN002923542` | **26** | **629–2492** | **24/26** | **22/26** | **16/26** | **17/26** |

Summary counts across the 26 PANTHER 19.0 leaves: `17/26` are `FULL_LENGTH_ADD_SNF2`, `8/26` are `ADD_ONLY_FISSION_OR_PARALOG`, and `1/26` (`A0A7M7LW45`) is `TRUNCATED_FRAGMENT`.

---

## 4. Exact 1-Based Residue Coordinates Across the 6 Target Genes & Key Controls

Anchored on human `ATRX` (`UniProtKB:P46100`, SV=6, 2492 aa) via `embed_row` on `PANTHER19.0.sqlite`:

| Leaf (`AN` / `PTN`) | Species & Symbol | UniProtKB | Len (aa) | ADD 12 Zn-Cys (`C171..C268` eq.) | H3K9me3 Pocket (`Y203,Y204,D207,Q219` eq.) | H3K4me0 Pocket (`D212,D217,E218` eq.) | DAXX Motif | SNF2 Walker A & `K1600` eq. | SNF2 DEXHc (`D1719..H1722` eq.) | SNF2 HelC-V | Architecture |
|---|---|---|---:|---|---|---|---|---|---|---|---|
| `AN13` / `PTN002474011` | `HUMAN` `ATRX` | `P46100` | 2492 | `12/12` (`C171..C268`) | `Y203,Y204,D207,Q219` | `D212,D217,E218` | `DPENRI@1266` | `CMGLGKTL@1595` (`K1600`) | `DEGHILK@1719` | `STKAGSLGINLV@2116` | `FULL_LENGTH_ADD_SNF2` |
| `AN17` / `PTN000085175` | `MOUSE` `Atrx` | `Q61687` | 2476 | `12/12` (`C170..C267`) | `Y202,Y203,D206,Q218` | `D211,D216,E217` | `DPENRI@1245` | `CMGLGKTL@1580` (`K1585`) | `DEGHILK@1704` | `STKAGSLGINLV@2099` | `FULL_LENGTH_ADD_SNF2` |
| `AN26` / `PTN000085184` | `CHICK` `ATRX` | `A0A8V0YT68` | 2427 | `12/12` (`C179..C276`) | `Y211,Y212,D215,Q227` | `D220,D225,E226` | `DPENRI@1219` | `CMGLGKTL@1530` (`K1535`) | `DEGHILK@1654` | `STKAGSLGINLV@2051` | `FULL_LENGTH_ADD_SNF2` |
| `AN28` / `PTN009197357` | `XENLA` `LOC108700535` | `A0A8J1LM63` | 2366 | `12/12` (`C167..C264`) | `Y199,Y200,D203,Q215` | `D208,D213,E214` | `DPENRY@1037` | `CMGLGKTL@1552` (`K1557`) | `DEGHILK@1684` | `STKAGSLCINLV@2006` | `FULL_LENGTH_ADD_SNF2` |
| `AN32` / `PTN000085191` | `DANRE` `atrx` | `A0A8M9QKH6` | 2053 | `12/12` (`C162..C259`) | `Y194,Y195,D198,Q210` | `D203,D208,E209` | `DPENRI@867` | `CMGLGKTL@1189` (`K1194`) | `DEGHVLK@1313` | `STRAGSLGINLV@1699` | `FULL_LENGTH_ADD_SNF2` |
| `AN37` / `PTN002245120` | `STRPU` `` | `A0A7M7NHG7` | 2270 | `12/12` (`C198..C294`) | `F230,Y231,G234,E246` | `D239,E244,E245` | `NONE` | `CMGLGKTL@1381` (`K1386`) | `DEGHMLK@1503` | `STRAGSLGTNLI@1928` | `FULL_LENGTH_ADD_SNF2` |
| `AN36` / `PTN008707568` | `STRPU` `` | `A0A7M7SWH7` | 1101 | `12/12` (`C359..C454`) | `F391,Y392,S395,E407` | `D400,E405,E406` | `NONE` | `NONE` (`-`) | `NONE` | `NONE` | `ADD_ONLY_FISSION_OR_PARALOG` |
| `AN38` / `PTN008707566` | `STRPU` `` | `A0A7M7NJI2` | 629 | `12/12` (`C163..C259`) | `L195,Y196,C199,D211` | `D204,E209,E210` | `NONE` | `NONE` (`-`) | `NONE` | `NONE` | `ADD_ONLY_FISSION_OR_PARALOG` |
| `AN35` / `PTN008707567` | `STRPU` `` | `A0A7M7LW45` | 775 | `2/12` (`-..C23`) | `-,-,-,-` | `-,-,-` | `NONE` | `NONE` (`-`) | `NONE` | `NONE` | `TRUNCATED_FRAGMENT` |
| `AN43` / `PTN005299667` | `DROME` `ADD1` | `A1Z8R2` | 1199 | `12/12` (`C66..C164`) | `F100,Y101,G104,Y116` | `G109,E114,L115` | `NONE` | `NONE` (`-`) | `NONE` | `NONE` | `ADD_ONLY_FISSION_OR_PARALOG` |
| `AN47` / `PTN002923576` | `HELRO` `20211123` | `T1FQM6` | 684 | `12/12` (`C30..C128`) | `L62,H63,R65,A77` | `G70,D75,E76` | `NONE` | `NONE` (`-`) | `NONE` | `NONE` | `ADD_ONLY_FISSION_OR_PARALOG` |
| `AN48` / `PTN002923577` | `NEMVE` `NEMVEDRAFT_v1g241026` | `A7RVR7` | 1527 | `12/12` (`C244..C342`) | `Y275,Y276,G279,Q291` | `D284,E289,E290` | `NONE` | `NONE` (`-`) | `NONE` | `NONE` | `ADD_ONLY_FISSION_OR_PARALOG` |

### Notes on Target Ortholog Sequence Quality & Assembly Features

1. **Human `ATRX` (`UniProtKB:P46100`, `AN13` / `PTN002474011`, 2492 aa, SV=6)**: Canonical anchor sequence; preserves all 12 ADD Zn-coordinating cysteines (`C171,C174,C197,C200` GATA-like C4 finger and `C220,C223,C232,C235,C240,C243,C265,C268` cross-braced PHD finger), the composite H3K9me3 binding pocket (`Y203,Y204,D207,Q219`), the unmodified H3K4 acidic pocket (`D212,D217,E218`), the variant HP1 chromoshadow-binding motif (`LYVKL@586`), the DAXX helical-bundle interaction motif (`DPENRI@1266`), and the C-terminal SNF2 ATPase/helicase motor (`CMGLGKTL@1595` with catalytic `K1600`, `DEGHILK@1719`, and `STKAGSLGINLV@2116`).
2. **Mouse `Atrx` (`UniProtKB:Q61687`, `AN17` / `PTN000085175`, 2476 aa, SV=3)**: Full-length `ADD + SNF2` ortholog conserving `12/12` ADD cysteines (`C170..C267`), `Y202,Y203,D206,Q218`, `D211,D216,E217`, `LFVKL@578`, `DPENRI@1245`, `CMGLGKTL@1580` (`K1585`), `DEGHILK@1704`, and `STKAGSLGINLV@2099`.
3. **Chicken `ATRX` (`UniProtKB:A0A8V0YT68`, `AN26` / `PTN000085184`, 2427 aa, SV=1)**: Full-length `ADD + SNF2` ortholog conserving `12/12` ADD cysteines (`C179..C276`), `Y211,Y212,D215,Q227`, `D220,D225,E226`, `DPENRI@1219`, `CMGLGKTL@1530` (`K1535`), `DEGHILK@1654`, and `STKAGSLGINLV@2051`.
4. ***Xenopus laevis* `LOC108700535` (`UniProtKB:A0A8J1LM63`, `AN28` / `PTN009197357`, 2366 aa, SV=1)**: Full-length `ADD + SNF2` tetrapod ortholog conserving `12/12` ADD cysteines (`C167..C264`), `Y199,Y200,D203,Q215`, `D208,D213,E214`, `DPENRY@1037`, `CMGLGKTL@1552` (`K1557`), `DEGHILK@1684`, and `STKAGSLCINLV@2006`. Contains three unresolved `X` calls (`X1540`, `X1992`, `X2225`) outside the catalytic active sites due to allotetraploid genome assembly gaps.
5. **Zebrafish `atrx` (`UniProtKB:A0A8M9QKH6`, `AN32` / `PTN000085191`, 2053 aa, live UniProt SV=2; PANTHER 19.0 SV=1 was 2005 aa)**: Full-length teleost `ADD + SNF2` ortholog conserving `12/12` ADD cysteines (`C162..C259`), `Y194,Y195,D198,Q210`, `D203,D208,E209`, `DPENRI@867`, `CMGLGKTL@1189` (`K1194`), `DEGHVLK@1313`, and `STRAGSLGINLV@1699`.
6. ***Drosophila melanogaster* `ADD1` (`UniProtKB:A1Z8R2`, `AN43` / `PTN005299667`, 1199 aa, isoform A, SV=1)**: Dipteran gene-fission `ADD-only` protein conserving `12/12` ADD cysteines (`C66,C69,C94,C97,C117,C120,C129,C132,C137,C140,C161,C164`) and the functional `F100,Y101` H3K9me2/3-binding dyad (where `Y101` aligns to human `Tyr204` and `C117` aligns to human `Cys220`), while completely lacking the `DPENR[IY]` DAXX motif and the entire C-terminal SNF2 ATPase/helicase motor (`NONE` for `CMGLGKTL`, `DEGH`, and `STKAGSLGINLV`).

---

## 5. Phylogenetic Gating Rules for `PTHR46357` Curation

1. **Family-wide (`PTN002923542`, `Eumetazoa`) functions supported across `ADD+SNF2` and `ADD-only` clades** (with pruning only for the ADD-deleted fragment `STRPU` `A0A7M7LW45` [`PTN008707567`] and H3K9-pocket-divergent `HELRO` `T1FQM6` [`PTN002923576`]):
   - `GO:0005634` (`nucleus`), `GO:0005721` (`pericentric heterochromatin`), `GO:0000792` (`heterochromatin`), `GO:0003682` (`chromatin binding`), `GO:0042393` (`histone binding`), `GO:0062072` (`histone H3K9me2/3 reader activity`), and `GO:0006338` (`chromatin remodeling` in the GO Biological Process sense encompassing heterochromatin formation/remodeling).
2. **`ADD + SNF2` motor-dependent functions restricted to full-length remodelers (`Euteleostomi` `PTN002923543` `16/16` + `STRPU` `A0A7M7NHG7` `PTN002245120`, absent in `Protostomia` `PTN002923565`, `Cnidaria` `PTN002923577`, non-SNF2 `STRPU` paralogs, and truncated Swiss-Prot fragments `P70486`, `P82798`, `P83946`)**:
   - `GO:0140658` (`ATP-dependent chromatin remodeler activity`), `GO:0016887` (`ATP hydrolysis activity`), `GO:0005524` (`ATP binding`), `GO:0031490` (`chromatin DNA binding`), and `GO:0031297` (`replication fork processing`).
