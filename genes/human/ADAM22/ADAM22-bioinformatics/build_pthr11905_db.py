#!/usr/bin/env python3
"""Build a pinned, explicitly partial PANTHER 19 database for native --db.

Prepared for coordinator review; not executed by the author. Network bodies stay
in RAM. Only the requested new SQLite file is written. Never uses the release
archive, default release cache, taxon filters, invented node IDs, or an installer.
The MSA service permutes rows: gate its complete PTN->sequence map canonically.
Only ADAM22 has a full sequence independently verified here; other leaves' full
sequences are intentionally absent, rather than inferred from an alignment.
"""
from __future__ import annotations

import argparse
import datetime
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sqlite3
import sys
import urllib.request

sys.dont_write_bytecode = True
FAMILY = "PTHR11905"
RELEASE = "19.0"
SOURCE_COMMIT = "f95d5bebc95e77f091dab82d92d6cda2829e9b17"
CODE_HASHES = {
    "src/ai_gene_review/etl/panther_release.py": "0bca9dc8945702f51d1613c9907ca5beb61dfc31354185a46ce45e73bf5fcd71",
    "src/ai_gene_review/etl/panther_families.py": "4221f48257aa80d7b9df9b7d175400d9f64c3eab18ab47759e926b98948cb779",
    "src/ai_gene_review/etl/gene_phylo.py": "0e8d238e08c4fecf425542126d0b851da1d599c13f3c66316058a1b59759f4be",
}
TREE_URL = "https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11905"
MSA_URL = "https://www.pantherdb.org/services/oai/pantherdb/familymsa?family=PTHR11905"
TREE_SHA = "a08d305440df1a221e4d5b01601e1428326ff5a0e9e293d37bfadccff9a3e978"
MSA_MAP_SHA = "2cfd7e009fe244849ddc612b89aa03cbb3ab96ad0d3865c040ae912f3d8e5323"
MAPPING_SHA = "03ad195b42a48ff2fb0caadd337bf2c98464382855618c1f14fe2869b3d6bf3f"
UNIPROT_SHA = "a9fc2641586ad79429ffbc55b9d1d47d826620df7f5a84444390b6f4f802cbf0"
TARGET = "PTN002484297"
TARGET_SEQUENCE_SHA = "4f08e186b2743d412215540f4cfcd5267f790cadbc347fc0ee4ba765ef66fc6d"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def fetch(url, expected_bytes):
    # Official API requests must be sequential. This helper has no retry loop.
    request = urllib.request.Request(url, headers={
        "User-Agent": "ai-gene-review PTHR11905 provenance adapter",
        "Accept": "application/json",
    })
    with urllib.request.urlopen(request, timeout=60) as response:
        require(response.status == 200 and response.url == url, "Unexpected response/redirect")
        raw = response.read(10_000_001)
    require(len(raw) == expected_bytes, "Source size changed; investigate, do not silently repin")
    data = json.loads(raw)["search"]
    require(data.get("product") == {"source": "PANTHERDB", "version": 19}, "Release/source mismatch")
    return data, {"url": url, "bytes": len(raw), "raw_sha256": sha_bytes(raw)}


def children(node):
    value = node.get("children", {}).get("annotation_node", [])
    return [value] if isinstance(value, dict) else value


