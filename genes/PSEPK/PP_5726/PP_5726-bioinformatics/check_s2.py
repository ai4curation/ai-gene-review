"""Check PP_5726 and the same-strain uS2 positive control against the Pfam S2 profile."""
import argparse
from pathlib import Path

from Bio import SeqIO
from pyhmmer import easel, hmmer, plan7


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hmm", type=Path, help="Decompressed PF00318 HMM")
    parser.add_argument("rpsb", type=Path, help="KT2440 Q88MI0 UniProt text record")
    args = parser.parse_args()
    target = Path(__file__).resolve().parents[1] / "PP_5726-uniprot.txt"
    records = [SeqIO.read(path, "swiss") for path in (target, args.rpsb)]
    assert [rec.id for rec in records] == ["A0A140FWT1", "Q88MI0"]
    aa = easel.Alphabet.amino()
    proteins = [easel.TextSequence(name=rec.id.encode(), sequence=str(rec.seq)).digitize(aa) for rec in records]
    with plan7.HMMFile(args.hmm) as source:
        model = source.read()
    assert model.accession.split(".")[0] == "PF00318"
    hits, = hmmer.hmmsearch(model, proteins, bit_cutoffs="gathering", cpus=1)
    domains = {hit.name: [dom for dom in hit.domains if dom.included] for hit in hits if hit.included}
    for rec in records:
        result = ", ".join(f"{dom.alignment.target_from}-{dom.alignment.target_to} ({dom.score:.1f} bits)"
                           for dom in domains.get(rec.id, []))
        print(rec.id, model.accession, result or "no domain passes GA")


if __name__ == "__main__":
    main()
