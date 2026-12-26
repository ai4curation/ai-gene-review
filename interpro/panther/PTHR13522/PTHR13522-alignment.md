# USB1 catalytic histidines

93 of 97 release 19.0 sequences retain histidine at both positions aligned to human H120 and H208.

The release human sequence matches Q9BQ65 sequence version 1. Human H120 and H208 map to one-based alignment columns 135 and 224. Counts include all leaves in the only subfamily, SF3. A gap is missing alignment coverage.

PTN000338266 (Unikonts): HH in 45 of 45 leaves.
PTN008347844 (SAR/HA_supergroup): HH in 48, H- in 1, -H in 1, Q- in 1, LH in 1 of 52 leaves.
- PTN009010368 LACSA A0A9R1UWF9: H-
- PTN007616445 CAPAN A0A2G2ZWK1: -H
- PTN004424081 GOSHI A0A1U8JRS2: Q-
- PTN004424095 PRUPE A0A251PK07: LH

From the repository root, run `uv run python interpro/panther/PTHR13522/check_histidines.py` with the local PANTHER 19.0 release database. The script maps the two human residues to alignment columns and prints the residue pairs for each root branch.
