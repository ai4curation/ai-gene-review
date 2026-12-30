"""Count aligned hydrophobic segments at the twelve UniProt DISP2 transmembrane spans."""
import re
from collections import defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, embed_row


def main():
    record = Path("genes/human/DISP2/DISP2-uniprot.txt").read_text()
    spans = [(int(a), int(b)) for a, b in re.findall(r"^FT   TRANSMEM\s+(\d+)\.\.(\d+)", record, re.M)]
    sequence = "".join(record.split("\nSQ   ")[1].split("\n", 1)[1].split("//")[0].split())
    release = PantherRelease()
    tree = release.tree("PTHR45951")
    alignment = release.alignment("PTHR45951")
    leaves = tree.leaves_below(tree.root)
    anchor = next(leaf for leaf in leaves if tree.nodes[leaf].long_id.endswith("UniProtKB=A7MBM2"))
    mapping = embed_row(alignment[anchor], sequence)
    if mapping is None or len(spans) != 12:
        raise ValueError("The release alignment and human topology require inspection.")
    columns = [[i for i, (pos, certain) in enumerate(mapping) if certain and start <= pos <= end]
               for start, end in spans]
    print("Mapped reference positions by span:", [len(c) for c in columns])
    counts = defaultdict(list)
    for leaf in leaves:
        score = 0
        for cols in columns:
            residues = [alignment[leaf][i].upper() for i in cols if alignment[leaf][i] != "-"]
            if len(residues) >= 10 and sum(aa in "AILMFWVYC" for aa in residues) >= 0.5 * len(residues):
                score += 1
        counts[tree.subfamily_of[leaf]].append(score)
    for subfamily, values in sorted(counts.items()):
        print(subfamily, "leaves", len(values), "range", min(values), max(values))


if __name__ == "__main__":
    main()
