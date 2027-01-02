"""Compare the two Iowa II Nep1 models against yeast and two C. hominis proteins."""
from hashlib import sha256
from io import StringIO
from pathlib import Path

import requests
from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

TARGETS = ("Q5CQY4", "Q5CQY3")
REFERENCES = ("A0A0S4TEC2", "A0A0S4TGL8", "Q06287")


def main():
    accessions = TARGETS + REFERENCES
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/stream",
        params={"query": " OR ".join(f"accession:{ac}" for ac in accessions), "format": "fasta"},
        timeout=30,
    )
    response.raise_for_status()
    seq = {r.id.split("|")[1]: str(r.seq) for r in SeqIO.parse(StringIO(response.text), "fasta")}
    aligner = Align.PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    lines = [
        "# Iowa II Nep1 protein comparisons", "",
        "Local protein alignments use BLOSUM62 with gap open −10 and extension −0.5. "
        "Ranges are one-based and inclusive. Identities count aligned residue pairs and exclude gap columns.", "",
        "| Iowa II | Reference | Iowa II range | Reference range | Identities / aligned pairs |",
        "| --- | --- | --- | --- | --- |",
    ]
    loop_comparisons = []
    pocket_comparisons = []
    best_hits = {}
    yeast_positions = {}
    for target in TARGETS:
        scores = {}
        for reference in REFERENCES + ((TARGETS[1],) if target == TARGETS[0] else ()):
            alignment = aligner.align(seq[target], seq[reference])[0]
            (ti, ri) = alignment.indices
            matches = [(int(i), int(j)) for i, j in zip(ti, ri) if i >= 0 and j >= 0]
            identical = sum(seq[target][i] == seq[reference][j] for i, j in matches)
            (i0, j0), (i1, j1) = matches[0], matches[-1]
            lines.append(f"| {target} | {reference} | {i0+1}–{i1+1} | {j0+1}–{j1+1} | {identical}/{len(matches)} |")
            if reference in REFERENCES[:2]:
                scores[reference] = alignment.score
            if reference == "Q06287":
                positions = {j + 1: i + 1 for i, j in matches}
                yeast_positions[target] = set(positions)
                pocket = []
                for residue in (90, 207, 212, 214, 228, 230, 232, 237):
                    yeast_site = f"{seq[reference][residue-1]}{residue}"
                    site = positions.get(residue)
                    partner = f"{seq[target][site-1]}{site}" if site is not None else "gap"
                    pocket.append(f"{yeast_site}→{partner}")
                pocket_comparisons.append(f"{target} aligned sites (yeast→Iowa II): " + ", ".join(pocket) + ".")
                if any(pos not in positions for pos in range(88, 92)):
                    loop_comparisons.append(f"{target} does not align across the full yeast 88–91 loop.")
                    continue
                start, end = positions[88], positions[91]
                loop_comparisons.append(f"{target} residues {start}–{end} ({seq[target][start-1:end]}) align to "
                                        f"yeast Q06287 residues 88–91 ({seq[reference][87:91]}).")
        if len(set(scores.values())) == len(scores):
            best_hits[target] = max(scores, key=scores.get)
    lines.extend(["", *loop_comparisons, ""])
    lines.extend(["## RNA and methyl-donor pocket positions", "",
                  'Yeast D90 corresponds to human D86. [PMID:21087996 "Asp 90, which is equivalent to Asp 86 '
                  'that is mutated in Bowen–Conradi Syndrome, also plays a role by holding Arg 88 in place in the structure."]',
                  'The donor-bound yeast structure identifies five backbone contacts. [PMID:18063569 "Six other hydrogen '
                  'bonds are formed with the SAM moiety, all involving backbone atoms of Gly207, Gly212, Leu232, Ser228 and Tyr230."]',
                  'D214, L232 and A237 were also tested by substitution. [PMID:18063569 "The mutations analyzed were '
                  'D214R, L232D, L232S, A237D and A237R."]', "",
                  *pocket_comparisons, "",
                  "These are sequence correspondences. A side-chain substitution at a backbone contact does not "
                  "establish whether the backbone retains the donor interaction.", ""])
    common = yeast_positions[TARGETS[0]] & yeast_positions[TARGETS[1]]
    if len(common) > len(yeast_positions[TARGETS[0]] | yeast_positions[TARGETS[1]]) / 2 and len(set(best_hits.values())) == 2:
        lines.append("Both Iowa II entries align across the same yeast Nep1 core. Each most closely matches a distinct "
                     "C. hominis protein, supporting two paralogs.")
    lines.extend([f"The two alignments overlap at {len(common)} yeast residues. "
                  "The alignments do not establish either native N terminus.", "",
                  "Source protein sequences and SHA-256 digests", ""])
    for ac in accessions:
        digest = sha256(seq[ac].encode("ascii")).hexdigest()
        lines.append(f"- [{ac}](https://www.uniprot.org/uniprotkb/{ac}/entry) — {len(seq[ac])} residues, {digest}")
    Path(__file__).with_name("RESULTS.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
