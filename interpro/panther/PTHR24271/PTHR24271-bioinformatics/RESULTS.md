# PTHR24271 Non-Circular Sequence, Catalytic Triad, and S1 Specificity-Pocket Survey

## Method and Data Source (100% Non-Circular)

`analyze.py` reads **exclusively** the local PANTHER 19.0 SQLite release cache (`.cache/panther_release/PANTHER19.0.sqlite`: `PTHR24271` Newick tree, raw FASTA multiple sequence alignment, node annotations, and subfamily assignments) without consulting GOA, PAINT (`PTHR24271-paint.tsv`), InterPro2GO, or UniProt functional annotations.

Using human Complement Factor D (`CFD`, `UniProtKB:P00746`, leaf `AN141` / `PTN002537020`, 253 aa, UniProt sequence version 5) as the structural coordinate anchor for the S1A chymotrypsin-fold serine endopeptidase domain (chymotrypsinogen numbering His57 / Asp102 / Asp189 / Gly193 / Ser195):

| Structural Role (Chymotrypsinogen) | Anchor `P00746` (`CFD`) Position | 1-Based PANTHER MSA Column | Canonical Active State |
|---|---|---|---|
| Catalytic general base (`His57`) | `His66` | `58` (0-based `57`) | `H` |
| Catalytic electrostatic stabilizer (`Asp102`) | `Asp114` | `104` (0-based `103`) | `D` |
| Primary S1 specificity pocket base (` residue 189`) | `Asp202` | `191` (0-based `190`) | `D` (tryptase), `S`/`G`/`A` (chymase/elastase), `T` (`GZMB`) |
| Oxyanion-hole amide donor (`Gly193`) | `Gly206` | `195` (0-based `194`) | `G` |
| Catalytic nucleophile (`Ser195`) | `Ser208` | `197` (0-based `196`) | `S` |

Full per-leaf coordinates across all 519 leaves are written to `survey.tsv`.

---

## Family-Wide Summary (`519` Leaves, `21` Species, `45` Subfamilies)

Across all **519** leaves in `PANTHER:PTHR24271` (`KALLIKREIN-RELATED`):

- **`INTACT_HDS` (`424 / 519`, 81.7%)**: Retain the complete `His`–`Asp`–`Ser` catalytic triad at MSA columns `58` / `104` / `197`.
- **`SUBSTITUTED_PSEUDOPROTEASE` (`56 / 519`, 10.8%)**: Align non-gap amino acids across the active site that substitute one or more catalytic triad positions (`His57`, `Asp102`, and/or `Ser195`), abolishing canonical serine-protease charge-relay catalysis.
- **`GAP_AT_TRIAD_FULL_LEN` (`18 / 519`, 3.5%)**: Sequences with `>= 170` aligned columns carrying an alignment gap at one or more triad columns (predominantly unreviewed mammalian/avian TrEMBL gene-prediction splice variants).
- **`TRUNCATED_OR_GAP` (`21 / 519`, 4.0%)**: Partial/fragment TrEMBL models (`< 170` aligned columns) missing the N-terminal (`His57`) or C-terminal (`Ser195`) half of the peptidase S1 domain (including rat `Klk3` fragment `P15950`, 188 aa, `--D-S`).

---

## Coordinates of Reviewed and Reference Mammalian Family Members

