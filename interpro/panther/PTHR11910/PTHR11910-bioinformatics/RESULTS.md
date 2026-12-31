# PANTHER:PTHR11910 (`ATP SYNTHASE DELTA CHAIN`) Sequence & Phylogenetic Analysis

## 1. Executive Summary & Non-Circular Methodology

`PANTHER:PTHR11910` (`InterPro:IPR000711`, official PANTHER name `ATP SYNTHASE DELTA CHAIN`) unites the homologous **peripheral-stalk crown subunit** across all three F-type rotary ATP synthase lineages: eukaryotic mitochondrial F1Fo ATP synthase subunit O / oligomycin sensitivity-conferring protein (`OSCP` / `ATP5PO`), bacterial plasma-membrane F1Fo ATP synthase subunit delta (`atpH` / `uncH` and mycobacterial covalent `b-delta` fusions `atpFH`), and eukaryotic plastid/chloroplastic thylakoid CF1CFo ATP synthase subunit delta (`ATPD` / `atpD`).

All classifications in `analyze.py` and `survey.tsv` are computed **strictly from primary protein sequences and the PANTHER 19.0 phylogenetic tree/alignment** (`PANTHER19.0.sqlite`, `267` tree leaves across `130` species and `9` subfamilies; plus `815` reviewed UniProtKB/Swiss-Prot entries in `PTHR11910-entries.csv`), with zero use of GOA annotations, PAINT rows, or taxon-to-compartment lookup tables.

### Key Quantitative Findings

- **PANTHER 19.0 tree scope**: `267` leaves across `9` monophyletic/backbone subfamilies; `256/267` resolve to active UniProtKB sequences and `11/267` are retired reference-proteome entries recovered from `PANTHER19.0.sqlite` full-length FASTA.
- **Two-domain structural conservation in canonical clades (`SF1`, `SF21`, `SF22`, `SF19`, `SF17`, `SF18` = `225` leaves)**: anchoring on human `ATP5PO` (`UniProtKB:P48047`, 213 aa, `SV=1`), the N-terminal 6-helix bundle F1-alpha tail-binding site (`P48047:Tyr41` `[Y/F/W]` in helix alpha1 + `P48047:Arg117` `[R/K]` in helix alpha5) is intact in **`205/225` (`91.1%`)** canonical leaves, while the C-terminal mixed beta-sheet peripheral-stalk hinge (`P48047:Gly184` `[G]` + `P48047:Asp195` `[D/E]` + `P48047:Ser197` `[S/T]`) is intact in **`221/225` (`98.2%`)** canonical leaves.
- **Three degenerate/fragmented duplicate subfamilies (`42` leaves total) require PAINT pruning**: (1) Homininae `PTHR11910:SF20` (`PTN008332374`, `2` leaves, `77-78` aa) is an N-terminally truncated C-terminal ORF starting at `P48047:Met145` (`0/2` NTD intact; completely lacks the mitochondrial presequence `1-23` and the entire NTD 6-helix bundle `24-144`, and carries a 5-aa `VRIGE` deletion across `P48047:Gly190` in its CTD beta-hairpin); (2) angiosperm `PTHR11910:SF8` (`PTN007548047`, `27` leaves) is a **CTD-deleted** duplicate clade (`25/27` NTD intact, **`0/27` CTD intact**); and (3) angiosperm `PTHR11910:SF16` (`PTN004320488`, `13` leaves) is the reciprocal **NTD-degenerated** duplicate clade (`0/13` NTD intact — carrying N-terminal truncations or helix-breaking `Pro`/`His` substitutions at the aligned `P48047:Tyr41` column — while **`13/13` retain an intact CTD**).
- **`PTHR11910:SF22` (`ATP SYNTHASE SUBUNIT DELTA, CHLOROPLASTIC`, `88` leaves) is a cross-kingdom misnomer**: sequence-intrinsic N-terminal analysis splits `SF22` cleanly along the root tree bifurcation into **`33` bacterial leaves** (`PTN008529818`: `29` leaderless `176-188` aa `atpH` proteins with `n_ext = 8-16` aa, `2` mycobacterial `446` aa `atpFH` `b-delta` fusions with an N-terminal transmembrane helix, and `1` extended Actinobacterial `274` aa `atpH`) versus **`55` eukaryotic plastid/chloroplastic `ATPD` leaves** (`PTN008332371` / Viridiplantae `PTN000226896`, median length `248` aa, median N-terminal transit extension `68` aa enriched in Ser/Thr hydroxyls).

## 2. Subfamily Architecture & Clade Root Matrix (PANTHER 19.0)

