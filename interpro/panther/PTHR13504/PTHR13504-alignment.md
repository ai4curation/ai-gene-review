# PTHR13504: Fic motif and inhibitory glutamate

The Fic-motif histidine aligned to human FICD His363 is present in 76 of 77 release 19.0 sequences. The inhibitory glutamate aligned to human FICD Glu234 is present in 70 of 77 release 19.0 sequences.

The release human sequence matches Q9BVA6 sequence version 2. Human Thr230, Glu234, Gly235 map to one-based alignment columns 166, 170, 171, and human His363, Arg371, Arg374 to columns 303, 311, 314. A gap is missing alignment coverage.

Residue aligned to human His363, by subfamily:

- SF34 (FICD): H in 37 of 37 leaves.
- SF38: H in 27 of 28 leaves; Q in PTN004423327 NEIMB Q7DD58 (motif QVFDGNKRT).
- SF33: H in 4 of 4. SF35 (SoFic): H in 4 of 4. SF39: H in 2 of 2. SF40: H in 2 of 2.

Residue aligned to human Glu234, by subfamily:

- SF34 (FICD): E in 34 of 37 leaves. Not E: PTN007615999 SELML D8SPN0 (W), PTN007616001 SELML D8RG78 (W), PTN009010214 BRAFL A0A9J7N4Y0 (Q).
- SF38: E in 26 of 28 leaves. Not E: PTN001004396 TRIAD B3RWP9 (D), PTN000337642 DICDI Q55DX8 (K).
- SF33: E in 4 of 4. SF35 (SoFic): E in 4 of 4. SF40: E in 2 of 2.
- SF39: E in 0 of 2 leaves: PTN000337662 GEOSL Q74DC5 (D), PTN009010218 COXBU B5U8Q3 (gap).

Branchiostoma floridae has three leaves in the tree: PTN009010214 A0A9J7N4Y0 (SF34, Q), PTN009010215 A0A9J7LXM3 (SF34, E) and PTN009010205 A0A9J7MP26 (SF38, E). Selaginella moellendorffii has five: D8SPN0 and D8RG78 in SF34 (both W) and D8SF41, D8SRP9 and D8SRP7 in SF38 (all E).

The motif string HPFDGNGRR (human positions 363-365, 367-371 and 374) is found in all 37 SF34 leaves and in 68 of 77 leaves overall.

From the repository root, run `uv run python interpro/panther/PTHR13504/check_fic_motifs.py` with the local PANTHER 19.0 release database. The script maps the human residues to alignment columns and prints the residues of every leaf, with counts per subfamily. Alignment columns show which residue a sequence carries at the aligned position; they do not show that the residue is positioned as in FICD.
