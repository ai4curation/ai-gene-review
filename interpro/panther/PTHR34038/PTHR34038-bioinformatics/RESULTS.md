# Non-Circular Sequence and Structural-Motif Survey of `PANTHER:PTHR34038`

## Scope and Reproducibility

This analysis surveys all **30 PANTHER 19.0 reference-proteome tree leaves** across **19 bilaterian species** in **`PANTHER:PTHR34038`** (*ATP SYNTHASE MEMBRANE SUBUNIT DAPIT, MITOCHONDRIAL*; sole subfamily **`PANTHER:PTHR34038:SF1`**, *ATP SYNTHASE MEMBRANE SUBUNIT K, MITOCHONDRIAL*), together with **`PTHR34038-entries.csv`** (**5 reviewed Swiss-Prot entries**: `UniProtKB:Q96IX5`, `UniProtKB:Q78IK2`, `UniProtKB:Q9JJW3`, `UniProtKB:Q3ZBI7`, and `UniProtKB:Q9VR93`, all 5 of which sit among the 30 PANTHER 19.0 tree leaves).

To prevent circularity, `analyze.py` reads **exclusively**:
1. `.cache/panther_release/PANTHER19.0.sqlite` (PANTHER 19.0 phylogenetic tree, profile-HMM alignment, and native ungapped sequences);
2. `interpro/panther/PTHR34038/PTHR34038-entries.csv` (InterPro/UniProt member accession table); and
3. `.cache/uniprot_seq` (live ungapped UniProtKB sequences and sequence versions).

Zero GOA annotations, PAINT rows, or UniProt functional free-text comments are read by `analyze.py`. All reported residue numbers are 1-based Met1-inclusive coordinates on native **ungapped** protein sequences (`0` gap characters), anchored on human `ATP5MK` / `ATP5MD` (`UniProtKB:Q96IX5`, 58 aa, UniProt sequence version 1; mature chain 2–58 after initiator Met1 cleavage, so mammalian mature subunit-k numbering in cryo-EM structures is human precursor numbering minus 1).

Reproduce from repository root:
```bash
python interpro/panther/PTHR34038/PTHR34038-bioinformatics/analyze.py
```

---

## Taxonomic Distribution and Live UniProtKB Status

- **Strict bilaterian restriction**: The `PTHR34038` tree root `PTN002145699` is a speciation node at **Bilateria** (`NCBITaxon:33213`, 30 leaves across 19 species), bifurcating into **Euteleostomi** (`PTN002854605`, 23 leaves across 14 vertebrate species: 19 Mammalia + 4 Neopterygii) and **Arthropoda** (`PTN002145737`, 7 leaves across 5 species: *Drosophila melanogaster*, *Anopheles gambiae*, *Tribolium castaneum*, *Daphnia pulex*, and *Ixodes scapularis*). `PTHR34038` contains zero fungi, plants, non-bilaterian eukaryotes, nematodes, or prokaryotes (fungi utilize the non-homologous `Atp19` subunit k, and *Caenorhabditis elegans* lacks nuclear subunits j and k altogether).
- **Live vs. retired sequence models**: Of the 30 PANTHER 19.0 tree leaves, **22 are active in live UniProtKB** (all with `seq_matches_panther19 = True`), whereas **8 unreviewed TrEMBL/Ensembl leaves have been deleted/retired in live UniProtKB** (all 6 *Felis catus* Ensembl retrocopy models `A0A337SJG4`, `A0A337SAY6`, `M3WX73`, `A0A337SP39`, `A0A337S111`, `M3VYE9`; duplicate bovine model `A0A3Q1ML84`; and *Ixodes scapularis* `B7QDF4`). Native ungapped PANTHER 19.0 sequences were retained to score those 8 historical leaves.

---

## Tripartite Sequence-Structure Architecture of Canonical Fo Subunit k (`CANONICAL_FO_K`, 23/30 Leaves)

Across the **23/30** canonical bilaterian subunit-k leaves (48–63 aa; single hydrophobic 18-aa window with `nt65_kd18_score = 1.328–2.094` and `tm_core_charged_count = 0`), subunit k (`DAPIT` / `ATP5MK`) exhibits a conserved tripartite organization:

