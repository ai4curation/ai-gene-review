<!--
This folder holds two independent analyses of human prestin, written in different
curation passes and kept side by side because they answer different questions:

1. the residue-level feature map (build_feature_map.py), which places variants and
   literature positions on the sequence and the human cryo-EM entries;
2. the motor-versus-transport comparison (scripts/, results/), which asks what in the
   structure distinguishes the mammalian motor from its transporting relatives.

Both sections below are reproduced verbatim from their own passes; reviews in this
repository quote sentences from each, so neither body is edited here.
-->

# SLC26A5 (prestin, P58743) feature map

Residue-level map of the canonical human prestin sequence, built so that variants can be
placed on it. Everything here is produced by `build_feature_map.py`; nothing is typed in
by hand. Run date of the committed outputs: 2026-12-25.

```
uv run build_feature_map.py
```

Inputs, all fetched or read at run time:

- `../SLC26A5-uniprot.txt` (sequence, topology, domain, site, glycosylation, isoform and mutagenesis features);
- RCSB mmCIF files for 7LGU, 7LGW, 7LH2 and 7LH3 (the four human prestin cryo-EM entries, PMID:34390643);
- AlphaFold DB model AF-P58743-F1 (per-residue pLDDT);
- UniProt FASTA for nine human SLC26 paralogs and five prestin orthologs.

Outputs:

- `feature_map.yaml`: the structured map (UniProt features, per-entry modelled ranges, ligand contacts, dimer interface, structural neighbours of literature positions, AlphaFold confidence bands, comparator table);
- `per_residue_features.tsv`: one row per residue (region, topology, modelled in 7LGU, dimer interface, anion site, pLDDT);
- `results.txt`: the same content as plain text.

Downloads go to `data/`, which is git-ignored.

## Methods

- Ligand contacts: protein residues with a heavy atom within 4.5 A of any atom of the ligand, over all copies in the entry.
- Dimer interface: residues of chain A with a heavy atom within 4.0 A of chain B.
- Numbering check: every modelled residue of every chain is compared with the UniProt residue at the same number. All four entries match P58743 at every modelled position, so PDB author numbering equals UniProt numbering.
- Comparators: pairwise global alignment (BLOSUM62, gap open -10, extend -0.5, free end gaps) of each comparator to prestin; the residue aligned to each anion-site position is reported.

## Results

### Topology

The UniProt record gives a cytoplasmic N-terminus (1-75), a transmembrane domain of 14 transmembrane helices plus one intramembrane segment (76-504), and a cytoplasmic C-terminal region (505-744) containing the STAS domain (PROSITE 525-713). There is no signal peptide feature. N-glycosylation sites are annotated at N163 and N166 in the extracellular TM3-TM4 loop, inside the 158-168 motif that UniProt marks as involved in motor function.

### Experimental coverage

All four cryo-EM entries are homodimers (chains A and B) and model the same residues: 13-580 and 614-725 (680 of 744). Residues 1-12, 581-613 and 726-744 are not modelled in any entry. The gap 581-613 is the middle of the STAS intervening sequence (variable loop).

| Entry | Resolution (A) | Condition | Anion-site ligand |
|---|---|---|---|
| 7LGU | 2.3 | NaCl, detergent | chloride |
| 7LGW | 2.7 | NaCl, nanodisc | chloride |
| 7LH2 | 3.43 | salicylate + sulfate | salicylate |
| 7LH3 | 4.3 | sulfate | none modelled |

### Anion-binding site

Residues within 4.5 A of chloride in 7LGU: Q97, F137, V221, S396, L397, S398, L448 (7LGW adds F101). Residues within 4.5 A of salicylate in 7LH2: Q97, F101, F137, A138, V139, T214, A217, A218, V221, S396, L397, S398, R399, L448, M451. The union of the two sets is the anion-site column of the per-residue table. R399 contacts salicylate but lies beyond 4.5 A of chloride in both chloride-bound entries.

### Dimer interface

In 7LGU, 68 residues of chain A lie within 4.0 A of chain B. They fall in the N-terminal cytoplasmic domain (13-23, 28-35), the TM4-TM5a cytoplasmic loop and start of TM5a (200-207), Q368, the cytoplasmic ends of TM12-TM14 (T464, E468, 495-504), the linker after TM14 (507-523) and the STAS domain (525-550, 647-658, 680-711, L715). The interface is nearly the same in the other three entries.

### Cholesterol

Two cholesterol molecules (component CLR) are modelled in 7LGU, 7LGW and 7LH2, contacting I240, Y486, I489, T490, I493, I494 and L497, that is the intramembrane segment 5b and TM14, between the two transmembrane domains.

