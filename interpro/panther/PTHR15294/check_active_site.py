"""Check the six alignment columns and all member calls against PANTHER release 19.0.

Run from the repository root with `uv run python interpro/panther/PTHR15294/check_active_site.py`.
"""

from pathlib import Path

import yaml

from ai_gene_review.etl.panther_release import PantherRelease, embed_row


def main() -> None:
    path = Path(__file__).with_name("PTHR15294-active-site-comparison.yaml")
    comparison = yaml.safe_load(path.read_text())
    release = PantherRelease()
    if comparison["release"] != release.manifest()["release"]:
        raise ValueError("PANTHER database release differs from the comparison")

    family = comparison["family"].removeprefix("PANTHER:")
    tree = release.tree(family)
    alignment = release.alignment(family)
    sequences = release.sequences(family)
    reference = comparison["reference"].removeprefix("UniProtKB:")
    leaves = [key for key in tree.nodes if tree.is_leaf(key)]
    (anchor,) = [key for key in leaves if tree.leaf(key).accession == reference]
    positions = embed_row(alignment[anchor], sequences[tree.nodes[anchor].long_id])
    columns = {position: i for i, (position, mapped) in enumerate(positions) if mapped}
    indices = [columns[position] for position in comparison["positions"]]
    if [i + 1 for i in indices] != comparison["alignment_columns_one_based"]:
        raise ValueError("Anchor positions map to different alignment columns")

    observed = []
    for key in leaves:
        leaf = tree.leaf(key)
        residues = "".join(alignment[key][i] for i in indices)
        observed.append(dict(accession=leaf.accession, organism=leaf.organism,
                             node=tree.ptn_of[key], residues=residues))
    if observed != comparison["members"]:
        raise ValueError("Member identities or residue calls differ from the release tree")
    print(f"Verified {len(indices)} alignment columns across {len(observed)} leaves.")


if __name__ == "__main__":
    main()