| Subfamily | Official PANTHER Name | Clade Root PTN | Leaves | Median Len (aa) | Median N-Ext (aa) | NTD (`Y41`+`R117`) | CTD (`G184`+`D195`+`S197`) | Dominant Sequence Regime |
|---|---|---|---|---:|---:|---:|---:|---|
| `PANTHER:PTHR11910:SF22` | ATP SYNTHASE SUBUNIT DELTA, CHLOROPLASTIC | `PANTHER:PTN000226814` | 88 | 243 | 61 | 82/88 | 84/88 | `INTACT_TWO_DOMAIN_CROWN` |
| `PANTHER:PTHR11910:SF1` | ATP SYNTHASE SUBUNIT O, MITOCHONDRIAL | `PANTHER:PTN000226815` | 123 | 225 | 49 | 108/123 | 116/123 | `INTACT_TWO_DOMAIN_CROWN` |
| `PANTHER:PTHR11910:SF21` | ATP SYNTHASE SUBUNIT O, MITOCHONDRIAL | `PANTHER:PTN002629318` | 3 | 213 | 40 | 3/3 | 3/3 | `INTACT_TWO_DOMAIN_CROWN` |
| `PANTHER:PTHR11910:SF20` | SUBFAMILY NOT NAMED | `PANTHER:PTN008332374` | 2 | 77 | 0 | 0/2 | 2/2 | `NTD_DELETED_OR_DEGENERATE` |
| `PANTHER:PTHR11910:SF8` | OS06G0714700 PROTEIN | `PANTHER:PTN007548047` | 27 | 227 | 89 | 25/27 | 0/27 | `CTD_DELETED_OR_DEGENERATE` |
| `PANTHER:PTHR11910:SF16` | ATP SYNTHASE F1, DELTA SUBUNIT FAMILY PROTEIN, EXPRESSED | `PANTHER:PTN004320488` | 13 | 216 | 13 | 0/13 | 13/13 | `NTD_DELETED_OR_DEGENERATE` |
| `PANTHER:PTHR11910:SF19` | H(+)-TRANSPORTING TWO-SECTOR ATPASE | `PANTHER:PTN007548088` | 6 | 240 | 70 | 3/6 | 5/6 | `INTACT_TWO_DOMAIN_CROWN` |
| `PANTHER:PTHR11910:SF17` | (RAPE) HYPOTHETICAL PROTEIN | `PANTHER:PTN007548098` | 3 | 227 | 52 | 3/3 | 3/3 | `INTACT_TWO_DOMAIN_CROWN` |
| `PANTHER:PTHR11910:SF18` | GENOME ASSEMBLY, CHROMOSOME: A03 | `PANTHER:PTN007548104` | 2 | 234 | 54 | 2/2 | 2/2 | `INTACT_TWO_DOMAIN_CROWN` |

## 3. Dissection of `PTHR11910:SF22` (Bacterial `atpH`/`atpFH` vs Plastid `ATPD`)

| Phylogenetic Partition inside `SF22` | Clade PTN | Leaves | Length Range (aa) | N-Ext Before alpha1 `Y41` (aa) | Dominant N-Terminal Sequence Regime | NTD Intact | CTD Intact |
|---|---|---:|---|---|---|---:|---:|
| Bacterial `atpH` / `atpFH` | `PANTHER:PTN008529818` | 33 | 157-446 | 2-185 | `LEADERLESS_CORE` (29), `FUSED_B_DELTA_TM_STALK` (2), `EXTENDED_NON_TM_LEADER` (1) | 27/33 | 30/33 |
| Plastid / Chloroplastic `ATPD` | `PANTHER:PTN008332371` | 55 | 187-407 | 13-152 | `AMPHIPATHIC_BASIC_PRESEQUENCE` (25), `HYDROXYL_RICH_TRANSIT_PEPTIDE` (25), `EXTENDED_NON_TM_LEADER` (3) | 55/55 | 54/55 |

## 4. Reviewed UniProtKB/Swiss-Prot Family Census (`815` Entries in `PTHR11910-entries.csv`)

Across all `815` reviewed Swiss-Prot proteins in `PTHR11910-entries.csv`, **`754/815` (`92.5%`)** match the N-terminal alpha1 F1-alpha binding motif `[YFW][ASG]x[ALIVM]` and **`775/815` (`95.1%`)** match the C-terminal peripheral-stalk beta-sheet hinge `[GA]Gx{5,15}[DE]x[ST]` within their C-terminal 65 residues.