### Positions discussed in the literature

For eleven positions at which disease-associated or engineered changes have been reported (taken from the literature as inputs: W70, A100, P119, R130, R150, S396, S398, R399, S441, V499, Y501), `feature_map.yaml` lists the residues with a heavy atom within 4.0 A in 7LGU, excluding the two sequence neighbours, and the distance from the alpha carbon to the nearest chloride. Findings:

- R130 (TM2-TM3 cytoplasmic loop) is 17.4 A from the chloride and contacts Y367, K409, T410 and Q411, that is the cytoplasmic ends of TM8 and of the TM10-TM11 turn.
- S441 (TM12) is 11.6 A from the chloride and packs against M225 and L229 of TM5a.
- R150 (TM3, extracellular end) is 24.6 A from the chloride and lies 3.0 A from D342 and L338 of TM8.
- A100 (TM1) and P119 (TM2) are buried in helix packing, 11.0 A and 16.3 A from the chloride; neither contacts the other protomer or a ligand.
- W70 (N-terminal cytoplasmic domain, just before TM1) contacts C124 and T410.
- S396 and S398 are within 3.7 A of the chloride; R399 is 6.4 A away by alpha carbon and contacts Q94, Q97, S133, I134 and S396.
- V499 (TM14) contacts I500 and Y545 of the other protomer; Y501 faces lipid density.

### AlphaFold

AF-P58743-F1 (model version 6) covers 1-744 with mean pLDDT 83.7. 409 residues are at pLDDT >= 90 and 219 at 70-90. The 59 residues below 50 are 1-3, 8, 588-624 and 727-744, which coincide with the segments missing from the cryo-EM models.

### Comparators at the anion site

The 15 site residues are identical in mouse, rat, gerbil and dolphin prestin. Zebrafish prestin, an anion exchanger, differs at 2 of 15 positions (Y for F101, M for L397). SLC26A6 differs at 2 (Y for F101, M for L397), SLC26A3 at 3 (P for A138, I for V139, A for S396) and SLC26A4 at 3 (Y for F101, P for A138, A for S396). R399 is arginine in every prestin and in SLC26A3, A4, A6, A7, A8 and A11, lysine in SLC26A1 and A2, and valine in SLC26A9. The anion site of human prestin is therefore that of the exchangers; residues that distinguish the motor from the transporters are not in the first shell of the bound anion.

## Limits

- Interface and contact lists depend on the distance cut-offs and on the modelled side-chain positions; at 3.4-4.3 A resolution (7LH2, 7LH3) they are less reliable than in 7LGU.
- Lipid-like components (D10, D12, OCT, HEX, HP6, C14) are acyl-chain fragments built into lipid density; their contact lists in `feature_map.yaml` mark lipid-facing surface, not specific binding sites.
- Pairwise alignments can misplace residues in loop regions; the site positions lie in conserved helices (TM1, TM3, TM5a, TM10, TM12) where the alignments are ungapped.
- No pathogenicity prediction is made here.

---

# Structure and sequence clues to motor versus transport function in prestin (SLC26A5)

Question: does the structure of prestin explain why the mammalian protein is a voltage-driven motor
while its fish and bird orthologs, and its SLC26 paralogs, move anions?

All positions are in human prestin numbering (UniProtKB:P58743, sequence version 1).

## How to reproduce

```
uv sync
uv run python scripts/fetch_data.py              # sequences (UniProt) and structures (PDB) into data/
uv run python scripts/sequence_determinants.py   # results/sequence_determinants.txt, results/panel_tree.nwk
uv run python scripts/structure_geometry.py      # results/structure_geometry.txt
uv run python scripts/area_pairs.py              # results/area_pairs.txt
uv run python scripts/a7_placement.py            # results/a7_placement.txt
```

Data were fetched on 2026-12-25. `data/` is git-ignored; UniProt ortholog counts will drift over time.

## 1. The anion site is the same in motor and transporter prestins

Residues within 5 A of the central chloride or salicylate in human and dolphin prestin structures include
Q97, F101, F137, S396, L397 and S398, with R399 in reach of salicylate. Q97, F137, S396, S398 and R399 are
the same residue in every therian prestin and every non-mammalian prestin where the position is covered
(108 therian and 87 non-mammalian sequences; one therian sequence each differs at S396, S398 and R399).
Binding an anion at this site is therefore a feature the motor inherited from a transporter, and it does
not distinguish the two functions. R399 is replaced by valine only in SLC26A9 among the human paralogs.

