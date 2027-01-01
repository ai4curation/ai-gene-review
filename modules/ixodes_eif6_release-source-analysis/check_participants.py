"""Compare the tick UniProt family members with experimental comparators in PANTHER 19.

From the project root, after just fetch-panther-release:
    uv run python modules/ixodes_eif6_release-source-analysis/check_participants.py
"""

import csv
import sys

import requests

from ai_gene_review.etl.panther_release import PantherRelease


# Human release factors and the Dictyostelium antiassociation factor in PMID:26479198.
COMPARATORS = {"PTHR10784": "Q551M2", "PTHR10927": "Q9Y3A5", "PTHR42908": "Q7Z2Z2"}

def gtpase_placement(accession):
    """Return the PANTHER WITH/FROM node on the exact GTPase annotation."""
    response = requests.get(
        "https://www.ebi.ac.uk/QuickGO/services/annotation/search",
        params={"geneProductId": f"UniProtKB:{accession}", "goId": "GO:0003924",
                "goUsage": "exact", "limit": 100},
        headers={"Accept": "application/json"},
        timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    if data["numberOfHits"] != len(data["results"]):
        raise ValueError(f"Incomplete QuickGO response for {accession}")
    nodes = {
        xref["id"]
        for row in data["results"]
        for group in row.get("withFrom") or []
        for xref in group["connectedXrefs"]
        if xref["db"] == "PANTHER" and xref["id"].startswith("PTN")
    }
    if len(nodes) != 1:
        raise ValueError(f"Expected one PANTHER placement for {accession}, found {sorted(nodes)}")
    return nodes.pop()


def main():
    families = " OR ".join(f"xref:panther-{family}" for family in COMPARATORS)
    response = requests.get("https://rest.uniprot.org/uniprotkb/search", timeout=60,
                            params={"query": f"organism_id:6945 AND ({families})", "format": "json",
                                    "fields": "accession,gene_names,protein_name,sequence,xref_panther",
                                    "size": 500})
    response.raise_for_status()
    records = response.json()["results"]
    if len(records) != int(response.headers["x-total-results"]):
        raise ValueError("Incomplete UniProt search")
    release = PantherRelease()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["accession", "gene", "protein_name", "length", "family", "tick_reference_node",
                  "tick_reference_member", "N_terminal_matches/reference_length", "comparator",
                  "shared_node", "event", "duplications_toward_comparator", "below_EFL1_assembly_gain"])
    for r in sorted(records, key=lambda row: row["primaryAccession"]):
        acc = r["primaryAccession"]
        seq = r["sequence"]["value"]
        matched_families = {
            xref["id"] for xref in r.get("uniProtKBCrossReferences", [])
            if xref["database"] == "PANTHER" and xref["id"] in COMPARATORS
        }
        if len(matched_families) != 1:
            raise ValueError(f"Expected one PANTHER comparator family for {acc}, found {sorted(matched_families)}")
        family = matched_families.pop()
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"Missing tree for {family}")
        matches = "-"
        if family == "PTHR42908":
            node = tree.an_of[gtpase_placement(acc)]
        else:
            # These two families each have exactly one tick reference leaf. Compare its
            # entire sequence to the same-length N-terminal region of the current record.
            tick_leaves = [n for n in tree.nodes if tree.nodes[n].long_id.startswith("IXOSC|")]
            if len(tick_leaves) != 1:
                raise ValueError(f"Expected one Ixodes leaf in {family} for {acc}, found {len(tick_leaves)}")
            node = tick_leaves[0]
            ref = release.sequences(family)[tree.nodes[node].long_id]
            if len(ref) > len(seq):
                raise ValueError(f"Longer reference for {acc}; recheck coverage")
            identical = sum(a == b for a, b in zip(ref, seq))
            matches = f"{identical}/{len(ref)}"
        donor = COMPARATORS[family]
        donor_leaf = tree.find_leaf(f"UniProtKB:{donor}")
        if donor_leaf is None:
            raise ValueError(f"Missing comparator {donor}")
        ancestor = tree.mrca(node, donor_leaf)
        duplications = [tree.ptn_of[n] for n in tree.path(ancestor, donor_leaf)
                        if tree.nodes[n].event == "DUPLICATION"]
        below_gain = (tree.is_ancestor(tree.an_of["PTN000562912"], node)
                      if family == "PTHR42908" else "-")
        out.writerow([acc, r["genes"][0]["geneName"]["value"],
                      r["proteinDescription"]["recommendedName"]["fullName"]["value"], len(seq),
                      family, tree.ptn_of[node], tree.nodes[node].long_id or "internal", matches,
                      donor, tree.ptn_of[ancestor], tree.nodes[ancestor].event,
                      ",".join(duplications) or "-", below_gain])


if __name__ == "__main__":
    main()