def prepare(args):
    root = args.root.resolve(strict=True)
    output = args.output.absolute()
    require(output.parent.is_dir(), "Output parent must already exist")
    require(not output.exists() and not output.is_symlink(), "Refusing existing output")
    require("PTHR11905" in output.name and "single-family" in output.name,
            "Output name must explicitly identify PTHR11905 and single-family")
    require(output.resolve() != root / ".cache/panther_release/PANTHER19.0.sqlite",
            "Never replace the default release cache")
    for relative, expected in CODE_HASHES.items():
        require(sha_file(root / relative) == expected, "Native code drift: " + relative)
    sys.path.insert(0, str(root / "src"))
    from ai_gene_review.etl import panther_release as native
    require(Path(native.__file__).resolve() == root / "src/ai_gene_review/etl/panther_release.py",
            "Imported native code from the wrong checkout")
    require(native.PANTHER_RELEASE == RELEASE, "Native release mismatch")
    from ai_gene_review.etl.gene_phylo import read_iba_rows

    mapping_path = args.mapping.resolve(strict=True)
    require(sha_file(mapping_path) == MAPPING_SHA, "Retained mapping source changed")
    with gzip.open(mapping_path, "rt") as handle:
        selected = [line for line in handle if line.startswith(FAMILY + ":")]
    table = native.parse_node_table(selected)[FAMILY]
    require(len(table) == 1042, "Unexpected native node-table count")
    ptn_to_an = {ptn: an for an, (ptn, _) in table.items()}
    require(len(ptn_to_an) == 1042, "Duplicate PTN mapping")
    require(all(re.fullmatch(r"AN\d+", an) for an in table), "Malformed AN")

    tree_data, tree_receipt = fetch(TREE_URL, 6_308_210)
    require(tree_receipt["raw_sha256"] == TREE_SHA, "Tree source hash changed")
    require(tree_data.get("parameters", {}).get("family") == FAMILY, "Wrong tree family")
    msa_data, msa_receipt = fetch(MSA_URL, 6_482_465)
    sequence_info = msa_data["MSA_list"]["sequence_info"]
    require(isinstance(sequence_info, list) and len(sequence_info) == 1042, "MSA row count changed")
    rows = {row["persistent_id"]: row["sequence"] for row in sequence_info}
    require(len(rows) == len(sequence_info), "Duplicate MSA PTNs")
    require(sha_bytes(canonical(rows)) == MSA_MAP_SHA, "MSA semantic source hash changed")
    msa_receipt["canonical_ptn_sequence_map_sha256"] = MSA_MAP_SHA
    msa_receipt["canonicalization"] = "json.dumps(PTN-to-sequence dict,sort_keys=True,separators=(',',':'),ensure_ascii=True), UTF-8"

    root_node = tree_data["tree_topology"]["annotation_node"]
    nodes, parents = {}, {}
    stack = [(root_node, None)]
    while stack:
        node, parent = stack.pop()
        ptn = node["persistent_id"]
        require(ptn not in nodes, "Repeated tree PTN")
        nodes[ptn], parents[ptn] = node, parent
        stack.extend((child, ptn) for child in children(node))
    require(set(nodes) == set(rows) == set(ptn_to_an), "Incomplete or mismatched PTN mapping")
    iba_rows = read_iba_rows(root / "genes/human/ADAM22/ADAM22-goa.tsv")
    require(iba_rows and all(row.nodes and set(row.nodes) <= set(ptn_to_an) for row in iba_rows),
            "ADAM22 has an IBA outside this subset; do not misreport it as absent from the release")
    leaves = {ptn: node for ptn, node in nodes.items() if not children(node)}
    require(len(nodes) == 1042 and len(leaves) == 570, "Tree dimensions changed")
    require(root_node["persistent_id"] == "PTN000224844", "Wrong root")
    require(ptn_to_an[TARGET] == "AN24", "Target AN changed")
    require(leaves[TARGET]["node_name"] == "HUMAN|HGNC=201|UniProtKB=Q9P0K1", "Wrong target leaf")
    require(all(node.get("tree_node_type") == "LEAF" and node.get("node_name")
                for node in leaves.values()), "Missing leaf identities")
    leaf_ids = [node["node_name"] for node in leaves.values()]
    require(len(set(leaf_ids)) == 570, "Duplicate leaf identities")
    require(all(re.fullmatch(r"[A-Za-z.\-]+", seq) and len(seq) == 6128 for seq in rows.values()),
            "Malformed A2M rows")
    match_columns = []
    for index in range(6128):
        column = [seq[index] for seq in rows.values()]
        match = all(char.isupper() or char == "-" for char in column)
        insert = all(char.islower() or char == "." for char in column)
        require(match != insert, "Mixed/ambiguous match and insertion column")
        if match:
            match_columns.append(index)
    require(len(match_columns) == 504, "Model match-column count changed")

    # Re-encode verified topology into the native NHX form, retaining every node,
    # branch length, event, taxon, leaf long-id and official PTN-to-AN mapping.
    event_codes = {"SPECIATION": "0>1", "DUPLICATION": "1>0", "HORIZONTAL_TRANSFER": "0>0"}
    def encode(node):
        ptn = node["persistent_id"]
        an = ptn_to_an[ptn]
        branch = node.get("branch_length")
        require(isinstance(branch, (int, float)) and math.isfinite(branch), "Missing/non-finite branch")
        suffix = ":" + repr(branch)
        kids = children(node)
        if not kids:
            return an + suffix
        event = node.get("event_type")
        require(event in event_codes, "Unsupported internal event: " + str(event))
        attrs = ["Ev=" + event_codes[event], "ID=" + an]
        if event == "SPECIATION":
            taxon = node.get("species", "")
            require(taxon and not any(char in taxon for char in ":[];\n\r"), "Unsafe/missing taxon")
            attrs.append("S=" + taxon)
        return "(" + ",".join(encode(child) for child in kids) + ")" + suffix + "[&&NHX:" + ":".join(attrs) + "]"
    tree_text = encode(root_node) + ";\n" + "".join(
        ptn_to_an[ptn] + ":" + leaves[ptn]["node_name"] + ";\n" for ptn in sorted(leaves))
    parsed = native.parse_tree(tree_text)
    require(set(parsed) == set(table), "Native tree round-trip lost nodes")
    for ptn, node in nodes.items():
        actual = parsed[ptn_to_an[ptn]]
        kids = children(node)
        require(actual.parent == (ptn_to_an[parents[ptn]] if parents[ptn] else None), "Parent drift")
        require(actual.children == tuple(ptn_to_an[c["persistent_id"]] for c in kids), "Child/order drift")
        require(actual.branch_length == node["branch_length"], "Branch length drift")
        require(actual.event == (node["event_type"] if kids else "LEAF"), "Event drift")
        require(actual.taxon == (node["species"] if kids and node["event_type"] == "SPECIATION" else ""), "Taxon drift")
        require(actual.long_id == ("" if kids else node["node_name"]), "Leaf identity drift")
    tree = native.FamilyTree.build(FAMILY, parsed, table)
    require(tree.ptn_of[tree.root] == "PTN000224844", "Native root mapping drift")

    match_rows = {ptn_to_an[ptn]: "".join(rows[ptn][i] for i in match_columns) for ptn in leaves}
    msa_text = "".join(">" + an + "\n" + match_rows[an] + "\n" for an in sorted(match_rows))
    require(native.parse_fasta(msa_text) == match_rows, "Native MSA round-trip drift")
    uniprot_path = root / "genes/human/ADAM22/ADAM22-uniprot.txt"
    require(sha_file(uniprot_path) == UNIPROT_SHA, "Retained target UniProt record changed")
    section = uniprot_path.read_text().split("\nSQ   ", 1)[1].split("\n", 1)[1].split("//", 1)[0]
    uniprot_sequence = "".join(re.findall(r"[A-Z]+", section))
    target_sequence = re.sub(r"[.\-]", "", rows[TARGET]).upper()
    require(target_sequence == uniprot_sequence and len(target_sequence) == 906, "Target full-sequence mismatch")
    require(sha_bytes(target_sequence.encode()) == TARGET_SEQUENCE_SHA, "Target sequence hash mismatch")
    require(native.embed_row(match_rows[ptn_to_an[TARGET]], target_sequence) is not None, "Target embedding failed")
    sequence_text = ">" + leaves[TARGET]["node_name"] + "\n" + target_sequence + "\n"

    manifest = {
        "release": RELEASE, "database_scope": "single-family subset, not full release",
        "family_scope": FAMILY, "families": "1", "alignments": "1", "nodes": "1042", "leaves": "570",
        "target_iba_rows_covered": str(len(iba_rows)),
        "source": TREE_URL, "tree_source_sha256": TREE_SHA,
        "msa_source": MSA_URL, "msa_source_raw_sha256": msa_receipt["raw_sha256"],
        "msa_source_canonical_sha256": MSA_MAP_SHA,
        "mapping_source": str(mapping_path), "mapping_source_sha256": MAPPING_SHA,
        "mapping_git_revision": "not Git-tracked; retained immutable cache pinned by SHA256",
        "native_code_git_revision": SOURCE_COMMIT,
        "native_code_hashes": json.dumps(CODE_HASHES, sort_keys=True),
        "alignment_scope": "570 extant leaf rows; 504 A2M model match columns; 472 ancestral rows omitted",
        "sequence_scope": "only Q9P0K1; API ungapped sequence equals independently pinned UniProt record",
        "sequence_count": "1", "sequence_uniprot_sha256": UNIPROT_SHA,
        "aliases": "0", "source_last_modified": "",
        "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "adapter_sha256": sha_file(Path(__file__)),
    }
    con = sqlite3.connect(":memory:")
    con.executescript(native._SCHEMA)
    native._store(con, FAMILY, "tree", tree_text)
    native._store(con, FAMILY, "msa", msa_text)
    native._store(con, FAMILY, "sequences", sequence_text)
    con.executemany("INSERT INTO node VALUES (?,?,?,?)", [(ptn, FAMILY, an, sf) for an, (ptn, sf) in table.items()])
    leaf_records = [(native.parse_long_id(node["node_name"]).accession, FAMILY, ptn_to_an[ptn]) for ptn, node in leaves.items()]
    require(all(row[0] for row in leaf_records), "Missing leaf accessions")
    con.executemany("INSERT INTO leaf VALUES (?,?,?)", leaf_records)
    con.executemany("INSERT INTO meta VALUES (?,?)", manifest.items())
    con.executescript(native._INDEXES)
    con.commit()
    require(con.execute("PRAGMA integrity_check").fetchone() == ("ok",), "In-memory DB integrity failed")
    projected_bytes = con.execute("PRAGMA page_count").fetchone()[0] * con.execute("PRAGMA page_size").fetchone()[0]
    require(projected_bytes < 5_000_000, "Unexpected subset database size")
    # The only filesystem mutation: exclusive creation of this new, named output.
    descriptor = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    os.close(descriptor)
    try:
        destination = sqlite3.connect(output)
        destination.execute("PRAGMA journal_mode=MEMORY")
        con.backup(destination)
        destination.close()
        check = native.PantherRelease(output)
        require(check.locate_node(TARGET) == (FAMILY, "AN24"), "Native DB lookup failed")
        require(len(check.tree(FAMILY).nodes) == 1042 and len(check.alignment(FAMILY)) == 570, "Native DB readback dimensions failed")
        require(check.alignment(FAMILY) == match_rows, "Native DB readback alignment drift")
        require(check.sequences(FAMILY) == {leaves[TARGET]["node_name"]: target_sequence}, "Native DB sequence drift")
        check._con.close()
    except BaseException:
        output.unlink()  # This path was exclusively created by this invocation.
        raise
    finally:
        con.close()
    print(json.dumps({
        "result": "SINGLE_FAMILY_DB_WRITTEN", "path": str(output), "bytes": output.stat().st_size,
        "sha256": sha_file(output), "sources": [tree_receipt, msa_receipt], "manifest": manifest,
        "limits": ["No native gene_phylo execution performed", "No full-release completeness claim",
                   "No full-sequence coordinates for other leaves", "No PAINT slice created", "No scientific annotation verdict"],
    }, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--mapping", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    prepare(parser.parse_args())


if __name__ == "__main__":
    main()
