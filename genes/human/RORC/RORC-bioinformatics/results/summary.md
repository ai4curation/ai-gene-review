UniProtKB:P51449 entry version 224, sequence version 2, 518 aa. Isoform 2 (RORgammaT) numbering = canonical - 21.

| Feature | Canonical range | Source |
|---|---|---|
| Domain: NR LBD | 269-508 | UniProt ECO:0000255|PROSITE-ProRule:PRU01189 |
| DNA binding: Nuclear receptor | 31-96 | UniProt ECO:0000255|PROSITE-ProRule:PRU00407 |
| Zinc finger: NR C4-type | 31-51 | UniProt ECO:0000255|PROSITE-ProRule:PRU00407 |
| Zinc finger: NR C4-type | 67-91 | UniProt ECO:0000255|PROSITE-ProRule:PRU00407 |
| Region: Modulating | 1-30 | UniProt ECO:0000255 |
| Region: Disordered | 105-183 | UniProt ECO:0000256|SAM:MobiDB-lite |
| Region: Disordered | 238-258 | UniProt ECO:0000256|SAM:MobiDB-lite |
| Motif: AF-2 | 501-506 | UniProt no evidence tag |
| Cys in C4 zinc finger 31-51 | C31, C34, C48, C51 | sequence |
| Cys in C4 zinc finger 67-91 | C67, C73, C83, C86, C91 | sequence |

Experimental structures: 162 PDB entries (X-ray); constructs cover [[259, 518]] = 50% of the sequence; no experimental structure for [[1, 258]].

AlphaFold AF-P51449-F1-model_v6.pdb: mean pLDDT 74.2.

| pLDDT band | n | ranges |
|---|---|---|
| very_high_ge90 | 286 | [[30, 39], [42, 43], [45, 58], [65, 65], [67, 70], [72, 94], [96, 96], [268, 285], [290, 468], [470, 492], [496, 506]] |
| confident_70_90 | 52 | [[26, 29], [40, 41], [44, 44], [59, 60], [64, 64], [66, 66], [71, 71], [95, 95], [97, 101], [107, 128], [265, 267], [286, 289], [469, 469], [493, 495], [507, 507]] |
| low_50_70 | 35 | [[3, 16], [18, 25], [61, 63], [102, 106], [129, 130], [263, 264], [508, 508]] |
| very_low_lt50 | 145 | [[1, 2], [17, 17], [131, 262], [509, 518]] |

Contacts within 4.0 A (chain A):

- 3L0L (LBD + 25-hydroxycholesterol (agonist) + NCOA2/SRC2 LXXLL peptide); residues 261-507 observed; numbering check 247/247
  - ligand HC3 (29 atoms): Q286, L287, W317, C320, H323, L324, A327, V361, R364, M365, A368, F377, F388, L391, L396, I397, I400, H479
  - peptide chain C (13 residues): K336, F341, M342, Q346, Q349, I350, L353, P500, L501, K503, E504, S507
  - peptide chain E (10 residues): I492, Q495, A496
- 3B0W (LBD + digoxin (inverse agonist/antagonist)); residues 265-479 observed; numbering check 215/215
  - ligand DGX (55 atoms): Q286, L287, L292, W317, C320, A321, A327, V361, R364, M365, R367, A368, V376, F377, F378, F388, L391, C393, L396, H479

Named residues, measured against both functional surfaces in 3L0L (minimum heavy-atom distance to the 25-hydroxycholesterol agonist and to the NCOA2 coactivator peptide):

| Residue | Why | To agonist | To coactivator peptide | In a site? |
|---|---|---|---|---|
| S38L / S17L | IMD42 patient missense in the first C4 zinc finger (UniProt VARIANT) | - | - | not in the construct |
| V45F / V24F | patient missense in the DNA-binding domain | - | - | not in the construct |
| K381I / K360I | the one patient missense in the ligand-binding domain | 8.6 A | 25.6 A | neither; contacts E304 3.0 A, F300 3.6 A, N298 3.7 A, I299 4.0 A |
| A327F | UniProt mutagenesis: abolishes constitutive activity | 3.9 A | 9.6 A | ligand pocket |
| F378Q | UniProt mutagenesis: abolishes constitutive activity | 4.0 A | 20.1 A | ligand pocket |
| I397N | UniProt mutagenesis: nearly abolishes constitutive activity | 3.7 A | 21.4 A | ligand pocket |
| K336 | known coactivator-groove residue, included as a positive control | 15.9 A | 2.9 A | coactivator groove |
| L353 | known coactivator-groove residue, included as a positive control | 14.2 A | 3.7 A | coactivator groove |
| L501 | AF-2 helix residue, included as a positive control | 12.6 A | 3.7 A | coactivator groove |

Hydropathy (Kyte-Doolittle, window 19): maximum mean 1.45 at window start 350; windows at or above the 1.6 TM threshold: 0. UniProt feature types absent from the record: Active site, Binding site, Modified residue, Signal, Transit peptide, Transmembrane.

Variants and mutagenesis in the UniProt record:

- Natural variant 38: in IMD42; does not affect nuclear localization; loss of transcription regulatory region sequence-specific DNA binding; loss of transcriptional activity; dbSNP:rs774357869
- Mutagenesis 327: Completely abolishes transcriptional activity.
- Mutagenesis 378: Completely abolishes transcriptional activity.
- Mutagenesis 397: Nearly abolishes transcriptional activity.
