"""Read the three catalytic residues of the RNase A fold off the PANTHER 19.0 alignment.

The catalytic triad of bovine RNase A is His12, Lys41 and His119 (mature numbering).
Their positions are located in human RNASE1 (P07998) by the conserved motifs around
them (QH^MD, C K^PVNTF, VH^FDA); the alignment columns holding those positions are then
read for every leaf of PTHR11437, using each protein's own full-length sequence so the
positions printed are in that protein's own numbering. Nothing is hardcoded beyond the
motifs used to find the reference positions.
"""
from collections import defaultdict

from ai_gene_review.etl.panther_release import PantherRelease, embed_row, column_of_position

FAMILY = "PTHR11437"
REFERENCE = "P07998"
MOTIFS = [("His12", "QHMD", 1), ("Lys41", "CKPVNTF", 1), ("His119", "HFDA", 0)]


def main() -> None:
    release = PantherRelease()
    tree = release.tree(FAMILY)
    msa = release.alignment(FAMILY)
    seqs = release.sequences(FAMILY)
    acc_of = {}
    for an in tree.nodes:
        if not tree.nodes[an].children:
            acc_of[an] = tree.leaf(an).accession
    full_of = {}
    for long_id, seq in seqs.items():
        for tok in long_id.split("|"):
            if tok.startswith("UniProtKB="):
                full_of[tok.split("=", 1)[1]] = seq
    ref_an = next(an for an, acc in acc_of.items() if acc == REFERENCE)
    ref_full = full_of[REFERENCE]
    ref_emb = embed_row(msa[ref_an], ref_full)
    columns = []
    for name, motif, offset in MOTIFS:
        pos = ref_full.find(motif) + offset + 1
        col = column_of_position(ref_emb, pos)
        columns.append((name, col))
        print(f"{name}: {REFERENCE} position {pos} ({ref_full[pos-1]}), alignment column {col}")
    print()
    by_sub = defaultdict(list)
    intact = defaultdict(int)
    # A leaf whose three positions are all gaps has no call at all: nothing
    # aligned to the catalytic columns, which is not the same as three
    # substitutions. Counted separately so that a zero tally is not read as
    # evidence of catalytic loss.
    no_call = defaultdict(int)
    substituted = defaultdict(int)
    # A leaf that keeps every residue it aligns to but is unaligned at one or
    # two of the columns is counted with the substituted leaves, because it is
    # neither wholly intact nor wholly uncalled. It carries no substitution,
    # so the leaves in that position are listed below the tally.
    partly_uncalled = []
    for an, acc in acc_of.items():
        row = msa.get(an)
        full = full_of.get(acc)
        species = (tree.nodes[an].long_id or "?").split("|")[0]
        calls = []
        emb = embed_row(row, full) if row and full else None
        for name, col in columns:
            if emb is None or col is None:
                calls.append(f"{name}=?")
                continue
            pos, _ = emb[col]
            calls.append(f"{name}={full[pos-1]}{pos}" if pos else f"{name}=gap")
        sub = tree.subfamily_of.get(an, "none")
        states = [c.split("=")[1] for c in calls]
        if all(s[:1] == want for s, want in zip(states, "HKH")):
            intact[sub] += 1
        elif all(s == "gap" for s in states):
            no_call[sub] += 1
        else:
            substituted[sub] += 1
            if not [
                st
                for st, want_res in zip(states, "HKH")
                if st != "gap" and st[:1] != want_res
            ]:
                partly_uncalled.append(
                    f"  {sub} {tree.ptn_of.get(an, an)} {species} {acc}: "
                    + " ".join(calls)
                )
        by_sub[sub].append(f"  {tree.ptn_of.get(an, an)} {species} {acc}: " + " ".join(calls))
    for sub in sorted(by_sub):
        print(sub)
        for line in sorted(by_sub[sub]):
            print(line)
    print()
    print("Leaves with His12, Lys41 and His119 all present, by subfamily:")
    for sub in sorted(by_sub):
        print(f"  {sub}: {intact[sub]} of {len(by_sub[sub])}")
    print()
    print("Of the leaves not counted above, how many depart from the triad at one")
    print("or more of the three positions, by a substituted residue or by not")
    print("aligning to that column, and how many align to none of the three")
    print("(no call, which is not evidence of catalytic loss), by subfamily:")
    for sub in sorted(by_sub):
        if substituted[sub] or no_call[sub]:
            print(f"  {sub}: {substituted[sub]} substituted, {no_call[sub]} no call")
    print()
    print(f"Of those {sum(substituted.values())} leaves, these keep every residue they")
    print("align to and are unaligned at the rest, so they carry no substitution:")
    for line in sorted(partly_uncalled):
        print(line)
    print()
    print("Subfamilies by how the triad stands:")
    whole = [s for s in sorted(by_sub) if intact[s] == len(by_sub[s])]
    most = [s for s in sorted(by_sub) if 0 < intact[s] < len(by_sub[s])]
    none_intact = [s for s in sorted(by_sub) if intact[s] == 0]
    gone = [s for s in none_intact if substituted[s]]
    uncalled = [s for s in none_intact if not substituted[s]]
    print(f"  intact in every leaf ({len(whole)}): " + ", ".join(whole))
    print(f"  intact in some leaves ({len(most)}): " + ", ".join(most))
    print(f"  substituted in every leaf ({len(gone)}): " + ", ".join(gone))
    print(f"  no call in every leaf ({len(uncalled)}): " + ", ".join(uncalled))


if __name__ == "__main__":
    main()