1. **N-terminal matrix/juxtamembrane amphipathic segment (`Phe12–Asn20` in human `Q96IX5`)**:
   - Aromatic `Phe19` (`Phe`/`Tyr`) is conserved in **30/30** PANTHER 19.0 leaves (**22/22** live UniProtKB entries; **23/23** `CANONICAL_FO_K`), paired with `Asn20` in **28/30** leaves (**22/22** live UniProtKB) and basic `Lys17` (`Lys`/`Arg`) in **29/30** leaves (**21/22** live UniProtKB; substituted to `Glu9` only in *Drosophila* testis paralog `Q9VR93`). In mammalian orthologs (`Q96IX5`, `Q78IK2`, `Q9JJW3`, `Q3ZBI7`), `Lys16` and `Lys17` form a conserved dibasic motif corresponding to the reversible matrix-proximal acetylation sites regulated by mitochondrial deacetylase `SIRT3`.
2. **Invariant `Gly26-Arg27` juxtamembrane basic N-cap and `Ala33-Thr34-Tyr35-Gly36` Fo wedge transmembrane α-helix (`Ala33–Phe45` in human `Q96IX5`)**:
   - `Gly26` is **100% invariant (`30/30` leaves)** and `Arg27` (mature `kArg-26` in mammalian Complex V) is conserved as `Arg` in **28/30** leaves (**22/22** live UniProtKB entries and **23/23** `CANONICAL_FO_K`), positioning a guanidinium N-cap at the inner-membrane leaflet interface immediately upstream of the transmembrane span.
   - Entry into the single-pass Fo transmembrane helix is marked by **`Ala33`** (`Ala`/`Val` in **30/30** leaves), **100% invariant `Thr34`** (**30/30** leaves across both Euteleostomi and Arthropoda), aromatic **`Tyr35`** (`Tyr`/`Phe`/`Trp` in **29/30** leaves; `Trp27` in *Drosophila* `Q9VR93`), and small-sidechain **`Gly36`** (`Gly`/`Ala` in **28/30** leaves: `Gly` in tetrapods, *Daphnia*, and *Ixodes*; `Ala` in teleosts and insects), providing a low-steric-bulk helical packing groove where subunit k contacts subunits `e`, `g`, and `a` and bound cardiolipin inside the Fo peripheral-stalk membrane wedge.
   - The 13-residue hydrophobic transmembrane core (`Ala33–Phe45` in `Q96IX5`, centered on `Ile41`, which is nonpolar aliphatic in **29/30** leaves and **23/23** `CANONICAL_FO_K`) exits into the intermembrane space through an aromatic belt (`Tyr44`/`Phe45` in vertebrates; `Tyr40` in *Drosophila* `Q9W2U8`).
3. **Positively charged intermembrane-space (IMS) stop-transfer C-terminal tail (`Lys46–Thr58` in human `Q96IX5`)**:
   - Every surveyed protein (**30/30** leaves; **22/22** live UniProtKB) retains **≥2 basic (`Lys`/`Arg`) residues** within the 9-residue C-terminal stop-transfer segment (`ims_basic_count = 3–5` across all focal orthologs, including `Lys46`, `Arg48`, `Lys50`, `Lys51` in human `Q96IX5`), anchoring the C-terminus at the anionic IMS leaflet and peripheral-stalk dimer interface. Exon 3 of human `ATP5MK` encodes the transmembrane and C-terminal domain downstream of codon 29 (`Asn29`), explaining why homozygous splice-donor mutations (`c.87+1G>C` and `c.87+1G>A`) that skip exon 3 completely eliminate the membrane-anchoring and dimer-stabilizing module.

---

## Clade Summary (`30` PANTHER 19.0 Leaves in `PTHR34038:SF1`)

| Clade Group | Leaves (`n`) | Live UniProt | `CANONICAL_FO_K` | Length (aa) | `nt65_kd18_score` | `Arg27` (`R`) | `Thr34` (`T`) | `Tyr35` (`Y/F/W`) | Representative & Focal Members |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `SF1_Mammalia` | 19 | 12 | 14 | 57–90 | 1.378–1.839 | 17/19 | 19/19 | 18/19 | Human `Q96IX5` (58 aa), mouse `Q78IK2` (58 aa), rat `Q9JJW3` (58 aa), bovine `Q3ZBI7` (58 aa), dog `A0A8I3PX70` (58 aa), opossum `F6T294` (58 aa), platypus `F6UWI6` (57 aa) |
| `SF1_Neopterygii` | 4 | 4 | 3 | 58–59 | 1.633–2.094 | 4/4 | 4/4 | 4/4 | Zebrafish `H0WES8` (`atp5mk`, 58 aa), medaka `A0A3B3HJF4` (58 aa), spotted gar `W5N1L3` (59 aa), plus divergent medaka duplicate `A0A3B3I6H2` (58 aa) |
| `SF1_Arthropoda` | 7 | 6 | 6 | 48–302 | 1.328–1.778 | 7/7 | 7/7 | 7/7 | *Drosophila* somatic `Q9W2U8` (`Neb-cGP`, 48 aa), testis `Q9VR93` (`CG15458`, 63 aa), C-terminally extended testis paralog `Q9VR92` (`CG15459`, 302 aa), *Anopheles* `A7UUX6` (50 aa), *Tribolium* `D6X4R9` (54 aa), *Daphnia* `E9FUJ9` (57 aa), *Ixodes* `B7QDF4` (58 aa) |