| Gene / Protein | Organism | UniProt | Subfamily | Leaf PTN | Seq Len | Catalytic Triad (`His57` / `Asp102` / `Ser195`) | S1 Pocket (`189`) | Active-Site Window (`192..199`) | Triad Status |
|---|---|---|---|---|---|---|---|---|---|
| `CFD` (Complement factor D) | Human | `P00746` | `PTHR24271:SF54` | `PTN002537020` | 253 | `His66` / `Asp114` / `Ser208` (`H-D-S`) | `Asp202` | `KGDSGGPL` | `INTACT_HDS` |
| `Cfd` (Complement factor D / Adipsin) | Mouse | `P03953` | `PTHR24271:SF54` | `PTN000667838` | 259 | `His66` / `Asp115` / `Ser209` (`H-D-S`) | `Asp203` | `RGDSGSPL` | `INTACT_HDS` |
| `Cfd` (Complement factor D) | Rat | `P32038` | `PTHR24271:SF54` | `PTN000667839` | 263 | `His66` / `Asp115` / `Ser209` (`H-D-S`) | `Asp203` | `RGDSGGPL` | `INTACT_HDS` |
| `AZU1` (Azurocidin / HBP / CAP37) | Human | `P20160` | `PTHR24271:SF10` | `PTN002517881` | 251 | `Ser67` / `Asp115` / `Gly201` (`S-D-G`) | `Gly195` | `NGDGGTPL` | `SUBSTITUTED_PSEUDOPROTEASE` |
| `CTSG` (Cathepsin G) | Human | `P08311` | `PTHR24271:SF13` | `PTN002517880` | 255 | `His64` / `Asp108` / `Ser201` (`H-D-S`) | `Ala195` | `KGDSGGPL` | `INTACT_HDS` |
| `KLK3` (Prostate-specific antigen / PSA) | Human | `P07288` | `PTHR24271:SF73` | `PTN002537028` | 261 | `His65` / `Asp120` / `Ser213` (`H-D-S`) | `Ser207` | `SGDSGGPL` | `INTACT_HDS` |
| `KLK2` (Kallikrein-2) | Human | `P20151` | `PTHR24271:SF94` | `PTN002537027` | 261 | `His65` / `Asp120` / `Ser213` (`H-D-S`) | `Asp207` | `GGDSGGPL` | `INTACT_HDS` |
| `Klk9` (`Klk1c9`, Submandibular kallikrein-9) | Rat | `P07647` | `PTHR24271:SF47` | `PTN000668824` | 259 | `His63` / `Asp118` / `Ser211` (`H-D-S`) | `Asp205` | `TGDSGGPL` | `INTACT_HDS` |
| `GZMK` (Granzyme K) | Human | `P49863` | `PTHR24271:SF52` | `PTN002537048` | 264 | `His67` / `Asp116` / `Ser214` (`H-D-S`) | `Asp208` | `KGDSGGPL` | `INTACT_HDS` |
| `GZMA` (Granzyme A) | Human | `P12544` | `PTHR24271:SF69` | `PTN002537049` | 262 | `His69` / `Asp114` / `Ser212` (`H-D-S`) | `Asp206` | `NGDSGSPL` | `INTACT_HDS` |
| `GZMB` (Granzyme B) | Human | `P10144` | `PTHR24271:SF81` | `PTN002517876` | 247 | `His64` / `Asp108` / `Ser203` (`H-D-S`) | `Thr197` | `KGDSGGPL` | `INTACT_HDS` |
| `PRSS37` (Inactive serine protease 37) | Human | `A4D1T9` | `PTHR24271:SF61` | `PTN002555840` | 235 | `His55` / `Asp99` / `Ala192` (`H-D-A`) | `Arg186` | `GEVAVATV` | `SUBSTITUTED_PSEUDOPROTEASE` |
| `Prss37` (Inactive serine protease 37) | Mouse | `Q9DAA4` | `PTHR24271:SF61` | `PTN000666993` | 237 | `His55` / `Asp99` / `Ala192` (`H-D-A`) | `Arg186` | `GEVAVATV` | `SUBSTITUTED_PSEUDOPROTEASE` |

---

## Multi-Leaf Non-Catalytic Pseudoprotease Clades Identified in `PTHR24271`

