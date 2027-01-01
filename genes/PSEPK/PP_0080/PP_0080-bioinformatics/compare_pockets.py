"""Compare a model with a ligand-bound crystal chain by C-alpha alignment."""
import argparse
from pathlib import Path

import numpy as np
from Bio.PDB import PDBParser, is_aa
from Bio.PDB.ccealign import run_cealign
from Bio.SVDSuperimposer import SVDSuperimposer


def protein(chain):
    return [r for r in chain if is_aa(r) and "CA" in r]


def amino_acid(residue):
    return "MET" if residue.resname == "MSE" else residue.resname


def compare(target, reference, ligand, chain_id):
    parser = PDBParser(QUIET=True)
    mobile = protein(parser.get_structure("target", target)[0][chain_id])
    chain = parser.get_structure("crystal", reference)[0][chain_id]
    fixed = protein(chain)
    ligand_res, = [r for r in chain if r.resname == ligand]
    coordinates = np.array([r["CA"].coord for r in fixed])
    model = np.array([r["CA"].coord for r in mobile])
    paths = run_cealign(coordinates.tolist(), model.tolist(), 8, 30)
    longest = max(path.length for path in paths)
    fits = []
    for path in paths:
        if path.length != longest:
            continue
        i, j = path.path
        fit = SVDSuperimposer()
        fit.set(coordinates[i], model[j])
        fit.run()
        fits.append((fit.get_rms(), i, j))
    rms, ref_idx, target_idx = min(fits, key=lambda result: result[0])
    pairs = dict(zip(ref_idx, target_idx))
    identities = sum(amino_acid(fixed[i]) == amino_acid(mobile[j]) for i, j in pairs.items())
    print(f"{reference.stem}: {len(pairs)} C-alpha pairs; RMSD {rms:.2f} A; "
          f"{identities} identical residues")
    heavy = [a for a in ligand_res if a.element not in {"H", "D"}]
    if ligand == "NAD":
        moiety = "Adenosine 2'/3'-hydroxyls"
        names = {"O2B", "O3B"}
    else:
        moiety = "Adenosine 2'-phosphate"
        names = {"P2B", "O1X", "O2X", "O3X"}
    for label, atoms in [("Whole ligand", heavy), (moiety, [a for a in heavy if a.name in names])]:
        if not atoms:
            raise ValueError(f"No atoms found for {label}")
        contacts = [i for i, r in enumerate(fixed) if any(
            a - b <= 4.0 for a in r if a.element not in {"H", "D"} for b in atoms)]
        matched = [(fixed[i], mobile[pairs[i]]) for i in contacts if i in pairs]
        conserved = sum(amino_acid(a) == amino_acid(b) for a, b in matched)
        print(f"  {label}: {len(contacts)} crystal contacts; {len(matched)} aligned; "
              f"{conserved} identical")
        if label.startswith("Adenosine"):
            for i in contacts:
                a = fixed[i]
                b = mobile[pairs[i]] if i in pairs else None
                match = f"{b.resname}{b.id[1]}" if b is not None else "unaligned"
                print(f"    {a.resname}{a.id[1]} -> {match}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target", type=Path)
    ap.add_argument("reference", type=Path)
    ap.add_argument("ligand")
    ap.add_argument("--chain", default="A")
    opts = ap.parse_args()
    compare(opts.target, opts.reference, opts.ligand, opts.chain)
