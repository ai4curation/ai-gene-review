"""Test the two PP_1130 translations against the uS3 domain profiles.

Provide the decompressed Pfam HMMs, the Q88QM9 UniProt flat file and the
WP_014860076.1 FASTA record. PP_1130-uniprot.txt is read from this review.
"""
import argparse
from pathlib import Path

from Bio import SeqIO
from pyhmmer import easel, plan7, hmmer


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("rpsc", type=Path)
    cli.add_argument("refseq", type=Path)
    cli.add_argument("profiles", type=Path, nargs=2)
    args = cli.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_1130-uniprot.txt", "swiss")
    control = SeqIO.read(args.rpsc, "swiss")
    shorter = SeqIO.read(args.refseq, "fasta")
    assert (target.id, control.id, shorter.id) == ("Q88NS4", "Q88QM9", "WP_014860076.1")
    offset = len(target.seq) - len(shorter.seq)
    assert offset >= 0 and target.seq[offset:] == shorter.seq
    print(f"{shorter.id} ({len(shorter.seq)} aa) matches residues {offset+1}–{len(target.seq)} of {target.id} exactly.")
    aa = easel.Alphabet.amino()
    proteins = [easel.TextSequence(name=rec.id.encode(), sequence=str(rec.seq)).digitize(aa)
                for rec in (target, shorter, control)]
    for path in args.profiles:
        with plan7.HMMFile(path) as handle:
            model = handle.read()
        hits, = hmmer.hmmsearch(model, proteins, bit_cutoffs="gathering", cpus=1)
        by_name = {hit.name: hit for hit in hits if hit.included}
        for rec in (target, shorter, control):
            name = rec.id.encode() if isinstance(model.name, bytes) else rec.id
            hit = by_name.get(name)
            domains = [dom for dom in hit.domains if dom.included] if hit else []
            result = ", ".join(f"{dom.alignment.target_from}–{dom.alignment.target_to} ({dom.score:.1f} bits)"
                               for dom in domains) or "no domain passes GA"
            accession = model.accession.decode() if isinstance(model.accession, bytes) else model.accession
            print(f"{accession}  {rec.id}  {result}")


if __name__ == "__main__":
    main()
