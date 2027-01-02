# PANTHER:PTHR11681 Bioinformatics Survey (`PANTHER19.0.sqlite`)

## Data Source and Reproducibility

`analyze.py` queries `.cache/panther_release/PANTHER19.0.sqlite` exclusively (`family`, `node`, and `leaf` tables for `PTHR11681`, read-only) with zero reads of `PTHR11681-entries.csv`, `PTHR11681-paint.tsv`, `PTHR11681-metadata.yaml`, or any `*-ai-review.yaml`. Per-leaf metrics for all 47 PANTHER 19.0 tree leaves across 24 species are recorded in `survey.tsv`.

Human oxytocin-neurophysin 1 precursor (`UniProtKB:P01178`, `AN22`, 125 aa) aligns 1:1 without insertions or deletions to all 125 PANTHER match columns (`1..125`), providing a direct reference coordinate frame for the signal peptide (`1-19`), cyclic nonapeptide hormone (`20-28`), dibasic cleavage/amidation tripeptide (`29-31`), and central 14-cysteine Neurophysin carrier domain (`32-125`).

## Phylogenetic Topology and Concerted Evolution Artifact

Parsing the PANTHER 19.0 Newick tree and subfamily assignments across all 47 leaves reveals three monophyletic subfamilies and two paraphyletic subfamilies:

| Subfamily | Tree Leaves | Tree Monophyly | Lineage & Peptide Composition |
| :--- | :---: | :--- | :--- |
| `PTHR11681:SF2` | 12 | Monophyletic (`PTN000188237` / `AN17`) | Eutherian oxytocin-neurophysin 1 precursors (`CYIQNCPLG`, 11/12 intact; 1 N-terminally truncated *Gorilla* prediction `G3R859`) |
| `PTHR11681:SF9` | 20 | Paraphyletic | 13 eutherian `AVP` leaves (`PTN000188254`) + 2 marsupial `AVP` paralogs (`F7FVE9` Lys-vasopressin / phenypressin, `F7D0Q1` Arg-vasopressin) + 5 non-therian tetrapod oxytocin/mesotocin precursors (`F7BNK7` platypus `CYIQNCPLG`; `E1C7F2` chicken and `A0A1L8HKH4`/`A0A1L8HSF0`/`F6X0Y1` *Xenopus* `CYIQNCPIG`) |
| `PTHR11681:SF15` | 4 | Monophyletic (`PTN008523749` / `AN5`) | Non-mammalian tetrapod vasotocin-neurophysin-copeptin precursors (`P24787` chicken, `A0A8J0TA94`/`A0A1L8HKK2`/`A0A803J9E9` *Xenopus*, all `CYIQNCPRG`) |
| `PTHR11681:SF13` | 3 | Monophyletic (`PTN000188276` / `AN77`) | Clupeocephalan teleost precursors: `Q8AV79` zebrafish vasotocin (`CYIQNCPRG`), `A0A3B3IJH1` medaka vasotocin (`CYIQNCPRG`), and `H2LFK3` medaka isotocin (`CYISNCPIG`) |
| `PTHR11681:SF5` | 8 | Paraphyletic | Basal grade spanning teleost/holostean isotocin (`Q8UUT8` zebrafish `CYISNCPIG`, `W5LYV0` gar `CFISNCPLG`, `W5LYW1` gar `CYISNCPIG`), cephalochordate (`C3Y3Y0` `CYIINCPRG`), echinoderm NGFFFamide-neurophysin (`A0A7M7NTV5`), and protostome inotocin/vasopressin-like precursors (`A3RE83` *Tribolium* `CLITNCPRG`, `E9H8T6` *Daphnia* `CFITNCPPG`, `T1G361` *Helobdella* `CFIRNCPIG`) |

Because mammalian `OXT` and `AVP` lie head-to-head/tail-to-tail in inverted/tandem synteny and undergo recurrent Exon 2 gene conversion across the ~94-aa Neurophysin carrier domain (which contributes ~75% of the 125 aligned match columns), the PANTHER 19.0 gene tree nests eutherian `OXT` (`PTN000188237`, `SF2`) and eutherian `AVP` (`PTN000188254`, `SF9`) as sister clades under a post-therian duplication node (`PTN000188231`) rather than grouping eutherian `OXT` with non-therian tetrapod oxytocin/mesotocin (`F7BNK7`, `E1C7F2`, `F6X0Y1`) or eutherian `AVP` with tetrapod vasotocin (`SF15`). Consequently, `PTN008523751` (`AN12`, Tetrapoda) subtends both eutherian `OXT` and eutherian `AVP` alongside non-mammalian mesotocin, whereas true eutherian paralog specificity only separates below `PTN000188231` (`PTN000188237` vs `PTN000188254`).

