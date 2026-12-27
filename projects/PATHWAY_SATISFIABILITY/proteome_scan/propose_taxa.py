"""Propose a root taxon for every module that declares none.

A module with no ``context.taxa`` is tested against every proteome by ``scan.py``, which
is most of the noise in its near-complete lists. This script drafts a taxon for each from
the organisms of the proteins the module names: the lowest taxon that contains all of
them. That is a proposal for a curator, not an edit. The naming organisms say where a
module was curated, which can be narrower than where it applies (central metabolism
curated in human applies to bacteria), so each entry also lists the organisms and a
``basis``:

* ``SEVERAL_ORGANISMS`` - the named proteins come from two or more organisms, and the
  proposed taxon is their lowest common ancestor;
* ``ONE_ORGANISM``      - all named proteins come from one organism. Its lowest named clade
  above species is not inferable from the module; the organism is recorded as where the
  module was curated and no scope is proposed;
* ``NO_PROTEINS``       - the module names no UniProt accession.

Usage (from the repository root; needs network on first run)::

    uv run python projects/PATHWAY_SATISFIABILITY/proteome_scan/propose_taxa.py \
        -o projects/PATHWAY_SATISFIABILITY/proteome_scan/undeclared_taxa.yaml

UniProt answers are cached in the git-ignored ``.cache/proteome_scan``.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

import yaml

from ai_gene_review.module_logic import compile_module_file, iter_atoms

UNIPROT = "https://rest.uniprot.org/uniprotkb/search"
CACHE = Path(".cache/proteome_scan/organisms.json")
FIELDS = "accession,organism_id,organism_name,lineage_ids,lineage"
BATCH = 80

#: One taxon of a lineage: (NCBI taxon id, name).
Taxon = tuple[str, str]


def parse_lineage(ids: str, names: str) -> list[Taxon]:
    """Pair UniProt's ``lineage_ids`` and ``lineage`` cells, root first.

    >>> parse_lineage("131567 (no rank), 2 (domain)", "cellular organisms (no rank), Bacteria (domain)")
    [('131567', 'cellular organisms'), ('2', 'Bacteria')]
    """
    identifiers = [cell.split(" (")[0].strip() for cell in ids.split(", ") if cell.strip()]
    labels = [cell.rsplit(" (", 1)[0].strip() for cell in names.split(", ") if cell.strip()]
    return list(zip(identifiers, labels, strict=True))


def fetch_organisms(accessions: set[str]) -> dict[str, dict]:
    """Organism and lineage of each accession, from the cache or UniProt (obsolete ones are absent)."""
    known: dict[str, dict] = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    todo = sorted(accessions - known.keys())
    for start in range(0, len(todo), BATCH):
        batch = todo[start : start + BATCH]
        query = " OR ".join(f"accession:{a}" for a in batch)
        params = urllib.parse.urlencode({"query": query, "fields": FIELDS, "format": "tsv", "size": 500})
        with urllib.request.urlopen(f"{UNIPROT}?{params}", timeout=300) as response:
            rows = csv.DictReader(io.StringIO(response.read().decode()), delimiter="\t")
            found = {
                row["Entry"]: {
                    "organism": [row["Organism (ID)"], row["Organism"]],
                    "lineage": parse_lineage(row["Taxonomic lineage (Ids)"], row["Taxonomic lineage"]),
                }
                for row in rows
            }
        for accession in batch:
            known[accession] = found.get(accession, {})
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(known))
    return known


def common_ancestor(lineages: list[list[Taxon]]) -> Taxon | None:
    """The lowest taxon shared by every lineage (each given root first), or None.

    >>> a = [("1", "root"), ("2", "Bacteria"), ("1224", "Pseudomonadota")]
    >>> b = [("1", "root"), ("2", "Bacteria"), ("1239", "Bacillota")]
    >>> common_ancestor([a, b]), common_ancestor([a, a]), common_ancestor([])
    (('2', 'Bacteria'), ('1224', 'Pseudomonadota'), None)
    """
    shared = None
    for level in zip(*lineages, strict=False):
        if len({tuple(taxon) for taxon in level}) != 1:
            break
        shared = tuple(level[0])
    return shared  # type: ignore[return-value]


def propose(accessions: set[str], organisms: dict[str, dict]) -> dict:
    """The proposal for one module from the accessions it names."""
    resolved = {a: organisms[a] for a in sorted(accessions) if organisms.get(a)}
    counts = Counter(tuple(entry["organism"]) for entry in resolved.values())
    result: dict = {
        "named_proteins": len(accessions),
        "unresolved_accessions": sorted(accessions - resolved.keys()),
        "organisms": [
            {"id": f"NCBITaxon:{taxon}", "label": name, "proteins": n} for (taxon, name), n in counts.most_common()
        ],
    }
    if not resolved:
        return {"basis": "NO_PROTEINS", **result}
    if len(counts) == 1:
        return {"basis": "ONE_ORGANISM", **result}
    # A lineage stops above the organism itself, so add the organism as its last element.
    lineages = [[*entry["lineage"], tuple(entry["organism"])] for entry in resolved.values()]
    ancestor = common_ancestor(lineages)
    proposed = {"id": f"NCBITaxon:{ancestor[0]}", "label": ancestor[1]} if ancestor else None
    return {"basis": "SEVERAL_ORGANISMS", "proposed_taxon": proposed, **result}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--modules", type=Path, default=Path("modules"))
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args(argv)
    named: dict[str, set[str]] = {}
    for path in sorted(args.modules.glob("*.yaml")):
        document = yaml.safe_load(path.read_text())
        if (document["module"].get("context") or {}).get("taxa"):
            continue
        atoms = iter_atoms(compile_module_file(path))
        named[path.stem] = {accession.split("-")[0] for atom in atoms for accession in atom.uniprots}
    organisms = fetch_organisms(set().union(*named.values()))
    proposals = {stem: {"status": "PROPOSED", **propose(accessions, organisms)} for stem, accessions in named.items()}
    summary = {
        "modules_without_root_taxon": len(proposals),
        "by_basis": dict(Counter(p["basis"] for p in proposals.values())),
        "by_proposed_taxon": dict(
            Counter(p["proposed_taxon"]["label"] for p in proposals.values() if p.get("proposed_taxon")).most_common()
        ),
    }
    args.output.write_text(yaml.safe_dump({"summary": summary, "modules": proposals}, sort_keys=False, width=120))
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