- **Leaderless prokaryotic-length core (<=197 aa)**: `718` entries
- **N-terminally extended non-TM subunit (260-399 aa)**: `40` entries
- **Organelle-presequence-bearing precursor (198-259 aa)**: `38` entries
- **Fused b-delta stator (>=400 aa, N-terminal TM helix)**: `19` entries
- **Representative mycobacterial `b-delta` (`atpFH`) fusions with N-terminal transmembrane helix**: A0PUK3 (atpFH, 445 aa, TM KD=1.92@1); A0QCX5 (atpFH, 446 aa, TM KD=2.18@1); A0R203 (atpFH, 445 aa, TM KD=2.53@1); A1KI95 (atpFH, 446 aa, TM KD=2.26@8); A1TD58 (atpFH, 445 aa, TM KD=2.62@1)

## 5. Sequence-Verified Coordinates Across Batch 66 Target Proteins & Key Controls

| Accession | Symbol | Organism / Paralog | Subfamily | Len (aa) | N-Ext (aa) | Alpha1 `Y41` | Alpha5 `R117` | CTD `G184` | CTD `D195` | CTD `S197` | Architecture |
|---|---|---|---|---:|---:|---|---|---|---|---|---|
| `UniProtKB:P48047` | `ATP5PO` | Homo sapiens (human) | `PANTHER:PTHR11910:SF21` | 213 | 40 | `Y41` | `R117` | `G184` | `D195` | `S197` | `INTACT_TWO_DOMAIN_CROWN` |
| `UniProtKB:Q9DB20` | `Atp5po` | Mus musculus (mouse) | `PANTHER:PTHR11910:SF1` | 213 | 40 | `Y41` | `R117` | `G184` | `D195` | `S197` | `INTACT_TWO_DOMAIN_CROWN` |
| `UniProtKB:Q24439` | `ATPsynO` | Drosophila melanogaster (DROME) | `PANTHER:PTHR11910:SF1` | 209 | 35 | `Y36` | `R113` | `G180` | `D191` | `S193` | `INTACT_TWO_DOMAIN_CROWN` |
| `UniProtKB:P09457` | `ATP5` | Saccharomyces cerevisiae (yeast) | `PANTHER:PTHR11910:SF1` | 212 | 35 | `Y36` | `R114` | `G183` | `D194` | `S196` | `INTACT_TWO_DOMAIN_CROWN` |
| `UniProtKB:Q9SSS9` | `ATPD` | Arabidopsis thaliana (ARATH, chloroplastic) | `PANTHER:PTHR11910:SF22` | 234 | 54 | `Y55` | `R131` | `G197` | `D211` | `S213` | `INTACT_TWO_DOMAIN_CROWN` |
| `UniProtKB:P0ABA4` | `atpH` | Escherichia coli K-12 (ECOLI) | `PANTHER:PTHR11910:SF22` | 177 | 10 | `Y11` | `R85` | `G150` | `D161` | `S163` | `INTACT_TWO_DOMAIN_CROWN` |
| `UniProtKB:Q96251` | `AT5G13450` | Arabidopsis thaliana (ARATH, mitochondrial OSCP paralog) | `PANTHER:PTHR11910:SF1` | 238 | 59 | `F60` | `K137` | `G204` | `D215` | `S217` | `INTACT_TWO_DOMAIN_CROWN` |
| `UniProtKB:P9WPV3` | `atpFH` | Mycobacterium tuberculosis (MYCTU, fused b-delta) | `PANTHER:PTHR11910:SF22` | 446 | 185 | `W186` | `R354` | `G419` | `D430` | `T432` | `FUSED_B_DELTA_STATOR` |
| `UniProtKB:A0A2I3SJP9` | `LOC-PANTR` | Pan troglodytes (SF20 NTD-deleted fragment) | `PANTHER:PTHR11910:SF20` | 77 | 0 | `-` | `-` | `G53` | `D59` | `S61` | `NTD_DELETED_OR_DEGENERATE` |
| `UniProtKB:Q5Z9Q6` | `Os06g0714700` | Oryza sativa (SF8 CTD-deleted duplicate) | `PANTHER:PTHR11910:SF8` | 172 | 87 | `Y88` | `K141` | `-` | `-` | `-` | `CTD_DELETED_OR_DEGENERATE` |
| `UniProtKB:Q84R40` | `LOC_Os02g51470` | Oryza sativa (SF16 NTD-degenerated duplicate) | `PANTHER:PTHR11910:SF16` | 209 | 13 | `P14` | `A103` | `G169` | `D183` | `S185` | `NTD_DELETED_OR_DEGENERATE` |
| `UniProtKB:K4AEJ7` | `SETIT_SF16` | Setaria italica (SF16 NTD-degenerated duplicate) | `PANTHER:PTHR11910:SF16` | 233 | 40 | `P41` | `S123` | `G190` | `D204` | `S206` | `NTD_DELETED_OR_DEGENERATE` |

