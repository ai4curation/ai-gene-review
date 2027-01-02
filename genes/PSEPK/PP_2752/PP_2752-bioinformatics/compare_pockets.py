"""Map ligand contacts in four structures onto KT2440 PP_2752."""
import argparse
import gzip
import sys
from pathlib import Path

from pyhmmer import easel, hmmer, plan7

# Reuse the profile numbering and contact definition used for the adjacent paralog.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "PP_2751" / "PP_2751-bioinformatics"))
from check_sites import COMPLEXES, map_pocket, match_states, read_record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="Directory of UniProt records, PDB files and hmm.gz")
    args = parser.parse_args()
    folder = args.inputs
    target = read_record(Path(__file__).resolve().parents[1] / "PP_2752-uniprot.txt")
    # DBREF in 4RU0 maps chain A residues directly to Q4KDF4.
    complexes = {acc: (pdb, ligand, offset) for acc, pdb, ligand, offset in COMPLEXES}
    complexes["Q4KDF4"] = ("4RU0", "P3G", 0)
    records = [target] + [read_record(folder / acc) for acc in [*complexes, "Q88J98", "Q88J79"]]
    with gzip.open(folder / "hmm.gz", "rb") as raw, plan7.HMMFile(raw) as stream:
        model = stream.read()
    sequences = [easel.TextSequence(name=r.accessions[0], sequence=r.sequence).digitize(model.alphabet)
                 for r in records]
    states = [match_states(row) for row in hmmer.hmmalign(model, sequences, cpus=1).alignment]
    print("Profile", model.accession, "target", target.accessions[0])
    for record, reference in zip(records[1:], states[1:]):
        acc = record.accessions[0]
        shared = states[0].keys() & reference.keys()
        identical = sum(states[0][s][1] == reference[s][1] for s in shared)
        print(acc, len(shared), "shared states,", identical, "identical")
        if acc in complexes:
            map_pocket(folder, record, *complexes[acc], reference, states[0])


if __name__ == "__main__":
    main()