## 2. A few positions separate the two groups completely

110 positions are fixed in therian prestin (at least 95%) and nearly absent from sauropsid, amphibian and
teleost prestin (at most 5%); 51 of them lie in annotated transmembrane helices. Three stand out because
they line or adjoin the anion site:

| Position | Therian prestin | Non-mammalian prestin | Where |
|---|---|---|---|
| P136 | P in 108 of 108 | T in 87 of 87 | start of TM3, facing the anion site |
| F101 | F in 107 of 107 | Y in 87 of 87 | TM1, contacts the anion |
| L93 | L in 100% | M 71%, V 29% | TM1 |

These come from a blind scan, and published experiments point to the same residues: P136 destabilises the
TM3 end of the anion site (PMID:38054956), and changing L93, F101 and P136 together to the non-mammalian
residues abolished the motor signature (reported in PMID:41944581, citing PMID:21701557).

Caution: the scan contrasts two clades, so it cannot by itself tell functional changes from neutral
differences between mammals and other vertebrates. P136 is also not sufficient for motor function:
SLC26A3, SLC26A4 and SLC26A11 are transporters and have proline there.

## 3. Prestin expands on one side of the membrane; a transporter trades one side for the other

Footprint of the transmembrane dimer, computed from backbone and CB atoms of residues present in both
structures of each pair (change in nm2, probe radius 1.9 A):

| Transition | Extracellular side | Middle | Cytoplasmic side |
|---|---|---|---|
| Dolphin prestin, Sensor Up to Intermediate | +0.9 (+2%) | +1.7 (+6%) | +2.5 (+8%) |
| Dolphin prestin, Sensor Up to Sensor Down I | -0.2 (-1%) | +3.2 (+11%) | +2.3 (+7%) |
| Dolphin prestin, Sensor Up to Sensor Down II | +0.4 (+1%) | +3.3 (+11%) | +2.3 (+7%) |
| Human prestin, chloride to salicylate | -0.1 (0%) | +1.4 (+5%) | +2.3 (+7%) |
| Human prestin, chloride to sulfate | +0.2 (0%) | +1.8 (+6%) | +2.2 (+7%) |
| Mouse pendrin, inward to outward | +4.4 (+13%) | +1.2 (+4%) | -2.9 (-8%) |
| Control: human prestin, detergent to nanodisc | -0.3 (-1%) | -0.1 (0%) | -0.2 (-1%) |
| Control: SLC26A3, chloride to oxalate | -0.5 (-1%) | 0.0 (0%) | +0.1 (0%) |

Prestin gains area in the middle and cytoplasmic half of the membrane with little change outside. Pendrin
gains outside and loses inside, so most of its change cancels. The core domain of prestin moves by 1 A or
less along the membrane normal between its states, against about 3 A between the inward and outward states of
pendrin. The controls set the noise at about 0.5 nm2.

The direction agrees with simulations that place prestin's expansion at the inner leaflet (PMID:42327119).

Limits: the dolphin Sensor Down I and II models are at 4.2 and 6.7 A resolution, so their exact areas are
uncertain; the better resolved human pair (2.3 and 3.43 A) gives the same direction with a smaller middle
component. An uncontrolled first pass, using all modelled atoms, also showed expansion on the extracellular
side. That disappeared when both members of a pair were restricted to the same atoms, so it was an artefact
of side chains missing from the low-resolution models. No zebrafish or other non-mammalian prestin dimer
structure was in the PDB on 2026-12-25, so pendrin stands in for the transporter.

## 4. A single static structure would not reveal the motor

Compact prestin and the paralogs share the fold, the domain-swapped dimer and the TM14 contact (V499 CA-CA
8.3 to 9.8 A in prestin, 8.4 to 12.1 A in the paralogs), and their footprints overlap. The function shows in
the way the protein moves and in a few residues at the anion site, not in the architecture.

## 5. SLC26A7 does not belong inside the prestin clade

PANTHER 19.0 node PTN002624492 joins tetrapod prestin to SLC26A7 and leaves teleost prestin outside. With 10
tetrapod prestins, 5 teleost prestins and 6 SLC26A7 sequences, that grouping scores 76.9 log-likelihood units
worse than the maximum-likelihood topology (LG+F+G4, branch lengths optimised on both). Teleost prestin is
55.2% identical to tetrapod prestin; SLC26A7 is 30.1% identical. All prestins form one clade with full
support, and SLC26A6 is its sister. No formal topology test was run beyond this likelihood difference.