1. **Eutherian Azurocidin Clade `PTN001208506` (`PTHR24271:SF10` `AZUROCIDIN`, `SPECIATION` at `Eutheria`, `7 / 7` leaves substituted)**:
   - Subfamily `PTHR24271:SF10` (`PTN008611753`, `Tetrapoda`, 9 leaves) splits into two sister clades:
     - *Xenopus laevis* `prtn3.L` (`Q2VPG1`) and `prtn3.S` (`A0A1L8HNC4`), which **retain** an intact `H-D-S` catalytic triad (`His66` / `Asp113` / `Ser199`, motif `FGDSGGPL`).
     - Eutherian `AZU1` clade **`PTN001208506`** (7 leaves: human `P20160`, chimp `H2QET5`, gorilla `G3QF49`, macaque `F6QFF9`, bovine `G3N2H4`, pig `P80015`, horse `A0A3Q2HZX9`), in which **every member (`7 / 7`)** carries dual active-site substitutions replacing both catalytic `His57` (`His->Ser`: `Ser67` in human `P20160`, chimp `H2QET5`, gorilla `G3QF49`, macaque `F6QFF9`, pig `P80015`, horse `A0A3Q2HZX9`; `Ser81` in bovine `G3N2H4`) and catalytic `Ser195` (`Ser->Gly` in 6 species: `Gly201` in human `P20160` with motif `NGDGGTPL`; `Ser->Arg199` in pig `P80015` with motif `QGDRGTPL`).
   - Thus, catalytic triad loss occurred specifically on the stem of **`PTN001208506`** (`Eutheria`), converting a myeloid granule protease ancestor into the catalytically dead antimicrobial/chemotactic protein azurocidin (`AZU1` / HBP / CAP37).

2. **Therian `PRSS37` Clade `PTN000666984` (`PTHR24271:SF61` `INACTIVE SERINE PROTEASE 37-RELATED`, `SPECIATION` at `Theria`, `15 / 15` leaves non-catalytic)**:
   - All 12 eutherian orthologs (including human `A4D1T9` and mouse `Q9DAA4` / `MGI:1914940`) carry `His55` / `Asp99` / `Ala192` (`H-D-A`, `His54`/`Asp98`/`Ala191` in dog `A0A8I3Q844`) within a degenerated `GE[V/L]AVATV` loop that also replaces the oxyanion-hole `Gly193` with `Glu` and `Asp194` with `Val`/`Leu`. The 3 *Monodelphis domestica* paralogs carry `H-N-I` (`F7G5G1`, `VEAILAAV`), `Q---W` (`A0A5F8HF28`), or a C-terminal truncation (`F7G5Q8`).

3. **Boreoeutherian Non-Primate Clades of `PTHR24271:SF56` (`SERINE PROTEASE 58` / `PRSS58`, root `PTN000668729`, 13 leaves)**:
   - Whereas the 5 Catarrhini sequences (including human `PRSS58` `Q8IYP2`, `His56` / `Asp101` / `Ser195`) retain `H-D-S` despite an atypical `KEVSAAPA` active-site loop (`Gly193->Glu193`, `Asp194->Val194`), both the **Murinae clade `PTN000668736`** (2 leaves: mouse `Prss58` `Q8BW11` `His56`/`Asp101`/`Thr195` and rat `Prss58` `Q6IE06` `His55`/`Asp100`/`Thr194`, motif `KEVTAAPA`) and the **Laurasiatheria clade `PTN000668746`** (6 leaves: bovine `F1MQL3` `H-D-T` and `Q32LI2` `N-N-T`, pig `F1SRS0` `H-N-T`, horse `F7A072` `H-D-T`, cat `M3VWI8` `H-D-T`, dog `A0A8I3PIH7` `H-D-T`) substitute the nucleophile `Ser195->Thr` (`8 / 8` non-HDS).

4. **Laurasiatheria Clade `PTN000668740` (`PTHR24271:SF64`, `SPECIATION` at `Laurasiatheria`, `4 / 4` leaves substituted)**:
   - While opossum `A0A5F8GNR6` retains `H-D-S`, all 4 Laurasiatheria orthologs (bovine `F1MGE8` `H-D-L`, horse `A0A5F5PTD8` `H-D-A`, cat `M3XG89` `H-D-D`, dog `A0A8I3PQP7` `H-D-A`) replace `Ser195` with hydrophobic or acidic residues (`KE[V/I/L][L/A/D]AAP[I/V]`).

