"""Report PANTHER 19.0 placements and PDBe mappings used to review PTHR46545.

Run from the repository root after `just fetch-panther-release`. The result
is printed to stdout so a new run can be compared with family.tsv.
"""

import csv
from io import StringIO
from pathlib import Path

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree

from ai_gene_review.etl.panther_release import PantherRelease, pairwise_alignment_stats

FAMILY = "PTHR46545"
REFERENCE = {FAMILY: "Q96E66", "PTHR15140": "Q5QJ74"}


def emit(*fields):
    print(*fields, sep="\t")


def placements(release):
    directory = Path(__file__).parent
    with (directory / f"{FAMILY}-entries.csv").open() as stream:
        inventory = {row["id"]: row["subfamily"] for row in csv.DictReader(stream)}
    # Add the axoneme seed and the human TBCE donor to the reviewed inventory.
    for accession in sorted(set(inventory) | {"Q580G7", "Q15813"}):
        locations = release.locate_accession(accession)
        if not locations:
            emit("release 19.0", accession, "absent from tree bundle")
        for family, leaf in locations:
            tree = release.tree(family)
            alignment = release.alignment(family)
            reference = REFERENCE[family]
            ref_leaf = next(n for f, n in release.locate_accession(reference) if f == family)
            stats = pairwise_alignment_stats(alignment[ref_leaf], alignment[leaf])
            length = len(release.sequences(family)[tree.nodes[leaf].long_id])
            emit("release 19.0", accession, tree.leaf(leaf).organism, tree.subfamily_of[leaf],
                 tree.ptn_of[leaf], f"length {length}", f"aligned to {reference} {stats.aligned}",
                 f"identical {stats.identical}")

            signature = inventory.get(accession)
            if signature and signature != tree.subfamily_of[leaf]:
                emit("PAINT scope", accession, "InterPro signature", signature,
                     "PANTHER 19.0 tree subfamily used", tree.subfamily_of[leaf])

    tree = release.tree(FAMILY)
    human, bovine = [next(leaf for family, leaf in release.locate_accession(accession) if family == FAMILY)
                     for accession in ("Q96E66", "Q5EAD8")]
    ancestor = tree.mrca(human, bovine)
    emit("orthology", "Q96E66", "Q5EAD8", tree.ptn_of[ancestor],
         tree.nodes[ancestor].event, tree.nodes[ancestor].taxon)

    for ptn in ("PTN000493874", "PTN001031924"):
        family, node = release.locate_node(ptn)
        tree = release.tree(family)
        leaves = tree.leaves_below(node)
        emit("node", ptn, family, tree.nodes[node].event, tree.nodes[node].taxon,
             f"leaves {len(leaves)}", f"subfamilies {len({tree.subfamily_of[n] for n in leaves})}")


def signature_matches():
    for accession in ("Q96E66", "Q5QJ74"):
        url = f"https://www.ebi.ac.uk/interpro/api/entry/panther/{FAMILY}/protein/uniprot/{accession}/"
        response = requests.get(url, timeout=45)
        if response.status_code == 404:
            response = requests.get(url, params={"format": "json"}, timeout=45)
        response.raise_for_status()
        for entry in response.json()["proteins"]:
            for match in entry["entry_protein_locations"]:
                for fragment in match["fragments"]:
                    emit("InterPro", accession, match["model"], f"{fragment['start']}..{fragment['end']}",
                         f"protein length {entry['protein_length']}")


def structures():
    for entry, accession in (("9fqr", "Q5EAD8"), ("9e5c", "Q580G7")):
        url = "https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/" + entry
        response = requests.get(url, timeout=45)
        response.raise_for_status()
        mappings = response.json()[entry]["UniProt"][accession]["mappings"]
        for row in mappings:
            emit("PDBe", entry.upper(), accession, f"entity {row['entity_id']}",
                 f"author chain {row['chain_id']}", f"label asym {row['struct_asym_id']}")


def doublet_contacts():
    """Count LRRC51 C-alpha positions near each tubulin chain in the bovine model."""
    url = "https://www.ebi.ac.uk/pdbe/model-server/v1/9fqr/residueSurroundings"
    response = requests.get(url, params={"auth_asym_id": "H3", "radius": 10, "encoding": "cif"}, timeout=90)
    response.raise_for_status()
    model = MMCIF2Dict(StringIO(response.text))
    molecules = dict(zip(model["_entity.id"], model["_entity.pdbx_description"]))
    atom = np.array(model["_atom_site.label_atom_id"])
    chain = np.array(model["_atom_site.auth_asym_id"])
    entity = np.array(model["_atom_site.label_entity_id"])
    xyz = np.array([model["_atom_site.Cartn_" + axis] for axis in "xyz"], dtype=float).T
    lrrc51 = xyz[(atom == "CA") & (chain == "H3")]
    assert len(lrrc51) > 0
    for name in sorted(set(chain)):
        mask = (atom == "CA") & (chain == name)
        if not mask.any():
            continue
        molecule = molecules[entity[mask][0]]
        if not molecule.startswith("Tubulin "):
            continue
        distances, _ = cKDTree(xyz[mask]).query(lrrc51)
        count = int((distances <= 10).sum())
        if count:
            emit("9FQR C-alpha", "LRRC51 H3", molecule, f"chain {name}",
                 f"LRRC51 positions within 10 A {count}", f"nearest {distances.min():.1f} A")


if __name__ == "__main__":
    placements(PantherRelease())
    signature_matches()
    structures()
    doublet_contacts()
