"""Compare FinO and ProQ_C profiles and full-length sequences of four ProQ proteins."""
import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from pyhmmer import easel, hmmer, plan7


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="Directory with UniSave flat files and Pfam HMMs")
    inputs = parser.parse_args().inputs
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_2182-uniprot.txt", "swiss")
    records = [target]
    for accession in ("Q9I0Q4", "P45577", "Q9JY98"):
        record = SeqIO.read(inputs / f"{accession}.txt", "swiss")
        if record.id != accession:
            raise ValueError(f"Unexpected accession in {accession}.txt")
        records.append(record)
    alphabet = easel.Alphabet.amino()
    proteins = [easel.TextSequence(name=r.id.encode(), sequence=str(r.seq)).digitize(alphabet) for r in records]
    print("profile", *(r.id for r in records), sep="\t")
    for accession in ("PF04352", "PF17516"):
        with plan7.HMMFile(inputs / f"{accession}.hmm") as source:
            model = source.read()
        if model is None or model.accession.split(".")[0] != accession:
            raise ValueError(f"Unexpected model in {accession}.hmm")
        hits, = hmmer.hmmsearch(model, proteins, bit_cutoffs="gathering", cpus=1)
        spans = {hit.name: ",".join(f"{d.alignment.target_from}-{d.alignment.target_to}" for d in hit.domains.included) for hit in hits.included}
        print(model.accession, *(spans.get(r.id, "no match") for r in records), sep="\t")

    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    print("reference\tlength\tpaired\tidentical")
    for r in records[1:]:
        alignment = aligner.align(target.seq, r.seq)[0]
        pairs = [(a, b) for a, b in zip(alignment[0], alignment[1]) if "-" not in (a, b)]
        print(r.id, len(r), len(pairs), sum(a == b for a, b in pairs), sep="\t")


if __name__ == "__main__":
    main()
