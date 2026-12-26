# TNNC2 (P02585) feature map

Reproduce with `uv run python genes/human/TNNC2/TNNC2-bioinformatics/tnnc2_feature_map.py`
from the repository root (needs network access to PDBe, RCSB, AlphaFold DB and UniProt;
downloads are cached in `cache/`, which is not committed). The script writes
`feature_map.yaml`: summary blocks, a `features` list (type, start, end, source, positions)
and a `per_residue` list (position, residue, pLDDT, experimental coverage, features).

All positions are in the numbering of the UniProt canonical sequence P02585 (160 residues,
Met1 = 1; the mature protein starts at Thr2). Papers on rabbit and chicken skeletal TnC
use their own numbering; chicken TnC is two residues longer at the N-terminus.

## Domains and calcium sites

The PROSITE PS00018 scan run by the script finds four canonical 12-residue EF loops, at
28-39, 64-75, 104-115 and 140-151. They sit in the four EF-hand domains of the UniProt
record (15-50, 51-86, 91-126 and 127-160).

| Site | Loop | Loop sequence | Lobe |
|------|------|---------------|------|
| I | 28-39 | DADGGGDISVKE | N-terminal |
| II | 64-75 | DEDGSGTIDFEE | N-terminal |
| III | 104-115 | DRNADGYIDPEE | C-terminal |
| IV | 140-151 | DKNNDGRIDFDE | C-terminal |

Calcium ligands observed in the Ca2+-activated chicken fast skeletal troponin crystal
structure (PDB 1YTZ; Ca-O distance of 2.8 A or less, transferred to human numbering by a
global alignment with 145 identical residues over 160 aligned positions) are residues
28, 30, 34 and 39 (site I), 66, 68 and 75 (site II), 104, 106 and 108 (site III) and 140,
142, 144, 146 and 151 (site IV). At 3.0 A resolution the list is a lower bound: it is a
subset of the UniProt PROSITE-rule ligands (28, 30, 34, 39; 64, 66, 68, 70, 75; 104, 106,
108, 110, 115; 140, 142, 144, 146, 151). In the human NMR structure 7KAA the site II
ligands 64, 66, 68, 70 and 75 are within 2.8 A of the calcium ion.

Compared with human TNNC1 (P63316; 104 identical residues over 160 aligned positions),
loops II, III and IV are conserved and match PS00018 in both proteins. Loop I of TNNC1
(aligned sequence LGAEDGCISTKE) does not match PS00018, whereas loop I of TNNC2 does. This
is the sequence basis of the two regulatory calcium sites of fast skeletal TnC against
the single one of slow skeletal/cardiac TnC.

## Interfaces

Heavy-atom contacts of 4.0 A or less, computed by the script.

- **Troponin I, 1YTZ (chicken troponin core, by alignment):** 42 TnC residues contact TnI.
  In the C-terminal lobe (residues 96-160 and the end of the central helix, 87-94) they
  contact TnI residues 13-32, the N-terminal helix that anchors TnI, and in the central
  helix and N-terminal lobe they contact TnI residues 105-136, the inhibitory and switch
  segments. N-lobe positions in contact are 11, 15, 16, 19, 20, 26, 27, 47, 62, 80 and 83.
- **Troponin I switch segment, 7KAA (human TnC 1-88 fused to the TnI switch, NMR
  model 1):** TnC residues 10, 11, 15, 16, 19, 22, 26, 43, 47, 48, 49, 55, 61, 62, 64, 67,
  80, 83, 84 and 85.
- **Troponin T, 1YTZ:** 14 TnC residues, all in the C-terminal lobe (98, 100, 101, 104,
  107-110, 142, 144, 148-151), contact TnT residues 229-243.
- **Tirasemtiv, 7KAA (ligand W97):** TnC residues 40, 43, 49, 55, 59, 79, 80 and 83. The
  detergent Anapoe (DR6) in 1YTZ occupies the same pocket (27, 40, 44, 47, 48, 49, 59,
  80, 83).

The N-terminal lobe therefore carries the regulatory calcium sites I and II and the
hydrophobic pocket that takes the TnI switch segment (and tirasemtiv); the C-terminal lobe
carries sites III and IV and the surfaces that hold TnC in the complex through the TnI
N-terminal helix and TnT.

## Placement of the two disease residues in UniProt

- **Asp34** is loop position 7 of site I (28-39). In 1YTZ it coordinates the site I
  calcium through its backbone carbonyl oxygen (2.51 A); its side-chain carboxylate is
  4.58 A from the ion and is not a ligand. The carboxylate (OD2) is 2.58 A from the
  side-chain hydroxyl (OG1) of Thr70, which is loop position 7 of site II (64-75). So the
  Asp34 side chain links the two regulatory loops across the short sheet that pairs them;
  a substitution here does not remove a carboxylate ligand, it removes that link. The
  script reports this under `ca_ligand_atoms` and
  `backbone_only_ligands_side_chain_partners`.
- **Met79** is in the helix after loop II (D helix) and is within 4.0 A of tirasemtiv in
  7KAA. It is not itself within 4.0 A of the TnI switch segment in 7KAA or 1YTZ; it is
  flanked by the switch contact residues 80, 83, 84 and 85. It lines the calcium-opened
  pocket and the drug site, so any effect on switch binding is indirect.

## Structure coverage

- Experimental structure of the human protein itself: PDB 7KAA only (solution NMR, chain
  A, residues 1-88; 55% of the sequence). The C-terminal lobe of the human protein has no
  experimental structure; 1YTZ (chicken) covers it by homology.
- AlphaFold DB model AF-P02585-F1 (version 6) covers 1-160 with mean pLDDT 84.0.
  Residues with pLDDT below 70 are 85-93 (the central linker between the lobes), 123 and
  157-160.

## Topology

The UniProt record has no signal peptide, transit peptide or transmembrane feature. The
highest mean Kyte-Doolittle hydropathy over a 19-residue window is 0.37 (a transmembrane
helix typically scores above about 1.6). The mature N-terminus is acetylated Thr2 after
removal of Met1 (UniProt, from protein sequencing), which is not compatible with a
cleaved signal peptide. No dedicated signal-peptide or transmembrane predictor (SignalP,
DeepTMHMM, Phobius) was run; these statements rest on the hydropathy scan and the
UniProt features only.

## Limits

- Interface residues outside 1-88 are transferred from chicken TnC by alignment, not
  observed on the human protein.
- 7KAA is a TnC-TnI chimera with a designed linker; contacts within 8 residues of the
  fusion junction are ignored, and only NMR model 1 is used.
- A 4.0 A cutoff on a 3.0 A crystal structure gives approximate interface lists.
