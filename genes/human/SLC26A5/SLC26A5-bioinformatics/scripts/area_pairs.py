"""Paired control for the membrane-footprint comparison.

For each pair of states the footprint is computed from backbone + CB atoms of residues modelled in
BOTH structures, so that missing side chains or loops cannot create a difference. Repeated for three
probe sizes and for 8 A slabs. Positive height = extracellular. Writes results/area_pairs.txt.
"""
import warnings
import numpy as np
from sequence_determinants import HERE, OUT, align, columns, read
from structure_geometry import footprint, kabsch, load, rot_axis

warnings.filterwarnings("ignore")
PAIRS = [
    ("7S8X", "7S9D", "A5_dolphin", "prestin: Sensor Up -> Intermediate"),
    ("7S8X", "7S9B", "A5_dolphin", "prestin: Sensor Up -> Sensor Down I"),
    ("7S8X", "7S9C", "A5_dolphin", "prestin: Sensor Up -> Sensor Down II"),
    ("7LGU", "7LH2", "A5_human", "prestin: Cl- -> salicylate"),
    ("7LGU", "7LH3", "A5_human", "prestin: Cl- -> SO4"),
    ("7LGU", "7LGW", "A5_human", "control: prestin detergent -> nanodisc, same state"),
    ("8X1R", "8X1U", "A3", "control: SLC26A3 Cl- -> oxalate, same state"),
    ("7WK1", "7WLE", "A4_mouse", "pendrin: inward -> outward (transport step)"),
]
ATOMS = ("N", "CA", "C", "O", "CB")


def main():
    panel = read(HERE / "data/panel.fasta")
    A = align(panel)
    names = {k.split("|")[0]: k for k in A}
    hum = {c: p for p, c in columns(A[names["A5_human"]]).items()}
    cache = {}
    log = open(OUT / "area_pairs.txt", "w")

    def say(*a):
        print(*a); print(*a, file=log)

    def dimer(pdb, nm):
        if pdb not in cache:
            ch, _ = load(pdb, panel[names[nm]], A[names[nm]], hum)
            cache[pdb] = (ch[0][1], ch[1][1])
        return cache[pdb]

    def frame(a, b, ps):
        ca = lambda m: np.array([m[p]["CA"].coord for p in ps], float)
        R, _ = kabsch(ca(a), ca(b)); axis, _ = rot_axis(R)
        cen = np.vstack([ca(a), ca(b)]).mean(0)
        st = np.array([a[p]["CA"].coord for p in range(560, 700) if p in a], float).mean(0)
        return (axis if (st - cen) @ axis < 0 else -axis), cen

    say("# Change in transmembrane footprint of the dimer, nm2 (percent of the first state)")
    say("# extracellular slab 4..12 A, middle -4..4 A, cytoplasmic -12..-4 A; probe radius in brackets")
    for p1, p2, nm, label in PAIRS:
        d1, d2 = dimer(p1, nm), dimer(p2, nm)
        ps = [p for p in range(70, 506) if all(p in m for m in (*d1, *d2))]
        say(f"\n{label}  [{p1} -> {p2}; {len(ps)} shared residues per chain]")
        for rad in (1.5, 1.9, 2.6):
            out = []
            for (a, b) in (d1, d2):
                axis, cen = frame(a, b, ps)
                other = (d2 if (a, b) == d1 else d1)
                at = np.array([m[p][n].coord for i, m in enumerate((a, b)) for p in ps for n in ATOMS
                               if n in m[p] and n in other[i][p]], float) - cen
                u = np.linalg.svd(axis[None])[2][1:]
                out.append([footprint(at @ u.T, at @ axis, lo, lo + 8, rad=rad) / 100 for lo in (4, -4, -12)])
            x, y = np.array(out)
            dd = y - x
            say(f"  [{rad}] extracellular {dd[0]:+5.1f} ({dd[0]/x[0]:+4.0%})   middle {dd[1]:+5.1f} ({dd[1]/x[1]:+4.0%})   cytoplasmic {dd[2]:+5.1f} ({dd[2]/x[2]:+4.0%})")
    log.close()


if __name__ == "__main__":
    main()