5. **Smaller Lineage-Specific Triad-Substituted Clades**:
   - **`PTN009089103`** (`PTHR24271:SF92`, *Xenopus* speciation clade, `2 / 2` leaves: `XENLA` `A1L2K0` `A-N-S`, `XENTR` `A0A6I8PQJ8` `T-N-G`).
   - **`PTN007783562`** (`PTHR24271:SF96`, *Oryzias latipes* duplication clade, `2 / 2` leaves: `A0A3B3HU74` `H-D-A`, `H2LL46` `H-D-A`).
   - **`PTN009089199`** (`PTHR24271:SF94`, *Rattus norvegicus* 4-leaf `Klk2`-clade tandem-duplication pseudoprotease/fragment cluster: `A0A8I5ZXK8` `L-D-S`, `M0R3T3` `S-N-S`, `A0A8I6ALB4` `--D-S` 130 aa fragment, `M0R8E3` `H-D-L`).

---

## Primary S1 Specificity-Pocket Architecture (`MSA Column 191` / Chymotrypsinogen `189`)

Among the **424** `INTACT_HDS` leaves in `PTHR24271`, residue 189 at the bottom of the S1 specificity pocket partitions the family into distinct cleavage-specificity regimes:

- **Trypsin-like / Tryptase (`Asp189`: `206 / 424`, 48.6%; `Glu189`: `6 / 424`, 1.4%)**: Cleavage after basic P1 residues (`Arg`/`Lys`). Conserved across `SF54` (`CFD`: human `Asp202`, mouse/rat `Asp203`), `SF52` (`GZMK`: human `Asp208`), `SF69` (`GZMA`: human `Asp206`), `SF94` (`KLK2`: human `Asp207`), and most tissue kallikreins (`SF47` `KLK1`, `SF19` `KLK6`, `SF48` `KLK14`, `SF59` `KLK5`, `SF62` `KLK8`, `SF63` `KLK12`, `SF65` `KLK4`, `SF66` `KLK10`, `SF68` `KLK11`, `SF3` `KLK13`; `KLK15` `SF60` carries `Glu203` in human `Q9H2R5` and `Asp` in rodents).
- **Elastase / Proteinase-3 / Kallikrein-9 small-hydrophobic or chymotrypsin-like (`Gly189`: `75 / 424`, 17.7%)**: Includes `SF55` (`PRSS57`: human `Gly212`), `SF57` (`KLK9`: human `Gly198`), `SF5` (`PRSS51`), `SF87`, and *Xenopus* `prtn3` (`SF10`).
- **Chymase / PSA chymotrypsin-like (`Ser189`: `57 / 424`, 13.4%; `Asn189`: `24 / 424`, 5.7%)**: Cleavage after bulky hydrophobic/aromatic P1 residues (`Tyr`/`Phe`/`Leu`). Includes `SF73` (`KLK3`/PSA: human `Ser207`, diverged from `Asp207` in sister `KLK2` `SF94`), `SF24` (`CMA1`: human `Ser197`, rodent `Asn197`), `SF23` (rodent mast cell chymases), and `SF45` (`KLK7` stratum corneum chymotryptic enzyme: human `Asn199`).
- **Dual Chymase/Tryptase & Met-ase (`Ala189`: `35 / 424`, 8.3%)**: Includes human `CTSG` (`SF13`: `Ala195` in human `P08311` vs `Ser195`/`Ser196` in mouse/rat `Ctsg`; dual aromatic/basic P1 accommodation mediated with `Glu226`), `SF51` (`GZMM`: human `Ala201`), and `SF22` (`Mcpt8`).
- **Granzyme B / H (`Thr189`: `8 / 424`, 1.9%)**: Includes human `GZMB` (`SF81`: `Thr197`, where `Arg226` confers strict P1-`Asp` aspase specificity) and human `GZMH` (`SF70`: `Thr196`, chymase-like).