---

## Focal Target Proteins and Reviewed Swiss-Prot Members

| Accession | Gene | Species | Leaf PTN | Seq Ver | Len | `nt65_kd18` (window) | `K16` | `K17` | `F19` | `G26` | `R27` | `A33` | `T34` | `Y35` | `G36` | `I41` | `Y44` | `F45` | `K46` | `R48` | `imsKR` |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Q96IX5` | `ATP5MK` | `HUMAN` | `PTN002531504` | 1 | 58 | `1.839` (30–47) | `K16` | `K17` | `F19` | `G26` | `R27` | `A33` | `T34` | `Y35` | `G36` | `I41` | `Y44` | `F45` | `K46` | `R48` | 4 |
| `Q78IK2` | `Atp5mk` | `MOUSE` | `PTN002145726` | 1 | 58 | `1.822` (30–47) | `K16` | `K17` | `F19` | `G26` | `R27` | `A33` | `T34` | `Y35` | `G36` | `L41` | `Y44` | `F45` | `K46` | `R48` | 4 |
| `Q9JJW3` | `Atp5mk` | `RAT` | `PTN002145725` | 1 | 58 | `1.822` (30–47) | `K16` | `K17` | `F19` | `G26` | `R27` | `A33` | `T34` | `Y35` | `G36` | `L41` | `Y44` | `F45` | `K46` | `R48` | 4 |
| `Q3ZBI7` | `ATP5MK` | `BOVIN` | `PTN002145712` | 1 | 58 | `1.839` (30–47) | `K16` | `K17` | `F19` | `G26` | `R27` | `A33` | `T34` | `Y35` | `G36` | `I41` | `Y44` | `F45` | `K46` | `R48` | 4 |
| `H0WES8` | `atp5mk` | `DANRE` | `PTN002145703` | 1 | 58 | `2.094` (30–47) | `A16` | `K17` | `F19` | `G26` | `R27` | `A33` | `T34` | `Y35` | `A36` | `I41` | `F44` | `F45` | `K46` | `K48` | 5 |
| `Q9W2U8` | `Neb-cGP` | `DROME` | `PTN002145744` | 1 | 48 | `1.472` (26–43) | `S12` | `K13` | `F15` | `G22` | `R23` | `A29` | `T30` | `Y31` | `A32` | `L37` | `Y40` | `Q41` | `V42` | `K44` | 4 |
| `Q9VR93` | `CG15458` | `DROME` | `PTN002145743` | 1 | 63 | `1.328` (20–37) | `N8` | `E9` | `F11` | `G18` | `R19` | `A25` | `T26` | `W27` | `A28` | `V33` | `L36` | `V37` | `K38` | `H40` | 5 |
| `Q9VR92` | `CG15459` | `DROME` | `PTN002145742` | 1 | 302 | `1.461` (20–37) | `K6` | `K7` | `F9` | `G16` | `R17` | `A23` | `T24` | `Y25` | `A26` | `L31` | `V34` | `Y35` | `K36` | `R38` | 4 |

---

## Sequence-Derived Structural and Paralogy Outliers (`7/30` Leaves)

Pure sequence inspection separates three distinct classes of non-canonical leaves within `PTHR34038:SF1`:

1. **Transmembrane-disrupted Carnivora retrocopies (`DEGRADED_TM_RETROCOPY`, 4 leaves: 2 live canine + 2 deleted feline)**:
   - **Canine `UniProtKB:A0A8I3S411` (`PTN002145718`, `ENSCAFG00845019515.1`, 58 aa, live)**: Unlike the intact canonical dog subunit k `UniProtKB:A0A8I3PX70` (`PTN008660573`, 58 aa, `KD18 = 1.733`, `ATYGGIALMILYFKLRS`), `A0A8I3S411` substitutes a positively charged **`Lys41` (`K41`)** directly into the center of the hydrophobic Fo transmembrane helix (`ATYGGIALKILYFKLRS`, aligned to human `Ile41`; `tm_core_charged_count = 1`), lowering `nt65_kd18_score` from `1.733` to `1.411` and introducing an uncompensated positive charge at the lipid bilayer midpoint.
   - **Canine `UniProtKB:A0A8I3N4Z7` (`PTN008660572`, `ENSCAFG00845007889.1`, 57 aa, live)**: Carries a non-conservative **`Tyr35 -> Arg35` (`R35`)** basic substitution at the conserved aromatic TM-entry site (`GRMNCVLATRGG`), a 1-residue deletion inside the transmembrane core (`tm_core_span_aa = 12`, `nt65_kd18_score = 1.389`), and replacement of the conserved IMS basic stop-transfer `Arg48` with `Gly47` (`S48` shift).
   - **Retired feline Ensembl retrocopies `A0A337SJG4` (`PTN008021774`, 90 aa, deleted in live UniProtKB) and `A0A337SAY6` (`PTN008021772`, 68 aa, deleted in live UniProtKB)**: Both replace the conserved small helix-packing residue `Gly36` with bulky basic `Arg` (`R58` in `A0A337SJG4` alongside `Arg27 -> Ile49`; `R36` in `A0A337SAY6`).
2. **Divergent vertebrate paralogs (`DIVERGENT_PARALOG`, 2 leaves)**:
   - **Medaka `UniProtKB:A0A3B3I6H2` (`PTN008021778`, `ENSORLG00000028498.1`, 58 aa, live)**: Whereas paralogous medaka `UniProtKB:A0A3B3HJF4` (`PTN008021779`, 58 aa, `ATYASIAAIVLFFKLKPKKQAAVT`) is the canonical teleost subunit k, `A0A3B3I6H2` retains `Gly22-Arg23` and `Ala29-Thr30-Tyr31-Gly32` (`nt65_kd18_score = 1.883`) but diverges across the C-terminal half of the TM helix and IMS exit (`ATYGMLVIAAAAYAMSRRSREDKQMP`, replacing aromatic `Tyr44`/`Phe45` with `Ala40`/`Met42`).
   - **Retired feline model `A0A337SP39` (`PTN008021775`, 58 aa, deleted in live UniProtKB)**: Substitutes the invariant basic N-cap `Arg27` to `Gly27` (`GGMNSILATYGG`).
3. **Dipteran germline paralog triplication (`PTN002145741`) and C-terminally extended `CG15459` (`CTERM_EXTENDED_PARALOG`, 1 leaf)**:
   - At *Drosophila* duplication node `PTN002145741`, somatic X-linked `Neb-cGP` (`UniProtKB:Q9W2U8`, `PTN002145744`, 48 aa) coexists with two germline-enriched paralogs: X-chromosomal `CG15458` (`UniProtKB:Q9VR93`, `PTN002145743`, 63 aa) and `CG15459` (`UniProtKB:Q9VR92`, `PTN002145742`, 302 aa).
   - `CG15458` (`Q9VR93`, 63 aa) preserves the compact single-pass subunit-k architecture (`nt65_kd18_score = 1.328`, `Gly18-Arg19`, `Ala25-Thr26-Trp27-Ala28`, hydrophobic core `Val33`, and 5 basic residues within its 9-residue IMS stop-transfer window alongside C-terminal basic residues `Lys38/His40/Arg41/Arg42/Lys45/Arg46/Arg47/Lys50`), with conservative `Tyr35 -> Trp27` substitution.
   - `CG15459` (`Q9VR92`, 302 aa) retains an intact N-terminal subunit-k homology module across residues 1–48 (`Phe9`, `Asn10`, `Gly16-Arg17`, `Ala23-Thr24-Tyr25-Ala26`, hydrophobic TM span `20–37` with `nt65_kd18_score = 1.461` and `tm_core_charged_count = 0`, and basic stop-transfer `Lys36/Arg38/Arg39/Lys43`), but appends a **254-residue C-terminal acidic/proline-rich extension** (`has_polyproline = True`, containing an `8xPro` tract `PPPPPPPP` at residues 109–116 and `Cys`-rich repeats) whose compatibility with the sterically constrained IMS Fo dimer interface is untested.
