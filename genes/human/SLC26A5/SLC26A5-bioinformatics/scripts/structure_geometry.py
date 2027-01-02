"""Compare SLC26 dimers: elevator displacement, anion-site gap, dimer interface and membrane footprint.

Chain residues are mapped to human prestin numbering by aligning each chain's observed sequence
to its own UniProt sequence and then through the panel alignment, never by trusting author numbers.
The membrane normal is taken as the C2 axis of the transmembrane dimer.
Writes results/structure_geometry.txt.
"""
import pathlib, warnings
import numpy as np
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB import MMCIFParser
from Bio.PDB.Polypeptide import protein_letters_3to1
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from sequence_determinants import HERE, OUT, align, columns, human_features, read

warnings.filterwarnings("ignore")
ENTRIES = [  # pdb, panel name, state as described by the depositors
    ("7LGU", "A5_human", "motor; Cl-"), ("7LGW", "A5_human", "motor; Cl-, nanodisc"),
    ("7LH2", "A5_human", "motor; salicylate + SO4"), ("7LH3", "A5_human", "motor; SO4"),
    ("7SUN", "A5_gerbil", "motor; Cl-"),
    ("7S8X", "A5_dolphin", "motor; Sensor Up (compact), Cl-"), ("7S9D", "A5_dolphin", "motor; Intermediate"),
    ("7S9B", "A5_dolphin", "motor; Sensor Down I (expanded)"), ("7S9C", "A5_dolphin", "motor; Sensor Down II (expanded)"),
    ("7S9A", "A5_dolphin", "motor; Inhibited I, salicylate"), ("7S9E", "A5_dolphin", "motor; Inhibited II, salicylate"),
    ("8UC1", "A5_dolphin", "motor; low Cl-"),
    ("7CH1", "A9", "transporter/channel"), ("6RTC", "A9_mouse", "transporter/channel; inward"),
    ("7WK1", "A4_mouse", "exchanger; inward, Cl-"), ("7WLE", "A4_mouse", "exchanger; outward"),
    ("8OPQ", "A6", "exchanger; inward"), ("8TNX", "A2", "SO4 transporter"),
    ("8X1R", "A3", "exchanger; Cl-"), ("8X1U", "A3", "exchanger; oxalate"),
    ("9IKX", "A7", "channel/exchanger; apo"), ("9IAS", "A11", "lysosomal SO4 transporter"),
]
AL = PairwiseAligner(); AL.substitution_matrix = substitution_matrices.load("BLOSUM62")
AL.open_gap_score, AL.extend_gap_score, AL.end_gap_score = -11, -1, 0


def kabsch(P, Q):
    p, q = P.mean(0), Q.mean(0)
    U, _, Vt = np.linalg.svd((P - p).T @ (Q - q))
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    return R, q - R @ p


def rot_axis(R):
    ang = np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)))
    w, v = np.linalg.eig(R)
    ax = np.real(v[:, np.argmin(abs(w - 1))])
    return ax / np.linalg.norm(ax), ang


def footprint(xyz, z, lo, hi, cell=0.5, rad=1.9):
    """Union area of atom discs, holes filled, for atoms whose height lies in [lo, hi)."""
    from scipy.ndimage import binary_fill_holes, distance_transform_edt
    sel = xyz[(z >= lo) & (z < hi)]
    if len(sel) < 50:
        return np.nan
    mn = sel.min(0) - 6
    g = np.zeros(np.ceil((sel.max(0) + 6 - mn) / cell).astype(int), bool)
    g[tuple(((sel - mn) / cell).astype(int).T)] = True
    disc = distance_transform_edt(~g) * cell <= rad + 1.4
    return binary_fill_holes(disc).sum() * cell**2


def load(pdb, uni, panel_row, hum_of_col):
    model = next(MMCIFParser(QUIET=True).get_structure(pdb, HERE / f"data/cif/{pdb}.cif").get_models())
    chains = []
    own = columns(panel_row)
    for ch in model:
        res = [r for r in ch if r.id[0] == " " and "CA" in r and r.resname in protein_letters_3to1]
        if len(res) < 300:
            continue
        obs = "".join(protein_letters_3to1[r.resname] for r in res)
        aln = AL.align(uni, obs)[0]
        same = sum(uni[i] == obs[j] for (a, b), (c, d) in zip(*aln.aligned) for i, j in zip(range(a, b), range(c, d)))
        if same / len(obs) < 0.9:   # a nanobody or another protein
            continue
        m = {}
        for (a, b), (c, d) in zip(*aln.aligned):
            for i, j in zip(range(a, b), range(c, d)):
                h = hum_of_col.get(own[i + 1])
                if h:
                    m[h] = res[j]
        chains.append((ch.id, m, same / len(obs)))
    ligs = [r for ch in model for r in ch if r.id[0].startswith("H_") or r.id[0] == "W"]
    return chains, ligs


