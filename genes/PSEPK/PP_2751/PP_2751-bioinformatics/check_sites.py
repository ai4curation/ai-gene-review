"""Map chain-A ligand contacts into the PF13458 alignment of KT2440 PP_2751."""
import argparse
import gzip
from pathlib import Path

from Bio import SwissProt
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from pyhmmer import easel, hmmer, plan7

# UniProt minus PDB numbering. Verify each contacting residue against the sequence.
COMPLEXES = [("Q5SL42", "3LKB", "VAL", 22), ("Q8XUX2", "3LOP", "LEU", 2),
             ("D1A9M1", "4N03", "PLM", 0)]
OTHERS = ["Q4KDF4", "Q88J97", "Q88J79"]


def read_record(path):
    with path.open() as stream:
        return SwissProt.read(stream)


def match_states(row):
    positions = {}
    state = position = 0
    for char in row:
        if char.isupper() or char == "-":
            state += 1
        if char.isalpha():
            position += 1
            if char.isupper():
                positions[state] = (position, char)
    return positions


def map_pocket(folder, entry, pdb, code, offset, states, target):
    chain = PDBParser(QUIET=True).get_structure(pdb, folder / pdb)[0]["A"]
    (ligand,) = [r for r in chain if r.id[0] != " " and r.resname == code]
    ligand_atoms = [a for a in ligand if a.element not in {"H", "D"}]
    state_by_pos = {p: s for s, (p, _) in states.items()}
    pairs = []
    for residue in chain:
        if residue.id[0] != " " and residue.resname != "MSE":
            continue
        if not any(a - b <= 4.0 for a in residue if a.element not in {"H", "D"} for b in ligand_atoms):
            continue
        pos = residue.id[1] + offset
        aa = seq1(residue.resname, custom_map={"MSE": "M"})
        assert entry.sequence[pos - 1] == aa, (pdb, pos, aa)
        mapped = target.get(state_by_pos.get(pos))
        pairs.append((pos, aa, mapped))
    print(pdb, code, len(pairs), "contacts,", sum(m is not None for _, _, m in pairs),
          "mapped,", sum(bool(m and aa == m[1]) for _, aa, m in pairs), "identical")
    print(" ".join(f"{aa}{pos}/{m[1]}{m[0]}" if m else f"{aa}{pos}/-" for pos, aa, m in pairs))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    names = [a for a, _, _, _ in COMPLEXES] + OTHERS
    entries = [read_record(args.target)] + [read_record(args.inputs / a) for a in names]
    with gzip.open(args.inputs / "hmm.gz", "rb") as raw, plan7.HMMFile(raw) as stream:
        model = stream.read()
    sequences = [easel.TextSequence(name=e.accessions[0], sequence=e.sequence).digitize(model.alphabet)
                 for e in entries]
    rows = hmmer.hmmalign(model, sequences, cpus=1).alignment
    states = [match_states(row) for row in rows]
    print("Profile", model.accession, "target", entries[0].accessions[0])
    for i, name in enumerate(names, 1):
        cols = states[0].keys() & states[i].keys()
        print(name, len(cols), "shared states,", sum(states[0][c][1] == states[i][c][1] for c in cols), "identical")
        if i <= len(COMPLEXES):
            _, pdb, code, offset = COMPLEXES[i - 1]
            map_pocket(args.inputs, entries[i], pdb, code, offset, states[i], states[0])


if __name__ == "__main__":
    main()
