"""Compare PP_4196 with KT2440 InfB using the Pfam profiles assigned to InfB."""
import argparse
from pathlib import Path

from Bio import SeqIO
from pyhmmer import easel, hmmer, plan7

PROFILES = ("PF04760", "PF08364", "PF00009", "PF22042", "PF11987")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profiles", type=Path, help="Directory with one decompressed PFxxxxx.hmm per profile")
    args = parser.parse_args()
    genes = Path(__file__).resolve().parents[2]
    records = [
        SeqIO.read(genes / "PP_4196/PP_4196-uniprot.txt", "swiss"),
        SeqIO.read(genes / "infB/infB-uniprot.txt", "swiss"),
    ]
    if [r.id for r in records] != ["Q88FA2", "Q88DV7"]:
        parser.error("Expected the PP_4196 and infB records from KT2440")
    alphabet = easel.Alphabet.amino()
    proteins = [easel.TextSequence(name=r.id.encode(), sequence=str(r.seq)).digitize(alphabet) for r in records]

    print("profile\tname\tQ88FA2\tQ88DV7")
    for accession in PROFILES:
        with plan7.HMMFile(args.profiles / f"{accession}.hmm") as models:
            model = models.read()
        if model is None or model.accession.split(".")[0] != accession:
            parser.error(f"Unexpected profile in {accession}.hmm")
        hits, = hmmer.hmmsearch(model, proteins, bit_cutoffs="gathering", cpus=1)
        scores = {}
        for hit in hits:
            if hit.included:
                scores[hit.name] = ", ".join(
                    f"{domain.alignment.target_from}-{domain.alignment.target_to} ({domain.score:.1f})"
                    for domain in hit.domains.included
                )
        print(model.accession, model.name, *(scores.get(r.id, "no match") for r in records), sep="\t")


if __name__ == "__main__":
    main()
