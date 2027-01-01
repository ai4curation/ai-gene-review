"""Does SLC26A7 belong inside the prestin (SLC26A5) clade, as PANTHER 19.0 node PTN002624492 implies?

PANTHER groups tetrapod prestin with SLC26A7 to the exclusion of teleost prestin. This compares the
maximum-likelihood tree with the same tree after moving SLC26A7 to the PANTHER position. Writes results/a7_placement.txt.
"""
import pathlib, re, subprocess, sys, tempfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
from io import StringIO
from Bio import Phylo
from Bio.Phylo.Newick import Clade
from sequence_determinants import HERE, OUT, align, identity, read

EXTRA = {"A7_mouse": "Q8R2Z3", "A7_platypus": "A0A6I8N7I7", "A7_chick": "A0A8V0YGT0", "A7_anole": "G1KBS4",
         "A7_xenopus": "A0A8J0QPN0", "A6_mouse": "Q8CIW6"}
FISH = ("Danio_rerio", "Oryzias_latipes", "Salmo_salar", "Takifugu_rubripes", "Gasterosteus_aculeatus", "Esox_lucius")


def fetch(item):
    k, a = item
    t = urllib.request.urlopen(f"https://rest.uniprot.org/uniprotkb/{a}.fasta", timeout=60).read().decode()
    return k, "".join(t.split("\n")[1:])


def ml_tree(aln):
    """Unconstrained ML search (VeryFastTree, LG+gamma) used only to propose the topology."""
    r = subprocess.run([sys.executable, "-c", f"import veryfasttree;print(veryfasttree.run(alignment={aln!r},lg=True,gamma=True,threads=2))"],
                       capture_output=True, text=True, check=True)
    return [l for l in (r.stdout + r.stderr).split("\n") if l.startswith("(")][-1]


def lnl(aln, newick):
    """Log-likelihood of a fixed topology under LG+F+G4 with branch lengths optimised (IQ-TREE)."""
    from cogent3 import load_aligned_seqs, make_tree
    from piqtree import fit_tree
    fit = fit_tree(load_aligned_seqs(aln, moltype="protein"), make_tree(newick), "LG+F+G4", num_threads=4)
    return float(fit.params["lnL"])


def main():
    seqs = {k.split("|")[0]: s for k, s in read(HERE / "data/panel.fasta").items()}
    seqs["A7_human"] = seqs.pop("A7")
    for k, s in read(HERE / "data/orthologs.fasta").items():
        c, _, org = k.split("|")
        if c == "teleost" and org in FISH:
            seqs[f"A5_fish_{org}"] = s
        if c == "amphibian":
            # Labelled by clade, not by order: the set includes caecilians (Geotrypetes,
            # Microcaecilia) as well as frogs.
            seqs[f"A5_amph_{org}"] = s
    seqs.pop("A5_zfish", None)
    with ThreadPoolExecutor(6) as ex:
        seqs.update(dict(ex.map(fetch, EXTRA.items())))
    A = align(seqs)
    keep = [i for i in range(len(next(iter(A.values())))) if sum(A[k][i] == "-" for k in A) / len(A) <= 0.2]
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "a.fa").write_text("".join(f">{k}\n{''.join(A[k][i] for i in keep)}\n" for k in A))
    fish = [k for k in A if k.startswith("A5_fish")]
    tetra_a5 = [k for k in A if k.startswith("A5_") and k not in fish]
    a7 = [k for k in A if k.startswith("A7")]
    free = ml_tree(str(tmp / "a.fa"))
    # PANTHER topology: move the SLC26A7 clade so that it is sister to tetrapod prestin, leaving fish
    # prestin outside. Both topologies are then scored the same way (fixed topology, optimised lengths).
    best = Phylo.read(StringIO(free), "newick")
    moved = Phylo.read(StringIO(free), "newick")
    for t in (moved,):
        t.root_with_outgroup("SUL1_yeast")
        a7_clade = t.common_ancestor(a7)
        assert {x.name for x in a7_clade.get_terminals()} == set(a7), "SLC26A7 not monophyletic"
        parent = t.get_path(a7_clade)[-2]
        parent.clades.remove(a7_clade)
        target = t.common_ancestor(tetra_a5)
        assert {x.name for x in target.get_terminals()} == set(tetra_a5), "tetrapod prestin not monophyletic"
        up = t.get_path(target)[-2]
        up.clades.remove(target)
        a7_clade.branch_length = 0.5
        up.clades.append(Clade(branch_length=0.1, clades=[target, a7_clade]))
        for c in t.get_nonterminals():
            c.confidence = None
            while len(c.clades) == 1:
                only = c.clades[0]
                c.clades, c.name = only.clades, only.name
                c.branch_length = (c.branch_length or 0) + (only.branch_length or 0)
    for c in best.get_nonterminals():
        c.confidence = None
    Phylo.write(best, tmp / "best.nwk", "newick")
    Phylo.write(moved, tmp / "moved.nwk", "newick")
    lf = lnl(str(tmp / "a.fa"), (tmp / "best.nwk").read_text().strip())
    lc = lnl(str(tmp / "a.fa"), (tmp / "moved.nwk").read_text().strip())
    out = [f"sequences {len(A)} ({len(tetra_a5)} tetrapod prestin, {len(fish)} teleost prestin, {len(a7)} SLC26A7); columns {len(keep)}",
           f"mean identity teleost prestin vs tetrapod prestin: {sum(identity(A[x], A[y]) for x in fish for y in tetra_a5)/len(fish)/len(tetra_a5):.1f}%",
           f"mean identity SLC26A7 vs tetrapod prestin:         {sum(identity(A[x], A[y]) for x in a7 for y in tetra_a5)/len(a7)/len(tetra_a5):.1f}%",
           f"ML topology       lnL {lf:.1f}", f"PANTHER grouping  lnL {lc:.1f}   (difference {lf-lc:.1f} log units)",
           "", "unconstrained tree (SH-like supports):", free]
    (OUT / "a7_placement.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