## Nonapeptide Disulfide Ring, Position-8 Selectivity Determinant, and Amidation Motif

Across the 47 leaves, 42/47 encode an intact cyclic nonapeptide hormone motif (`Cys1-X2-X3-X4-Asn5-Cys6-Pro7-X8-Gly9` at MSA columns `20-28`) with invariant `Cys20`, `Asn24`, `Cys25`, `Pro26`, and `Gly28` (`CCNPG` conserved in 42/42 cyclic-peptide leaves) followed immediately by a canonical `Gly29-Lys30-Arg31` (`GKR`, 41/42) or `Gly29-Lys30-Lys31` (`GKK` in leech `T1G361`, 1/42) prohormone convertase / peptidylglycine alpha-amidating monooxygenase (`PAM`) processing site:

- **Neutral aliphatic position 8 (`Leu27` or `Ile27`, 21/42 cyclic leaves)**: Defines the oxytocin (`CYIQNCPLG`, 11/11 intact `SF2` + platypus `F7BNK7`), mesotocin (`CYIQNCPIG`, 4/4 sauropsid/amphibian leaves in `SF9`), isotocin (`CYISNCPIG` in zebrafish `Q8UUT8`, medaka `H2LFK3`, and gar `W5LYW1`; `CFISNCPLG` in gar `W5LYV0`), and leech (`CFIRNCPIG` in `T1G361`) peptides.
- **Basic position 8 (`Arg27` or `Lys27`, 20/42 cyclic leaves)**: Defines vertebrate Arg-vasopressin (`CYFQNCPRG`, 10 leaves in `SF9`), porcine and opossum Lys-vasopressin (`CYFQNCPKG` in `P01183` and `F7FVE9`), tetrapod and teleost vasotocin (`CYIQNCPRG`, 4/4 `SF15` + zebrafish `Q8AV79` and medaka `A0A3B3IJH1` in `SF13`), amphioxus (`CYIINCPRG` in `C3Y3Y0`), and *Tribolium castaneum* insect inotocin (`CLITNCPRG` in `A3RE83`).
- **Proline position 8 (`Pro27`, 1/42 cyclic leaves)**: Crustacean *Daphnia pulex* `E9H8T6` encodes `CFITNCPPG` (`GKR`).
- **Non-nonapeptide echinoderm precursor (`1/47`)**: Sea urchin *Strongylocentrotus purpuratus* `A0A7M7NTV5` (`AN87`, 266 aa, `SF5`) lacks the Cys1-Cys6 cyclic nonapeptide (`NYEEETPFF` aligned at cols `20-28`) and instead encodes two tandem `NGFFFGKR` repeats upstream of an intact 14-Cys Neurophysin domain (`Glu222` conserved at col 78), representing the ambulacrarian NGFFFamide-neurophysin precursor.
- **N-terminally truncated / mispredicted mammalian entries lacking the nonapeptide (`4/47`)**:
  - `UniProtKB:P01182` (`HORSE`, `SF9`, 92 aa): Mature Neurophysin-2 protein sequence lacking signal peptide, vasopressin nonapeptide, and most of copeptin.
  - `UniProtKB:G3R859` (`GORGO`, `SF2`, 100 aa): Ensembl prediction missing Exon 1 (no Met1, signal peptide, or oxytocin nonapeptide), retaining all 14 Neurophysin cysteines (`E53` at col 78).
  - `UniProtKB:A0A3Q1LXY0` (`BOVIN`, `SF9`, 193 aa) and `UniProtKB:A0A5G2RBT2` (`PIG`, `SF9`, 179 aa): Unreviewed TrEMBL predictions with non-canonical N-termini replacing Exon 1 (canonical intact paralogs `P01180` and `P01183` are present in the same species).
- **Direct mature protein fragments lacking only the signal peptide (`2/47`)**: `UniProtKB:P01176` (`HORSE`, `SF2`, 105 aa, starts at `Cys1` of `CYIQNCPLG`) and `UniProtKB:W5LYW1` (`LEPOC`, `SF5`, 166 aa, lacks Met1).

## Neurophysin 7-Disulfide Scaffold and `Glu78` (`Glu47`) Hormone-Binding Salt Bridge

