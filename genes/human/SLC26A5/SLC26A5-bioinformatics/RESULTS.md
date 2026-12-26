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
