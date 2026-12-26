"""Place the zebrafish seed of the PAINT skeletal-system-development IBD in the tree.

The IBA rows for GO:0001501 cite ZFIN:ZDB-GENE-130530-599, which the PANTHER
release tables do not map to a leaf. This script asks UniProt which accessions
carry that ZFIN cross-reference, finds the one that is a leaf of PTHR46448, and
reports the common ancestor of all three seeds (human, mouse, zebrafish) and
its position relative to the PAINT node PTN001981572.

Run from the repository root (needs network and the PANTHER release cache):
    uv run python genes/human/PKDCC/PKDCC-bioinformatics/seed_placement.py
"""

from __future__ import annotations

from pathlib import Path

import requests
import yaml

from ai_gene_review.etl.panther_release import PantherRelease

HERE = Path(__file__).resolve().parent
FAMILY = "PTHR46448"
PAINT_NODE = "PTN001981572"
ZFIN_ID = "ZDB-GENE-130530-599"
OTHER_SEEDS = ["UniProtKB:Q504Y2", "UniProtKB:Q5RJI4"]


def main() -> None:
    release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
    tree = release.tree(FAMILY)
    if tree is None:
        raise ValueError(f"{FAMILY} missing")
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": f"xref:zfin-{ZFIN_ID}", "fields": "accession,gene_names", "format": "json"},
        timeout=60,
    )
    response.raise_for_status()
    hits = response.json()["results"]
    accessions = [h["primaryAccession"] for h in hits]
    genes = sorted({g["geneName"]["value"] for h in hits for g in h.get("genes", []) if "geneName" in g})
    zebrafish = [an for acc in accessions if (an := tree.find_leaf(f"UniProtKB:{acc}"))]
    leaves = [tree.find_leaf(s) for s in OTHER_SEEDS] + zebrafish
    if None in leaves or not zebrafish:
        raise ValueError("a seed is not a leaf of the tree")
    paint_an = tree.an_of[PAINT_NODE]
    paths = [tree.lineage(leaf) for leaf in leaves]
    common = [an for an in paths[0] if all(an in p for p in paths)]
    mrca = common[-1]
    node = tree.nodes[mrca]
    doc = {
        "zfin_id": f"ZFIN:{ZFIN_ID}",
        "uniprot_accessions_with_this_xref": accessions,
        "gene_names": genes,
        "leaf": [{"ptn": tree.ptn_of[an], "accession": tree.leaf(an).accession, "subfamily": tree.subfamily_of[an]} for an in zebrafish],
        "seed_mrca_all_three": {
            "ptn": tree.ptn_of[mrca],
            "event": str(getattr(node, "event", "")),
            "leaves_below": len(tree.leaves_below(mrca)),
            "subfamilies_below": sorted({tree.subfamily_of[an] for an in tree.leaves_below(mrca)}),
            "steps_below_paint_node": paths[0].index(mrca) - paths[0].index(paint_an),
        },
        "paint_node": {
            "ptn": PAINT_NODE,
            "leaves_below": len(tree.leaves_below(paint_an)),
            "leaves_outside_seed_mrca": [
                {"ptn": tree.ptn_of[an], "organism": tree.leaf(an).organism, "accession": tree.leaf(an).accession, "subfamily": tree.subfamily_of[an]}
                for an in tree.leaves_below(paint_an)
                if an not in tree.leaves_below(mrca)
            ],
        },
    }
    (HERE / "seed_placement.yaml").write_text(yaml.safe_dump(doc, sort_keys=False, width=140))
    print(yaml.safe_dump(doc, sort_keys=False, width=140))


if __name__ == "__main__":
    main()
