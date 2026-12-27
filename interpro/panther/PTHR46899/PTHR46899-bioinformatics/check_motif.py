"""Report candidate PP1 docking motifs in the PANTHER 19.0 family sequences."""
from collections import Counter
from pathlib import Path
import re

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR46899")
    sequences = release.sequences("PTHR46899")
    inside = set(tree.leaves_below(tree.an_of["PTN002930474"]))
    pattern = re.compile(r"[HKR][ACHKMNQRSTV]V[CHKNQRST][FW]")
    relaxed_third = re.compile(r"[HKR][ACHKMNQRSTV][VI][CHKNQRST][FW]")
    relaxed_second = re.compile(r"[HKR]IV[CHKNQRST][FW]")
    lines = [
        "# Candidate PP1 docking sequences in PTHR46899",
        "",
        "Input: PANTHER 19.0 reference tree and full-length sequences. The five-residue "
        "pattern is a sequence screen motivated by Hendrickx et al. "
        "(PMID:19389623). Coordinates are one-based in each release sequence. "
        "The primary screen restricts position 3 to Val. A sensitivity check allows Ile there as well. For inside-node nonhits the table also reports candidates allowing Ile at position 2, with the next ten residues. "
        "A short match by itself does not establish binding or inhibition.",
        "",
        "| Node membership | Organism and sequence | Subfamily | Position, motif and following residues |",
        "|---|---|---|---|",
    ]
    counts = Counter()
    relaxed_counts = Counter()
    for leaf in sorted(tree.leaves_below(tree.root), key=lambda x: tree.nodes[x].long_id):
        member = tree.nodes[leaf].long_id
        sequence = sequences[member]
        hits = [f"{m.start()+1} {m.group()} {sequence[m.end():m.end()+10]}" for m in pattern.finditer(sequence)]
        group = "inside" if leaf in inside else "outside"
        counts[group, bool(hits)] += 1
        relaxed_counts[group] += bool(relaxed_third.search(sequence))
        display = ", ".join(hits) or "no match"
        if not hits and leaf in inside:
            candidates = [
                f"{m.start()+1} {m.group()} {sequence[m.end():m.end()+10]}"
                for m in relaxed_second.finditer(sequence)
            ]
            if candidates:
                display += "; Ile at position 2: " + ", ".join(candidates)
        lines.append(f"| {group} | {member.replace('|', ' / ')} | {tree.subfamily_of.get(leaf, 'unassigned')} | {display} |")
    for group in ("inside", "outside"):
        total = sum(counts[group, value] for value in (False, True))
        lines.extend(("", f"{counts[group, True]} of {total} sequences {group} PTN002930474 contain the five-residue pattern."))
        lines.append(f"Allowing Ile as well as Val at position 3 gives {relaxed_counts[group]} of {total} {group}.")
    Path(__file__).with_name("RESULTS.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