def main():
    panel = read(HERE / "data/panel.fasta")
    A = align(panel)
    names = {k.split("|")[0]: k for k in A}
    hum_of_col = {c: p for p, c in columns(A[names["A5_human"]]).items()}
    tms = [(a, b) for t, a, b, _ in human_features() if t in ("TRANSMEM",)]
    log = open(OUT / "structure_geometry.txt", "w")

    def say(*a):
        print(*a); print(*a, file=log)

    # Gate = TM5-7 and TM12-14, core = TM1-4 and TM8-11 (inverted repeat fold); helix ends from the
    # human structure 7LGU as annotated below, so that short half helices TM3/TM10 are included.
    CORE = [(76, 105), (110, 132), (137, 149), (156, 173), (296, 318), (337, 350), (358, 366), (397, 408)]
    GATE = [(178, 198), (209, 232), (258, 283), (412, 432), (438, 455), (463, 504)]
    core = [p for a, b in CORE for p in range(a, b + 1)]
    gate = [p for a, b in GATE for p in range(a, b + 1)]
    say("# UniProt transmembrane segments of human prestin:", tms)
    data = {}
    for pdb, nm, state in ENTRIES:
        ch, lig = load(pdb, panel[names[nm]], A[names[nm]], hum_of_col)
        data[pdb] = (nm, state, ch, lig)
    ref = data["7LGU"][2][0][1]
    rows = []
    for pdb, (nm, state, ch, lig) in data.items():
        if len(ch) < 2:
            say(f"  {pdb}: only {len(ch)} matching chain(s) in the model; dimer metrics skipped"); continue
        a, b = ch[0][1], ch[1][1]
        ca = lambda m, ps: np.array([m[p]["CA"].coord for p in ps], float)
        shared = [p for p in core + gate if p in a and p in b]
        R, t = kabsch(ca(a, shared), ca(b, shared))
        axis, ang = rot_axis(R)
        # orient: cytoplasmic side (STAS, residues 560-700) is negative
        stas = [p for p in range(560, 700) if p in a]
        cen = np.vstack([ca(a, shared), ca(b, shared)]).mean(0)
        if (ca(a, stas).mean(0) - cen) @ axis > 0:
            axis = -axis
        # elevator displacement relative to human prestin (Cl-): superpose gate, compare core centroid
        g = [p for p in gate if p in a and p in ref]; c = [p for p in core if p in a and p in ref]
        Rg, tg = kabsch(ca(a, g), ca(ref, g))
        mob = ca(a, c) @ Rg.T + tg
        shift = (mob - ca(ref, c)).mean(0)
        rows.append([pdb, nm, state, ang, a, b, axis, shift, g, c, cen, lig, ch])
    refaxis = next(r for r in rows if r[0] == "7LGU")[6]
    say("\n# Geometry per structure (distances in Angstrom, areas in nm2)")
    say("  pdb   protein     C2deg  vert  inplane  TM3-TM10  TM14(499)  gate-gate  area_out area_mid area_in  Cterm  state")
    for pdb, nm, state, ang, a, b, axis, shift, g, c, cen, lig, ch in rows:
        ca = lambda m, ps: np.array([m[p]["CA"].coord for p in ps], float)
        vert = shift @ refaxis
        inpl = np.linalg.norm(shift - vert * refaxis)
        d = lambda x, y: np.linalg.norm(x["CA"].coord - y["CA"].coord)
        gap = np.mean([d(m[136], m[398]) for m in (a, b) if 136 in m and 398 in m]) if 136 in a and 398 in a else np.nan
        tm14 = d(a[499], b[499]) if 499 in a and 499 in b else np.nan
        gg = np.linalg.norm(ca(a, [p for p in gate if p in a]).mean(0) - ca(b, [p for p in gate if p in b]).mean(0))
        # footprint of the TMD (residues 70-505), three slabs of 8 A
        at = np.array([x.coord for m in (a, b) for p, r in m.items() if 70 <= p <= 505 for x in r if x.element != "H"], float)
        u = np.linalg.svd(axis[None])[2][1:]
        z = (at - cen) @ axis
        xy = (at - cen) @ u.T
        ar = [footprint(xy, z, lo, lo + 8) / 100 for lo in (4, -4, -12)]
        say(f"  {pdb}  {nm:10s} {ang:6.1f} {vert:6.1f} {inpl:6.1f}  {gap:7.1f}  {tm14:8.1f}  {gg:8.1f}   "
            f"{ar[0]:7.1f}  {ar[1]:7.1f} {ar[2]:7.1f}  {len(ch)}ch  {state}")
    say("\n# Residues within 5 A of a bound chloride, bromide, iodide, sulfate, bicarbonate, oxalate or salicylate at the central site")
    for pdb, nm, state, ang, a, b, axis, shift, g, c, cen, lig, ch in rows:
        kinds = {"CL", "BR", "IOD", "SO4", "BCT", "OXL", "SAL"}
        for r in lig:
            if r.resname not in kinds:
                continue
            L = np.array([x.coord for x in r], float)
            for m in (a,):
                near = sorted({p for p, q in m.items() if min(np.linalg.norm(L[:, None] - np.array([x.coord for x in q], float)[None], axis=2).ravel()) <= 5})
                if any(p in near for p in (97, 101, 398, 399)):
                    seqs = "".join(f" {protein_letters_3to1[m[p].resname]}{p}" for p in near)
                    say(f"  {pdb} {nm:10s} {r.resname:4s}{seqs}")
    log.close()


if __name__ == "__main__":
    main()
