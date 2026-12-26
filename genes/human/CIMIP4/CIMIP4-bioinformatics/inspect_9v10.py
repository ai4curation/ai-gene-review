"""Inspect native mouse sperm PDB 9V10. Usage: python inspect_9v10.py 9v10.cif.gz"""
import gzip
import math
import sys
from collections import defaultdict
from statistics import mean

# PDB author chain, author residue number and atom name, model 1.
pairs = [
    (("Ga", "206", "O"), ("TD", "320", "NH2")),
    (("Ga", "233", "OG1"), ("TE", "47", "N")),
    (("Ga", "223", "NH1"), ("p", "424", "OE1")),
    (("Ga", "192", "NE2"), ("o", "139", "OE1")),
]
wanted = {atom for pair in pairs for atom in pair}
atoms = {}
tubulin = defaultdict(list)
tex33 = []
with gzip.open(sys.argv[1], "rt") as handle:
    for line in handle:
        if not line.startswith("ATOM "):
            continue
        row = line.split()  # 9V10 atom_site columns, all unquoted
        if row[20] != "1" or row[4] not in (".", "A") or float(row[13]) <= 0:
            continue
        key = (row[18], row[16], row[19])
        xyz = tuple(map(float, row[10:13]))
        if key in wanted:
            atoms[key] = (row[17], xyz)
        if row[19] == "CA" and row[7] in ("8", "9"):
            tubulin[row[18]].append(xyz)
        if row[19] == "CA" and row[7] == "21":
            tex33.append(xyz)

for left, right in pairs:
    names = []
    for key in (left, right):
        chain, position, atom = key
        residue, xyz = atoms[key]
        names.append(f"{chain} {residue}{position} {atom}")
    distance = math.dist(atoms[left][1], atoms[right][1])
    print(f"9V10 | {' | '.join(names)} | {distance:.2f} Å")

# Along each author-chain series, the second letter increases axially.
# Centroids in the same A-suffixed cross-section distinguish the closed A
# tubule from the incomplete B-tubule arc. Some series start at B or C.
for prefix in "ABCDEFGHIJKLMNOPQRSTUVW":
    chains = sorted(k for k in tubulin if k.startswith(prefix))
    chain = chains[0]
    xy = [mean(point[i] for point in tubulin[chain]) for i in (0, 1)]
    print(f"{prefix} | {chain} | {xy[0]:.1f} | {xy[1]:.1f}")
print("CIMIP4 modeled C-alpha atoms:", len(tex33))
for name in ("Ga", "TD", "TE"):
    points = tex33 if name == "Ga" else tubulin[name]
    center = [mean(point[i] for point in points) for i in (0, 1)]
    print(f"Mean C-alpha position in x,y | {name} | {center[0]:.1f}, {center[1]:.1f} Å")