- **Salt-bridge glutamate (`Glu78` on `P01178` / `P01185` = mature Neurophysin `Glu47`, MSA col 78)**: Strictly conserved as `Glu` in **46/47 (97.9%)** family members — including mammalian `OXT` (`P01178` `E78`, `P35454` `E78`, `P01179` `E78`) and `AVP` (`P01185` `E78`, `P35455` `E82`), zebrafish `oxt` (`Q8UUT8` `E79`) and `avp` (`Q8AV79` `E80`), *Tribolium* inotocin (`A3RE83` `E81`), and sea urchin NGFFFamide-neurophysin (`A0A7M7NTV5` `E222`). Only *Daphnia pulex* `E9H8T6` substitutes this site (`T87`).
- **Aromatic pocket residue (`Tyr80` on `P01178` / `P01185` = mature Neurophysin `Tyr49`, MSA col 80)**: Conserved as aromatic `Tyr` or `Phe` in 42/47 leaves (`Tyr` in 35/47 including all mammalian `OXT`/`AVP`; `Phe` in 7/47 including *Xenopus* vasotocin, chicken mesotocin `E1C7F2`, zebrafish `oxt` `Q8UUT8` `F81`, and *Tribolium* `A3RE83` `F83`), while substituted by `Gln82` in zebrafish `avp` (`Q8AV79`) and `Leu`/`Met`/`Val` in `C3Y3Y0`, `E9H8T6`, `T1G361`, and `A0A7M7NTV5`.
- **14 conserved Neurophysin cysteines (7 intramolecular disulfide bridges, MSA cols `41, 44, 52, 58, 59, 65, 75, 85, 92, 98, 104, 105, 110, 116`)**: All 14 cysteines are conserved simultaneously in **43/47 (91.5%)** leaves. Only 4 leaves lack 1–3 aligned cysteines: *Gorilla* TrEMBL `G3RSG3` (`11/14`, internal Exon 2 assembly/splice defect), spotted gar `W5LYV0` (`13/14`, `C41->H`), *Helobdella* `T1G361` (`12/14`, C-terminal truncation before `C110`/`C116`), and *Daphnia* `E9H8T6` (`11/14`, `C85->T, C110->L, C116->-`).

## C-Terminal Copeptin Extension and Lineage-Specific N-Glycosylation

Measuring the C-terminal extension downstream of the Neurophysin core reveals a sharp evolutionary split:

1. **Glycosylated Copeptin (`17/47` leaves: 4/4 `SF15` tetrapod vasotocin + 13/15 therian `AVP` in `SF9`, plus `G3RSG3` `18/47` total with `N-X-[S/T]`)**: Retains a 36–46 aa C-terminal copeptin domain carrying both the conserved amphipathic Leu-rich core (`[LVIM]Lx[LVIM][LVIM]x[LVIM]`, e.g., `ALLLRLVQL` in `P01185`, `DLLLRLLHL` in `P24787`) and a canonical `N-X-[S/T]` N-glycosylation sequon (`NAT@131` in human `P01185`, `NAT@135` in mouse `P35455` and rat `P01186`, `NLT@131` in chicken `P24787`, `NTT`/`NMT` in *Xenopus* `SF15`). Among intact therian `AVP` paralogs, only opossum Lys-vasopressin `F7FVE9` lost the sequon (`SSWT`) while opossum Arg-vasopressin `F7D0Q1` retains `NET@133`.
2. **Unglycosylated Copeptin-Like C-Terminal Tail (`7/47` canonical leaves)**: Teleost vasotocin (`Q8AV79`, `A0A3B3IJH1`) and teleost isotocin (`Q8UUT8`, `H2LFK3`) retain a 25–33 aa unglycosylated C-terminal extension preserving the Leu-rich motif (`ETLLRLLNL` in `Q8AV79`, `DLLLKLLHL` in `Q8UUT8`) without an `N-X-[S/T]` sequon; amphioxus `C3Y3Y0` (`29 aa`) and *Tribolium* `A3RE83` (`19 aa`) carry shorter unglycosylated C-terminal tails.
3. **Complete Copeptin Loss in Tetrapod Oxytocin/Mesotocin (`17/17` tetrapod `OXT`/mesotocin leaves)**: Every tetrapod oxytocin/mesotocin precursor — all 12 eutherian `SF2` leaves (`0-1 aa` past col 125) and all 5 non-therian tetrapod oxytocin/mesotocin leaves in `SF9` (`F7BNK7`, `E1C7F2`, `A0A1L8HKH4`, `A0A1L8HSF0`, `F6X0Y1`, `1-3 aa` past col 125) — terminates immediately after Neurophysin I, demonstrating that C-terminal copeptin truncation occurred specifically in the ancestral tetrapod oxytocin/mesotocin lineage after the jawed-vertebrate vasotocin/isotocin duplication.
