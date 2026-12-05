#!/usr/bin/env python
"""Per-allele test of the Hel2i mechanism: does each position touch CARD2, the linker, or the RNA?

Both copies of RIG-I in the duck asymmetric unit (4A2W chains A and B) are measured separately, because
the interface geometry differs slightly between them and a single copy would hide that.

The earlier scripts reported contacts within a 4.5 A cutoff, which cannot distinguish "just outside
the cutoff" from "far away". This one measures the actual minimum heavy-atom distances for the
Hel2i disease positions (510, 517, 550) and the CARD2 position 109, to:
  * each N-terminal region of the autoinhibited duck structure 4A2W, mapped to human numbering
  * the bound RNA, across every ligand-bound human chain in the panel
and counts, for the duck interface, how many atom pairs each CARD-side residue makes with Hel2i,
so the dominant anchor of the interface can be named rather than guessed.
Output: results/hel2i_allele_split.tsv, results/duck_card_anchor_ranking.tsv
"""
import csv, collections, sys
import numpy as np
from Bio.PDB import NeighborSearch
from Bio.SeqUtils import seq1
from rigi_common import *
import importlib
vp = importlib.import_module("03_variant_placement")

POS = [109, 510, 517, 550]
REG = {n: (s, e) for n, s, e in vp.REG}
LIG = ["5E3H", "7JL1", "3ZD7", "4AY2", "5F9H", "5F9F", "7TNX", "8DVR", "8DVS", "7TO2", "6GPG", "9KU4"]
RNA = {"A", "C", "G", "U", "GTP", "GDP", "M7G", "UTP"}

def mind(ra, rb):
    return min(float(a - b) for a in ra if a.element != "H" for b in rb if b.element != "H")

def main():
    seq = canonical_seq()
    model, _ = load("4A2W")
    rows, anchors = [], collections.Counter()
    pairs_min = {}
    for ch in model:
        res = polymer_residues(ch)
        nums = sorted(res)
        dseq = "".join(res[n][0] for n in nums)
        mp, ident, _ = vp.map_to_human(dseq)
        h2d = {h: nums[i - 1] for h, (i, _) in mp.items()}
        # atom-pair counts per CARD-side residue against Hel2i, to rank the interface anchors
        s2, e2 = REG["Hel2i_region"]
        hel2i = [res[h2d[h]][1] for h in range(s2, e2 + 1) if h in h2d]
        hel_atoms = [a for r in hel2i for a in r if a.element != "H"]
        ns = NeighborSearch(hel_atoms)
        for h in list(range(1, REG["CARD2"][1] + 1)):
            if h not in h2d:
                continue
            r = res[h2d[h]][1]
            n = sum(len(ns.search(a.coord, 4.5)) for a in r if a.element != "H")
            if n:
                anchors[(ch.id, h, seq[h - 1])] += n
                d = mind(r, hel_atoms)
                pairs_min[(ch.id, h)] = min(pairs_min.get((ch.id, h), 99), d)
        for p in POS:
            if p not in h2d:
                continue
            r = res[h2d[p]][1]
            row = dict(position=p, aa=seq[p - 1], region=vp.region_of(p), chain_4A2W=ch.id,
                       duck_residue=f"{seq1(r.get_resname())}{h2d[p]}", duck_identity_to_human=round(ident, 3))
            for name in ("CARD1", "CARD2", "CARD-helicase_linker", "Hel2i_region"):
                s, e = REG[name]
                part = [res[h2d[h]][1] for h in range(s, e + 1) if h in h2d and abs(h - p) > 4]
                atoms = [a for rr in part for a in rr if a.element != "H"]
                row[f"min_dist_{name}_A"] = round(mind(r, atoms), 2) if atoms else ""
            rows.append(row)
    # RNA distances across the ligand panel
    rna_d = collections.defaultdict(list)
    for pid in LIG:
        m, _ = load(pid)
        chp = vp.best_chain(m)
        if chp is None:
            continue
        res = polymer_residues(chp)
        rna = [a for c in m for r in c for a in r if r.get_resname() in RNA and (c.id != chp.id or r.get_resname() in {"GTP", "GDP", "M7G", "UTP"}) and a.element != "H"]
        if not rna:
            continue
        for p in POS:
            if p in res:
                rna_d[p].append(mind(res[p][1], rna))
    for row in rows:
        v = rna_d.get(row["position"], [])
        row["rna_min_dist_median_A"] = round(float(np.median(v)), 2) if v else ""
        row["rna_min_dist_range_A"] = f"{min(v):.2f}-{max(v):.2f}" if v else ""
        row["n_chains_measured"] = len(v)
    with open(RES / "hel2i_allele_split.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), delimiter="\t"); w.writeheader(); w.writerows(rows)
    with open(RES / "duck_card_anchor_ranking.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["chain_4A2W", "human_position", "human_aa", "region", "atom_pairs_within_4.5A_of_Hel2i", "min_dist_to_Hel2i_A"])
        for (c, h, aa), n in anchors.most_common():
            w.writerow([c, h, aa, vp.region_of(h), n, round(pairs_min[(c, h)], 2)])
    for r in rows:
        print(r)
    print("top interface anchors:", anchors.most_common(5))
    return 0

def main_and_check():
    """Regenerate the tables, then assert RESULTS.md still quotes them correctly.

    Chained here so that anyone who reruns this script gets the consistency check for free:
    the figures in RESULTS.md and the TSVs they summarise can only drift if someone edits one
    side and runs nothing.
    """
    main()
    check = importlib.import_module("06_check_results_table")
    print("--- checking RESULTS.md against the regenerated tables")
    return check.main()

if __name__ == "__main__":
    sys.exit(main_and_check())
