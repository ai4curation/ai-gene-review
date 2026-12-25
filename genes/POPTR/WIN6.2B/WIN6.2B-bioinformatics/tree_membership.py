# /// script
# requires-python = ">=3.10"
# ///
"""Which PTHR22595 leaves descend from the two PAINT nodes, and where the inactive
chitinase-like members sit.

Needs the local PANTHER 19.0 release database (`just fetch-panther-release`), which is
git-ignored; prints a notice and exits 0 when it is absent.
Run: uv run python tree_membership.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease  # noqa: E402

if not DEFAULT_DB.exists():
    print(f"No PANTHER release database at {DEFAULT_DB}; run `just fetch-panther-release`.")
    raise SystemExit(0)

FAMILY = "PTHR22595"
NODES = {"PTN001097717": "GO:0004568 IBD (Embryophyta)", "PTN000502826": "GO:0050832 IBD (Magnoliophyta)"}
SEED_MRCA = {"PTN001097717": "PTN008580049", "PTN000502826": "PTN007703756"}
# UniProt entries in this family whose own RecName says the protein is inactive or
# chitinase-like, read from interpro/panther/PTHR22595/PTHR22595-entries.csv.
INACTIVE = {"O24654": "Inactive endochitinase At2g43600 (ARATH)",
            "Q8GUD7": "Probable inactive chitinase-like protein LaCIC (HEVBR)",
            "Q949H3": "Inactive chitinase-like protein 1 (HEVBR)",
            "W0IWL0": "Inactive chitinase-like protein 2 (HEVBR)",
            "Q9MA41": "Chitinase-like protein 1 / CTL1 (ARATH)",
            "Q9LSP9": "Chitinase-like protein 2 / CTL2 (ARATH)"}
REVIEWED = {"P29023": "CHIB (MAIZE)", "P16061": "WIN8", "P16579": "WIN6", "P29031": "WIN6.2B",
            "P29032": "WIN6.2C"}

rel = PantherRelease()
tree = rel.tree(FAMILY)


def an_of(ptn: str) -> str:
    located = rel.locate_node(ptn)
    assert located and located[0] == FAMILY, (ptn, located)
    return located[1]


def leaf_accessions(an: str) -> dict[str, str]:
    out = {}
    for leaf_an in tree.leaves_below(an):
        leaf = tree.leaf(leaf_an)
        if leaf and leaf.accession:
            out[leaf.accession] = leaf_an
    return out


print(f"# PTHR22595 in PANTHER {rel.manifest().get('panther_release', '19.0')}: "
      f"{len(tree.leaves_below(tree.root))} leaves\n")
for ptn, label in NODES.items():
    an = an_of(ptn)
    below = leaf_accessions(an)
    mrca_an = an_of(SEED_MRCA[ptn])
    below_mrca = leaf_accessions(mrca_an)
    print(f"## {ptn} -- {label}\n")
    print(f"{len(tree.leaves_below(an))} leaves below the PAINT node; "
          f"{len(tree.leaves_below(mrca_an))} below the seeds' common ancestor {SEED_MRCA[ptn]}.")
    for acc, name in {**REVIEWED, **INACTIVE}.items():
        where = ("below the node, and below the seed clade" if acc in below_mrca else
                 "below the node, outside the seed clade" if acc in below else "not below the node")
        print(f"- {acc} {name}: {where}.")
    print()


# Where At2g43600 sits: the smallest clades between it and the GO:0004568 IBD node,
# so a pruning request can name a node rather than guess one.
TARGET = "O24654"
leaf_an = next(a for a in tree.leaves_below(an_of("PTN001097717"))
               if (leaf := tree.leaf(a)) and leaf.accession == TARGET)
print("## Lineage of O24654 (Inactive endochitinase At2g43600)\n")
print("| node | PTN | event | taxon/after | leaves below | UniProt accessions below |")
print("|---|---|---|---|---|---|")
for node_an in tree.lineage(leaf_an):
    node = tree.nodes[node_an]
    ptn = tree.ptn_of.get(node_an)
    below = leaf_accessions(node_an)
    if len(tree.leaves_below(node_an)) > 24:
        continue
    print(f"| {node_an} | {ptn or '-'} | {node.event} | {node.taxon or '-'} | "
          f"{len(tree.leaves_below(node_an))} | {' '.join(sorted(below)) or '-'} |")
