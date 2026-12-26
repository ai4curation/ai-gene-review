# SLC16A12 (MCT12, UniProtKB:Q6ZSM3) feature map

Reproduce with `uv run feature_map.py` in this folder (dependencies are declared inline in the
script; raw downloads are cached in the git-ignored `data/`). Run of 2026-12-25 against UniProt
entry version 157 (sequence version 3, 516 aa), AlphaFold DB model AF-Q6ZSM3-F1 v6, InterPro and
PDBe SIFTS as served that day, and PDB 6LZ0. The full log of that run is `results.txt`.

Files for placing variants:

- `feature_map.yaml`: segments (TM helices and loops with side and mean pLDDT), domain signatures,
  UniProt variant and mutagenesis sites, numbering table, AlphaFold and experimental-structure
  coverage, and the mapping from the paralog MCT1.
- `per_residue.tsv`: one row per canonical residue with the Met-31 numbering, segment, side,
  pLDDT, the aligned MCT1 residue and site notes (generated table).

## Findings

### 1. No experimental structure; AlphaFold covers the full length

PDBe SIFTS has no entry for Q6ZSM3 (the API answers 404, its "no data" reply) and the UniProt
record carries no PDB cross-reference. The AlphaFold DB model covers residues 1-516 with mean
pLDDT 80.3; the twelve transmembrane helices average 92.5. Three regions are low confidence and
should not be used for structural arguments: the N-terminal tail (1-50, mean 60.9), the
cytoplasmic TM6-TM7 linker (228-282, mean 52.0; pLDDT below 50 across 230-255) and the
C-terminal tail (461-516, mean 54.5; below 50 across 481-516).

### 2. Topology

UniProt annotates 12 helical segments (51-73, 88-108, 116-136, 145-165, 178-198, 207-227,
283-303, 319-339, 350-370, 377-397, 410-430, 440-460) by sequence prediction (ECO:0000255),
both termini cytoplasmic, and no signal or transit peptide. Loop sides in the feature map are
inferred by alternation from the cytoplasmic N-terminus. Helix ends are predictions: residues
within a few positions of a boundary (for example W47 and G205 below) may be in the helix.

Domain signatures: MFS profile PS50850 47-465, Pfam PF07690 (MFS_1) 56-356, CDD cd17424
"Monocarboxylate transporter 12" 48-461, CATH-Gene3D 1.20.1250.20 twice (45-235 and 280-470,
the two six-helix MFS bundles), PANTHER PTHR11360 43-464.

### 3. Residue numbering in the literature is paper-specific

UniProt's canonical sequence starts at Met-1 and carries the caution "It is uncertain whether
Met-1 or Met-31 is the initiator". The script checks each residue named in the papers against
the sequence at every in-frame start methionine in the first 60 residues (Met-1, Met-31, Met-50):

| Paper | Residues as reported | Start that fits | Canonical residues |
|---|---|---|---|
| PMID:18304496 | Q215 (p.Q215X) | Met-31 or Met-50 (one residue cannot decide) | Q245 if Met-31 |
| PMID:23578822 | G407 (p.G407S) | Met-31 only | G437 |
| PMID:32249133 | R37, D65, D299 | Met-31 only | R67, D95, D329 |
| PMID:29088427 | I60, F76, T136, S158, G205, P395, S406, S453 and synonymous A53, T87, I178, A410 | Met-1 (11 of 12 fit Met-1 only; I60 fits both) | same numbers |

So the 2008-2013 papers and the 2020 mutagenesis paper number a 486-residue protein that starts
at Met-31 (canonical = reported + 30), and UniProt's VAR_080957 (245-516 missing) and VAR_071890
(G437S) are those variants in canonical numbering, while the 2017 variant screen uses
the 516-residue numbering: all twelve of its residues match the canonical sequence and eleven do not fit
the Met-31 frame, although its Methods describe the reference clone as a 486-amino-acid protein. p.Q215X is assigned to canonical Q245 on the strength of UniProt's
curated variant and the other papers from the same group, not on the single-residue check.

### 4. Mapping from MCT1 and its cryo-EM structure with basigin (6LZ0)

MCT12 and MCT1 (P53985) align with 30.4% identity over 481 columns, and all 12 predicted helices
co-align with the corresponding MCT1 helices (16-22 residues each), so helix-level equivalence is
reliable; single-residue equivalences are approximate.

**Basigin interface.** In 6LZ0 (author numbering equals UniProt numbering for MCT1, checked over
375 modelled residues), 18 MCT1 residues lie within 4.5 Å of basigin (chain B, P35613). Fourteen
are identical at the aligned MCT12 position, including MCT1 N187 = MCT12 N216, a position where
UniProt records that an MCT1 substitution decreases the interaction with basigin isoform 2. The
aligned MCT12 residues are W47, I130, E199, Q200, F201, S202, G205, L208, I209, G212, F213, L215,
N216, C218, V219, A222, L223 and R225: TM6 and the end of the TM5-TM6 loop, plus one residue each
before TM1 and in TM3. This is a prediction by homology that MCT12 binds basigin through TM6 as
MCT1 does; it is consistent with the reported dependence of MCT12 surface delivery on CD147 but
is not evidence of a direct contact in MCT12. Canonical G205 (p.Gly205Val in PMID:29088427,
reported as failing to reach the oocyte membrane) aligns with MCT1 G176 in that interface.

**Substrate site.** Seven MCT1 residues lie within 4.5 Å of the bound ligand (HETATM `2OP`, the
lactate in this entry). Only one is identical in MCT12 (S154 = S183). MCT1 K38 aligns with
MCT12 R67 and MCT1 D309 with MCT12 D329, the two positions at which alanine substitution
abolishes or reduces creatine efflux (PMID:32249133, reported as Arg37 and Asp299). MCT1 R313,
the arginine that with D309 forms the lactate and proton site of MCT1-4, aligns with N333 in
MCT12; MCT1 F367 aligns with MCT12 D387, whose alanine substitution leaves creatine efflux
unchanged.

**Family comparison at the three UniProt-annotated MCT1 lactate-site positions** (each member
aligned pairwise to MCT1):

| Member | K38 | D309 | R313 |
|---|---|---|---|
| SLC16A1, SLC16A7, SLC16A8, SLC16A3 (MCT1-4, lactate:H+ symport) | K | D | R |
| SLC16A11, SLC16A13 | R | D | R |
| SLC16A12 (MCT12, creatine) | R67 | D329 | N333 |
| SLC16A9 (MCT9, creatine/carnitine) | L31 | T353 | K357 |
| SLC16A2, SLC16A10 (thyroid hormone, aromatic amino acids) | N | S | R |
| SLC16A4 | K | E | Q |
| SLC16A5 | T | N | R |
| SLC16A6 | K | E | R |
| SLC16A14 | M | H | K |

MCT12 keeps the basic TM1 residue and the TM8 aspartate of the proton-coupled lactate carriers but
has lost the TM8 arginine. That fits, and does not by itself prove, transport of a zwitterionic
substrate without proton coupling. The two creatine carriers of the family, MCT12 and MCT9, do
not share a residue pattern at these positions.

## Limits

- No transport, binding or interaction was measured here. The basigin interface and the substrate
  site are transferred from MCT1 by a pairwise alignment at about 30% identity.
- TM boundaries and loop sides are sequence predictions, not experimental topology.
- The Met-1 versus Met-31 initiator question is not resolved by this analysis.
