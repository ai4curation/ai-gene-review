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
