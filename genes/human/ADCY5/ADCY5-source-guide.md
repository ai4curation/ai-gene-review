# ADCY5 source guide — 2026-12-09

This guide identifies public sources and exact retained input versions. Paths below are repository-relative, conventional cache basenames or caller-selected locations. Internal absolute execution paths are not scientific source identities and are not required by the recipe.

The native intake is UniProtKB:O95622 / HGNC:236 / NCBI Gene 111, 49 GOA annotation contexts and two named products (O95622-1 and O95622-2). The retained seed precedes authored review decisions. Native publication, UniProt and GOA files were not hand-edited. The original fetched PANTHER family metadata was retained before restoring the canonical base version; this provenance distinction does not change target identity.

## Primary-source access and pins

Every quotation in the accompanying notes was checked as a literal substring of its native publication cache. Cache completeness is assessed separately from the Boolean full-text flag.

| PMID | Native access used | SHA256 of cached Markdown |
|---|---|---|
| [38589608](https://pubmed.ncbi.nlm.nih.gov/38589608/) | Full PMC text | `74d6fed38c5acb8db2d758792b0ddba6a7eab96a089350b047b28541c43593f8` |
| [26206488](https://pubmed.ncbi.nlm.nih.gov/26206488/) | Available Methods/Results HTML; completeness not established | `a172eb359f45e3d9e227fb7c11d82e9f3cc7aa2c33fa7055a24829509531d941` |
| [15545274](https://pubmed.ncbi.nlm.nih.gov/15545274/) | Abstract only | `7e077cdbecf11f19fd931b6de057be9aef46bd7043911878012f4538da2bd008` |
| [12065575](https://pubmed.ncbi.nlm.nih.gov/12065575/) | Abstract only | `314568667b5b07a957ab9294286078fc9aa7644b52d3c494bb540fb4bd3cbe7f` |
| [17110384](https://pubmed.ncbi.nlm.nih.gov/17110384/) | Abstract only | `480771a603d69073f908ca6da8a64301bfe19981daa5aaca99b7eba2c9488718` |
| [24700542](https://pubmed.ncbi.nlm.nih.gov/24700542/) | Full PMC text | `4ef9d560ba8a76460c274444fd44947b06e88a078b710cc048909120e49065a6` |
| [24740569](https://pubmed.ncbi.nlm.nih.gov/24740569/) | Full PMC text | `28c2e36fe2b2f602cc9f7fc8fc8eba18a053fa97280c437355a28e9901a99452` |
| [15385642](https://pubmed.ncbi.nlm.nih.gov/15385642/) | Abstract only | `10a835d1feeac5d3f3e1c745ac71e566e01668d552870fa8f648298fe897453f` |

Additional donor caches (PMID:21670265, PMID:18164588, PMID:19574217) are abstract-only natively. Any separately accessed full-text support belongs in the annotation review with its public locator; it does not retroactively change the immutable native cache. Falcon authentication and Perplexity-lite HTTP 401/quota failure yielded no usable provider report.

## Native topology and PAINT sources

The code revision is `bbb98c180e22b44de1f4eeac425b3193b8ae4889`. Source inputs are:

- Official [PANTHER single-family treeinfo](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR45627), product PANTHERDB version 19, family PTHR45627. Response: 3424791 bytes, SHA256 `fd2f4cdbeeae63341e0c29215c125ad8c1db7696eee3f9fe34948369f7269e3f`. Canonical sorted JSON of `search.tree_topology`: SHA256 `937f8981583013e3f9c774eaa54010bf695f111453a6a2a5ebf652929332d07a`. Fetch timeout is 45 seconds and response cap 12,000,000 bytes; the decoded response stays in RAM.
- Retained `PAINT_TreeGrafter_Annotations_TOTAL.txt.gz`: 23980614 bytes, SHA256 `03ad195b42a48ff2fb0caadd337bf2c98464382855618c1f14fe2869b3d6bf3f`. The 588 PTHR45627 rows have concatenated-text SHA256 `bb70472f2a9b98ee964d4542eac8db638c057935c9b9191951b1662e46358f5a`. The name is not a sufficient version identifier; the retained bytes and hash are.
- Retained [PAINT 19.0 / 2026-08-28 IBD snapshot](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf): 7600851 bytes, SHA256 `0c672914e10c1f79d3fb365077d843a92e518eb6eee2aac00c67150274adf569`; header creation 2026-08-28 16:40:41, GO version 2026-08-05. The configured URL identifies the snapshot, not an observed original fetch time.
- Native source code and GOA/UniProt/family inputs are checked by the exact hashes in the recipe. No full release bundle, family MSA or protein sequence download is required. If a retained mapping/IBD snapshot is unavailable, stop and locate the exact input; do not silently substitute a newer file or download a full release.

The generated native output `genes/human/ADCY5/ADCY5-phylo.yaml` has SHA256 `94edda07dbc9b0aabcfcfeae9facb6b25f53e0a670516b4257388186fbc47078`. The four-row `interpro/panther/PTHR45627/PTHR45627-paint.tsv` is 1,618 bytes, SHA256 `28267d8d84e1cd35be310e9089a9b44f5a6af88fb700b3761cd78a65b97e637d`. The executed build retained one 126,976-byte, tree-only SQLite database (SHA256 `e42f90669742972d4c71190e80dae9f5d4d35d407d4219a410f6c0bda8a1bb83`), with 588 nodes, 324 leaves, zero sequences and zero alignments. Its metadata includes execution-time information, so a fresh database need not have the same file hash even when scientific inputs and native output match.

The official PTHR45627 label is “ADENYLATE CYCLASE TYPE 1”; ADCY5 is target leaf PTN002484515/AN460, long ID `HUMAN|HGNC=236|UniProtKB=O95622`, in PTHR45627:SF7 (“ADENYLATE CYCLASE TYPE 5”). Four IBAs descend from PTN002899368 (Eukaryota speciation), not the family root. The assertion-to-target path has 20 steps, three duplications and length 3.634. The 37 distinct donor tokens resolve directly from tree long IDs; no external aliases were injected. Target-path loss lists are empty in this snapshot. The untyped root PTN009179358 remains UNKNOWN. Donor numbers and self-seeding are descriptions of PAINT provenance, not confidence scores or circularity. This analysis says nothing about sequence identity, alignment coverage or catalytic residue conservation.

## Bounded reproduction

Use the already provisioned runtime with the repository code revision above. Set `ADCY5_MAPPING` and `ADCY5_IBD` to retained files of the exact hashes, `ADCY5_DB` to a new output filename, and `ADCY5_PYTHON` to that runtime’s interpreter. Run from a registered repository checkout containing the pinned native inputs and no existing `ADCY5-phylo.yaml`; the recipe deliberately preserves an existing output. Save the following Python block to a caller-selected script file, then invoke `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src "$ADCY5_PYTHON" -B <recipe-script.py>`. No environment installation or synchronization is involved. Before any network request or output creation, the recipe rejects existing phylogeny/database outputs, verifies that the resolved Git top level equals the current directory, reports the resolved Git directory, and checks that imported ai_gene_review code resolves inside this checkout. The tree converter round-trips topology, branch lengths, event labels, taxa and leaf identities through the native parser, with no inferred root event. Any source drift or failed assertion requires re-audit. This recipe was assembled from the executed, reviewed converter and checked for Python syntax; it was not rerun during notes preparation.

```python
def build_tree_only_connection(search, mapping_lines, native, source_meta, expected):
    """RAM-only converter. expected pins verified upstream sources, not inferred biology."""
    import hashlib, json, math, sqlite3
    digest = lambda b: hashlib.sha256(b).hexdigest()
    family = expected["family"]
    assert search["product"] == {"source": "PANTHERDB", "version": 19}
    assert search["parameters"]["family"] == family
    assert digest(json.dumps(search["tree_topology"], sort_keys=True, separators=(",", ":")).encode()) == expected["topology_sha256"]
    selected = [line for line in mapping_lines if line.startswith(family + ":")]
    assert digest("".join(selected).encode()) == expected["mapping_lines_sha256"]
    table = native.parse_node_table(selected)[family]
    ptn_to_an = {ptn: an for an, (ptn, sf) in table.items()}
    def children(node):
        value = node.get("children", {}).get("annotation_node", [])
        return [value] if isinstance(value, dict) else value
    root = search["tree_topology"]["annotation_node"]
    nodes, parents, stack = {}, {}, [(root, None)]
    while stack:
        node, parent = stack.pop()
        ptn = node["persistent_id"]
        assert ptn not in nodes
        nodes[ptn], parents[ptn] = node, parent
        stack.extend((child, ptn) for child in children(node))
    assert set(nodes) == set(ptn_to_an)
    assert len(nodes) == expected["nodes"]
    leaves = {ptn: node for ptn, node in nodes.items() if not children(node)}
    assert len(leaves) == expected["leaves"]
    assert root["persistent_id"] == expected["root"]
    assert leaves[expected["target_ptn"]]["node_name"] == expected["target_long_id"]
    missing_events = sorted(ptn for ptn, node in nodes.items() if children(node) and "event_type" not in node)
    assert missing_events == expected["missing_events"]
    events = {"SPECIATION": "0>1", "DUPLICATION": "1>0", "HORIZONTAL_TRANSFER": "0>0"}
    def encode(node):
        an = ptn_to_an[node["persistent_id"]]
        length = node["branch_length"]
        assert isinstance(length, (int, float)) and math.isfinite(length)
        suffix = ":" + repr(length)
        kids = children(node)
        if not kids:
            return an + suffix
        event = node.get("event_type")
        attrs = ["ID=" + an]
        if event is not None:
            assert event in events
            attrs.insert(0, "Ev=" + events[event])
        if event == "SPECIATION":
            taxon = node["species"]
            assert taxon and not any(char in taxon for char in ":[];\n\r")
            attrs.append("S=" + taxon)
        return "(" + ",".join(encode(child) for child in kids) + ")" + suffix + "[&&NHX:" + ":".join(attrs) + "]"
    tree_text = encode(root) + ";\n" + "".join(ptn_to_an[ptn] + ":" + leaves[ptn]["node_name"] + ";\n" for ptn in sorted(leaves))
    assert digest(tree_text.encode()) == expected["native_tree_sha256"]
    parsed = native.parse_tree(tree_text)
    assert set(parsed) == set(table)
    for ptn, node in nodes.items():
        item, kids = parsed[ptn_to_an[ptn]], children(node)
        assert item.parent == (ptn_to_an[parents[ptn]] if parents[ptn] else None)
        assert item.children == tuple(ptn_to_an[kid["persistent_id"]] for kid in kids)
        assert item.branch_length == node["branch_length"]
        assert item.event == (node.get("event_type", native.UNKNOWN) if kids else native.LEAF)
        assert item.taxon == (node["species"] if kids and node.get("event_type") == "SPECIATION" else "")
        assert item.long_id == ("" if kids else node["node_name"])
    tree = native.FamilyTree.build(family, parsed, table)
    assert tree.is_ancestor(ptn_to_an[expected["assertion_ptn"]], ptn_to_an[expected["target_ptn"]])
    con = sqlite3.connect(":memory:")
    con.executescript(native._SCHEMA)
    native._store(con, family, "tree", tree_text)
    con.executemany("INSERT INTO node VALUES (?,?,?,?)", [(ptn, family, an, sf) for an, (ptn, sf) in table.items()])
    leaf_rows = [(native.parse_long_id(node["node_name"]).accession, family, ptn_to_an[ptn]) for ptn, node in leaves.items()]
    assert all(row[0] for row in leaf_rows)
    con.executemany("INSERT INTO leaf VALUES (?,?,?)", leaf_rows)
    meta = dict(source_meta, release="19.0", database_scope="single-family tree-only partial database",
                family_scope=family, families="1", nodes=str(len(nodes)), leaves=str(len(leaves)),
                alignments="0", alignment_scope="not acquired; no sequence comparison",
                sequence_count="0", sequence_scope="not acquired", aliases="0",
                missing_root_event="preserved as native UNKNOWN; no event inferred")
    con.executemany("INSERT INTO meta VALUES (?,?)", [(key, str(value)) for key, value in meta.items()])
    con.executescript(native._INDEXES)
    con.commit()
    assert con.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    assert con.execute("PRAGMA page_count").fetchone()[0] * con.execute("PRAGMA page_size").fetchone()[0] < 1000000
    return con

# Run from a registered repository checkout using its already provisioned Python.
# ADCY5_MAPPING / ADCY5_IBD identify retained immutable snapshots, not downloads.
# ADCY5_DB is a new output filename; existing outputs are never overwritten.
import os, sys, json, gzip, hashlib, sqlite3, urllib.request, subprocess
from pathlib import Path
sha = lambda raw: hashlib.sha256(raw).hexdigest()
root = Path.cwd().resolve()
phylo = root / 'genes/human/ADCY5/ADCY5-phylo.yaml'
db = Path(os.environ['ADCY5_DB']).expanduser().absolute()
assert not os.path.lexists(phylo), 'Preserve existing output; rebuild only in an authorized checkout without this output.'
assert not os.path.lexists(db), 'ADCY5_DB must name a new output file.'
git_root = Path(subprocess.check_output(
    ['git', 'rev-parse', '--show-toplevel'], cwd=root, text=True).strip()).resolve()
assert git_root == root, 'Run from the registered checkout top level.'
gitdir = Path(subprocess.check_output(
    ['git', 'rev-parse', '--absolute-git-dir'], cwd=root, text=True).strip()).resolve()
print(json.dumps({'checkout_top_level':str(git_root), 'resolved_gitdir':str(gitdir)}))
import ai_gene_review
from ai_gene_review.etl import (panther_release as native, panther_paint as paint,
                               gene_phylo as phylo_module, panther_families as families)
checkout_package = (root / 'src/ai_gene_review').resolve()
module_paths = {}
for module in (ai_gene_review, native, paint, phylo_module, families):
    assert module.__file__, module.__name__
    module_path = Path(module.__file__).resolve()
    assert module_path.is_relative_to(checkout_package), (module.__name__, str(module_path))
    module_paths[module.__name__] = str(module_path)
print(json.dumps({'imported_checkout_code':module_paths}))
expected = {
  "family": "PTHR45627",
  "topology_sha256": "937f8981583013e3f9c774eaa54010bf695f111453a6a2a5ebf652929332d07a",
  "mapping_lines_sha256": "bb70472f2a9b98ee964d4542eac8db638c057935c9b9191951b1662e46358f5a",
  "nodes": 588,
  "leaves": 324,
  "root": "PTN009179358",
  "target_ptn": "PTN002484515",
  "target_long_id": "HUMAN|HGNC=236|UniProtKB=O95622",
  "assertion_ptn": "PTN002899368",
  "missing_events": [
    "PTN009179358"
  ],
  "native_tree_sha256": "fcc4b0be00c692fe4b86c9757eeda77ae92bbdfa85dd13ce262ad893304c8d95"
}
pins = {
  "src/ai_gene_review/etl/panther_release.py": "0bca9dc8945702f51d1613c9907ca5beb61dfc31354185a46ce45e73bf5fcd71",
  "src/ai_gene_review/etl/gene_phylo.py": "0e8d238e08c4fecf425542126d0b851da1d599c13f3c66316058a1b59759f4be",
  "src/ai_gene_review/etl/panther_paint.py": "9b53325e0651c1af603eaa7ea8288d00a0f03e757b6974fdc85afb738f559cb2",
  "src/ai_gene_review/etl/panther_families.py": "4221f48257aa80d7b9df9b7d175400d9f64c3eab18ab47759e926b98948cb779",
  "genes/human/ADCY5/ADCY5-goa.tsv": "061b850eeaf8fa68f154b8029265a31535cc5e6af9ea8979f3965b4fd8458ad4",
  "genes/human/ADCY5/ADCY5-uniprot.txt": "fa276da02853569f6d2d1225f9696517e5e72f8587725fb1fd0b379a4d22f2d7",
  "interpro/panther/PTHR45627/PTHR45627-metadata.yaml": "31f0ec1995a25cf6e48cea027b5cc292b75395d8246eec9ac5440fb4d8fe64d2",
  "interpro/panther/PTHR45627/PTHR45627-entries.csv": "160216490e64ca283e73e184ea96e0a69a614fdf1d3241908cfe5fa0aa51c1ed",
  "interpro/panther/panther.obo": "ea162d7e54f61a577ce9849b908e550c40f62f2cda315cd2e2064277127c7f0c"
}
for rel, digest in pins.items():
    assert sha((root / rel).read_bytes()) == digest, rel
mapping = Path(os.environ['ADCY5_MAPPING'])
ibd = Path(os.environ['ADCY5_IBD'])
assert sha(mapping.read_bytes()) == '03ad195b42a48ff2fb0caadd337bf2c98464382855618c1f14fe2869b3d6bf3f'
assert sha(ibd.read_bytes()) == '0c672914e10c1f79d3fb365077d843a92e518eb6eee2aac00c67150274adf569'
url = 'https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR45627'
req = urllib.request.Request(url, headers={'User-Agent':'ai-gene-review/ADCY5-source-audit'})
with urllib.request.urlopen(req, timeout=45) as response:
    raw = response.read(12000000 + 1)
assert len(raw) == 3424791
assert sha(raw) == 'fd2f4cdbeeae63341e0c29215c125ad8c1db7696eee3f9fe34948369f7269e3f'
# The full response stays in RAM; no family MSA, sequence or release bundle request.
meta = dict(source_url=url, source_sha256=sha(raw), source_bytes=len(raw),
            topology_sha256=expected['topology_sha256'],
            mapping_sha256=sha(mapping.read_bytes()))
with gzip.open(mapping, 'rt') as handle:
    con = build_tree_only_connection(json.loads(raw)['search'], handle, native, meta, expected)
with db.open('xb'):
    pass
out = sqlite3.connect(db)
con.backup(out); out.close(); con.close()
assert db.stat().st_size < 1000000
with gzip.open(mapping, 'rt') as handle:
    table = native.parse_node_table(line for line in handle if line.startswith('PTHR45627:'))['PTHR45627']
nodes = {value[0] for value in table.values()}
with ibd.open() as handle:
    index = paint.parse_ibd_gaf(handle)
closure = paint.add_loss_nodes(nodes, paint.loss_nodes_by_ancestor(index),
                              'PTHR45627', {node:{'PTHR45627'} for node in nodes})
assert len(nodes) == 588 and closure == nodes
slice_path = root / 'interpro/panther/PTHR45627/PTHR45627-paint.tsv'
if not slice_path.exists():
    slice_path.parent.mkdir(parents=True, exist_ok=True)
    paint.write_family_paint('PTHR45627', closure, index, slice_path.parent)
assert slice_path.stat().st_size == 1618
assert sha(slice_path.read_bytes()) == '28267d8d84e1cd35be310e9089a9b44f5a6af88fb700b3761cd78a65b97e637d'
subprocess.run([sys.executable, '-B', '-m', 'ai_gene_review.etl.gene_phylo',
                'human', 'ADCY5', '--root', str(root), '--db', str(db)], check=True)
assert sha(phylo.read_bytes()) == '94edda07dbc9b0aabcfcfeae9facb6b25f53e0a670516b4257388186fbc47078'
for rel, digest in pins.items():
    assert sha((root / rel).read_bytes()) == digest, rel
assert sha(mapping.read_bytes()) == '03ad195b42a48ff2fb0caadd337bf2c98464382855618c1f14fe2869b3d6bf3f'
assert sha(ibd.read_bytes()) == '0c672914e10c1f79d3fb365077d843a92e518eb6eee2aac00c67150274adf569'
print(json.dumps({'phylo_sha256':sha(phylo.read_bytes()),
                  'database_sha256':sha(db.read_bytes()),
                  'database_bytes':db.stat().st_size}))
```

## GO-CAM, modules and execution provenance

At the same code revision, `gocams/index.tsv` had zero exact O95622 gene-product rows (SHA256 `ee58c96048b55b103557d91f8ffec049d2299b19bcddb7740c1abf65f8507d17`). Checked source blobs were:

- `modules/dopamine_receptor_signaling.yaml` — SHA256 `fd5cfb3f77c8ca9e9f10042cb36b06622abb217ea3296ef3d371b5a2525aadfa`. Explicit ADCY5 O95622 adenylate-cyclase participant in the striatal receptor→G-protein→cyclase tier; distinguishes its ADCY5 exemplar from source GO-CAMs using ADCY6. Module context supports the single catalytic organization but does not replace primary source evidence or authorize extra dopamine BPs.
- `modules/gpcr_camp_pka_signaling.yaml` — SHA256 `2604071427053bd61a82bccca003d9fb1eeebf661a3c04893c498fe5937044c9`. Includes ADCY5/ADCY6 as the Gi-inhibited transmembrane cyclase variant. Direct catalytic tier is consistent with the proposed core. Qualified primary AC5 kinetics remain more precise than categorical family shorthand.
- `modules/camp_pka_signal_transduction.yaml` — SHA256 `1cbe82228388a99b79597cf3e8b5cb9bcfb61a6cfd68b4f0e174641e7b1a0519`. Includes ADCY5 in the transmembrane cyclase tier and explicitly notes that the production GO-CAM index lacks ADCY5 coverage.
- `gocams/69c59f8a00000043/69c59f8a00000043-src.yaml` — SHA256 `9c959669a120fe3fff0ff02ce02170b682775fb20214cbe74f96488457125fc9`. Dopamine D1→Gs→cyclase model uses ADCY6 O43306, not ADCY5 O95622. Do not copy its paralog-specific evidence as an ADCY5 assay.
- `gocams/68d5ebd600000298/68d5ebd600000298-src.yaml` — SHA256 `f9d01f5e5adf27fb2074054c27929a92781ce243e3341421f21fd238a02030b3`. Human glucagon model contains glucagon, GCGR and GNAS activities but stops before a cyclase; neither ADCY5 nor ADCY6 is explicitly modeled. Its title does not supply ADCY5 participation evidence.

Internal preparation receipts establish the actual execution, but their original local directories are not public-source dependencies: source-plan SHA256 `91406ad6f85497fd2a6db3ddf0b061ea62f6c0547fcc3352a82f3eed1899472f`; build-receipt SHA256 `9e5f419608aa41ef5276502aa281368a4c0ad1329a575d1b9e60fb7b52dc376d`; executed build script SHA256 `373b8a6a7708d02530234e774e6bef6b62f137f22880aa7abeb96e98a1adc256`. The source plan was a verified in-memory preview; the later build receipt records native output creation and unchanged input hashes. The recipe above carries the relevant source identities, converter and checks without requiring those scratch paths. Neither receipt asserts publication, integration or completion credit.
