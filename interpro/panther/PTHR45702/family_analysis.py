"""Tree, alignment and experimental-annotation check for the PANTHER family of this folder.

Run from the repository root, after ``just fetch-panther-release``:

    uv run python interpro/panther/PTHR45702/family_analysis.py

Sources, none of whose results are hard-coded:

* the family tree, family alignment and full-length leaf sequences of the **pinned
  PANTHER release** (the repository's ``.cache/panther_release`` database, read through
  ``ai_gene_review.etl.panther_release``). The live PANTHER ``treeinfo``/``familymsa``
  services are asked only which release they now serve, which is printed; their trees are
  not used when that release differs from the pinned one;
* the PAINT rows in ``<FAMILY>-paint.tsv``;
* the key residues: every ``Active site`` and zinc ``Binding site`` feature of the
  current UniProt entry of ``REFERENCE``, carried to the other leaves through the
  alignment column the reference residue occupies;
* the current UniProt entry of every leaf (status, length, whether PANTHER's sequence is
  still the current one);
* GO annotations of every tree leaf from QuickGO, queried by gene product and filtered
  locally on the evidence code (so the query does not depend on a term-name field), with a
  positive control printed before any absence is read;
* the ``proposed_action`` targets of ``<FAMILY>-review.yaml``, each located in the pinned
  tree (the repository's validator checks targets against the live PANTHER tree, which it
  skips when the live release differs from the pinned one).

Positions are printed in a protein's own numbering only: PANTHER rows leave out unaligned
stretches, so the row is laid back onto the leaf's full PANTHER sequence
(``FamilyAlignment.embedding``) before a position is reported.

Raw payloads are kept under the git-ignored ``.cache/``. Output:
``<FAMILY>-analysis.txt`` beside this script (committed).
"""

from __future__ import annotations

import csv
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

import requests
import yaml

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import FamilyTree, PantherRelease, column_of_position

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "panther_family_analysis" / FAMILY
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
UNIPROT = "https://rest.uniprot.org/uniprotkb"
#: Leaf whose UniProt active-site and zinc-binding features define the columns checked.
REFERENCE = "O14672"
#: Second anchor, on the other side of the family's oldest duplication; its own UniProt
#: features are projected the same way, as a check that both anchors name the same columns.
SECOND_ANCHOR = "P78536"
#: Zinc-binding consensus of the metzincin clan, searched in each leaf's full sequence so
#: that a gap in the alignment row is not mistaken for loss of the motif.
ZINC_MOTIF = re.compile(r"HE..H..G..H")
#: UniProt organism codes of the reference species the review is asked to cover; the
#: report states which of them have a leaf in this tree.
REFERENCE_SPECIES = ["HUMAN", "MOUSE", "DANRE", "DROME", "CAEEL", "YEAST", "SCHPO", "ARATH",
                     "DICDI", "ECOLI", "BACSU", "METJA"]
#: Role given to a zinc ligand that UniProt describes as bound "in inhibited form": the
#: prodomain cysteine of the cysteine switch, which is not part of the mature active site.
SWITCH = "cysteine switch, zinc ligand in the inhibited zymogen"
EXPERIMENTAL = {"EXP", "IDA", "IMP", "IGI", "IPI", "IEP", "HDA", "HMP", "HGI", "HEP", "HTP"}


def get_json(url: str, name: str, params: dict | None = None, missing_ok: bool = False) -> dict:
    """GET a JSON payload, cached under ``.cache/`` (delete the cache to refresh)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, timeout=180, headers={"Accept": "application/json"})
            if missing_ok and r.status_code in (400, 404):
                path.write_text("{}")
                return {}
            r.raise_for_status()
            data = r.json()
            path.write_text(json.dumps(data))
            return data
        except (requests.RequestException, ValueError) as e:
            print(f"{name}: {e}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    raise SystemExit(f"could not fetch {name}")


def served_panther_release() -> str:
    """Release the live PANTHER API reports now (queried with the cheap ``supportedgenomes``)."""
    data = get_json(f"{PANTHER_API}/supportedgenomes", "panther-live-release.json")
    return str(data.get("search", {}).get("product", {}).get("version", "unknown"))


def place(tree: FamilyTree, an: str) -> str:
    """Event and taxon of a node: the speciation taxon, or the bounds of a duplication."""
    node = tree.nodes[an]
    if tree.is_leaf(an):
        leaf = tree.leaf(an)
        return f"LEAF {leaf.organism} UniProtKB:{leaf.accession}"
    if node.event == "SPECIATION" and node.taxon:
        return f"SPECIATION {node.taxon}"
    after, before = tree.taxon_bounds(an)
    return f"{node.event} after {after or '-'} before {'/'.join(before)}"


def describe(tree: FamilyTree, an: str) -> str:
    """One node as ``PTN place; leaves n in m species``."""
    leaves = tree.leaves_below(an)
    species = {tree.leaf(x).organism for x in leaves}
    if tree.is_leaf(an):
        return f"{tree.ptn_of[an]} {place(tree, an)}"
    return f"{tree.ptn_of[an]} {place(tree, an)}; leaves {len(leaves)} in {len(species)} species"


def zinc_features(entry: dict) -> list[tuple[int, str]]:
    """Positions of the active-site and zinc-binding features of a UniProt entry."""
    out = []
    for f in entry.get("features", []):
        start = f["location"]["start"].get("value")
        if start is None or start != f["location"]["end"].get("value"):
            continue
        if f["type"] == "Active site":
            out.append((start, "active site"))
        elif f["type"] == "Binding site" and "Zn" in f.get("ligand", {}).get("name", ""):
            inhibited = "inhibited" in f.get("description", "")
            out.append((start, SWITCH if inhibited else "zinc ligand"))
    return sorted(out)


def main() -> None:
    """Write the report for FAMILY."""
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the pinned PANTHER release")
    aln = FamilyAlignment(tree, release.alignment(FAMILY), release.sequences(FAMILY))
    leaves = tree.leaves_below(tree.root)
    internal = [an for an in tree.nodes if not tree.is_leaf(an)]
    acc_of = {an: tree.leaf(an).accession for an in leaves}
    an_of_acc = {a: an for an, a in acc_of.items()}
    org_of = {an: tree.leaf(an).organism for an in leaves}
    out: list[str] = []
    w = out.append

    w(f"# {FAMILY} family analysis (generated by family_analysis.py; do not edit)")
    w(f"pinned PANTHER release used for tree, alignment and sequences: {manifest['release']} "
      f"(bundle last modified {manifest['source_last_modified']})")
    served = served_panther_release()
    w(f"release the live PANTHER API serves now: {served}"
      + ("" if served.split(".")[0] == manifest["release"].split(".")[0]
         else " (differs from the pinned release; the live tree is NOT used here)"))
    w("")

    # ---- 1. tree ------------------------------------------------------------------
    w("## 1. Tree")
    w(f"leaves {len(leaves)}; internal nodes {len(internal)}; event types "
      f"{dict(Counter(tree.nodes[an].event for an in internal))}; species "
      f"{len(set(org_of.values()))}")
    w("species (leaves): " + " ".join(f"{o}={c}" for o, c in sorted(Counter(org_of.values()).items())))
    present = set(org_of.values())
    w("reference species with a leaf: " + (" ".join(s for s in REFERENCE_SPECIES if s in present) or "none")
      + "; without a leaf: " + (" ".join(s for s in REFERENCE_SPECIES if s not in present) or "none"))
    w(f"root {describe(tree, tree.root)}")
    w("")
    w("Subfamily clades (a subfamily root is a node whose parent is in another subfamily):")
    sf_counts = Counter(tree.subfamily_of[an] for an in leaves)
    sf_roots: list[tuple[str, str]] = []
    for an in tree.nodes:
        parent = tree.nodes[an].parent
        sf = tree.subfamily_of.get(an, "")
        if sf and (parent is None or tree.subfamily_of.get(parent) != sf):
            sf_roots.append((sf, an))
    for sf, an in sorted(sf_roots):
        below = tree.leaves_below(an)
        own = [x for x in below if tree.subfamily_of[x] == sf]
        orgs = Counter(org_of[x] for x in own)
        w(f"  {sf} root {describe(tree, an)}; leaves below the root node {len(below)}, of which labelled "
          f"{sf} {len(own)} (all leaves labelled {sf} in the tree: {sf_counts[sf]}): "
          + " ".join(f"{o}={c}" for o, c in sorted(orgs.items())))
    w("")
    w("All internal nodes, root first (depth; node; place; leaves; subfamily labels of the leaves below):")
    for an in sorted(internal, key=lambda x: (tree.depth(x), tree.ptn_of[x])):
        sfs = Counter(tree.subfamily_of[x].split(":")[1] for x in tree.leaves_below(an))
        orgs = Counter(org_of[x] for x in tree.leaves_below(an))
        spp = " ".join(f"{o}={c}" for o, c in sorted(orgs.items())) if len(orgs) <= 4 else ""
        w(f"  d{tree.depth(an)} {describe(tree, an)}; " + " ".join(f"{k}={v}" for k, v in sorted(sfs.items()))
          + (f"; {spp}" if spp else ""))
    w("")
    w("Duplication nodes and their child branches:")
    for an in internal:
        if tree.nodes[an].event == "DUPLICATION":
            w(f"  {describe(tree, an)}")
            for child in tree.nodes[an].children:
                w(f"    child {describe(tree, child)}")
    w("")

    # ---- 2. PAINT rows ----------------------------------------------------------------
    w("## 2. PAINT rows mapped onto the tree")
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        paint = [r for r in csv.reader(fh, delimiter="\t") if len(r) > 6 and r[1].startswith("PTN")]
    paint_nodes = list(dict.fromkeys(r[1] for r in paint if r[1] in tree.an_of))
    for r in paint:
        ptn, term, aspect, ev, neg, seeds, date = r[1], r[2], r[3], r[4], r[5], r[6], r[-1]
        if ptn not in tree.an_of:
            w(f"{ev} {ptn} {term}: NODE NOT IN THE PINNED TREE")
            continue
        node = tree.an_of[ptn]
        w(f"{ev} {ptn} {term} ({aspect}) negated={neg} date={date}: {describe(tree, node)}")
        for child in tree.nodes[node].children:
            w(f"    child {describe(tree, child)}")
        seed_leaves = []
        for seed in filter(None, seeds.split("|")):
            leaf = tree.find_leaf(seed)
            if leaf is None:
                w(f"    seed {seed}: not resolved to a leaf of this tree")
                continue
            seed_leaves.append(leaf)
            inside = tree.is_ancestor(node, leaf)
            w(f"    seed {seed}: {tree.ptn_of[leaf]} {org_of[leaf]} UniProtKB:{acc_of[leaf]} "
              f"{tree.subfamily_of[leaf]} {'inside' if inside else 'OUTSIDE'} the node's clade, "
              f"{len(tree.path(node, leaf)) - 1 if inside else '-'} steps below it")
        if seed_leaves:
            mrca = seed_leaves[0]
            for leaf in seed_leaves[1:]:
                mrca = tree.mrca(mrca, leaf)
            w(f"    common ancestor of the resolved seeds: {describe(tree, mrca)}")
            covered = set(tree.leaves_below(mrca))
            outside = [x for x in tree.leaves_below(node) if x not in covered]
            w(f"    leaves under the PAINT node but outside the seeds' common ancestor: {len(outside)}"
              + (": " + ", ".join(f"{org_of[x]} UniProtKB:{acc_of[x]} ({tree.ptn_of[x]})" for x in outside)
                 if 0 < len(outside) <= 12 else ""))
    w("")

    # ---- 3. alignment and key residues ------------------------------------------------
    w("## 3. Alignment and key residues")
    ncol = len(next(iter(aln.rows.values())))
    w(f"alignment rows {len(aln.rows)}, of which tree leaves {sum(x in aln.rows for x in leaves)}; columns {ncol}")
    anchors = {}
    for acc in (REFERENCE, SECOND_ANCHOR):
        entry = get_json(f"{UNIPROT}/{acc}.json", f"uniprot-{acc}.json")
        an = an_of_acc[acc]
        same = entry["sequence"]["value"] == aln.sequence(an)
        feats = zinc_features(entry)
        emb = aln.embedding(an)
        cols = [column_of_position(emb, p) for p, _ in feats] if emb else []
        anchors[acc] = (entry, feats, cols)
        gene = entry.get("genes", [{}])[0].get("geneName", {}).get("value", "")
        w(f"anchor UniProtKB:{acc} ({gene}, {org_of[an]}): UniProt sequence version "
          f"{entry['entryAudit']['sequenceVersion']}, length {entry['sequence']['length']}; PANTHER full "
          f"sequence identical to the current UniProt sequence: {same}")
        for (pos, role), col in zip(feats, cols):
            w(f"    {entry['sequence']['value'][pos - 1]}{pos} ({role}) = alignment column "
              f"{col + 1 if col is not None else 'not aligned'}")
    _, all_feats, all_cols = anchors[REFERENCE]
    if any(c is None for c in all_cols):
        raise SystemExit("a reference residue is not in the alignment")
    feats = [f for f in all_feats if f[1] != SWITCH]
    cols = [c for f, c in zip(all_feats, all_cols) if f[1] != SWITCH]
    switch_cols = sorted({c for acc in anchors for f, c in zip(anchors[acc][1], anchors[acc][2])
                          if f[1] == SWITCH and c is not None})
    second = [c for f, c in zip(anchors[SECOND_ANCHOR][1], anchors[SECOND_ANCHOR][2]) if f[1] != SWITCH]
    w(f"the two anchors name the same alignment columns for the mature active site: {cols == second}")
    w("the cysteine-switch cysteines of the two anchors sit at alignment columns "
      + ", ".join(str(c + 1) for c in switch_cols) + " (not the same column in both anchors, so the switch "
      "is scored below as a Cys at either column and is reported, not used as a key column)")
    ref_pattern = "".join(aln.rows[an_of_acc[REFERENCE]][c] for c in cols)
    w(f"reference pattern at the {len(cols)} columns ({', '.join(role for _, role in feats)}): {ref_pattern}")
    lo, hi = min(cols), max(cols)

    def pattern(an: str) -> str:
        return "".join(aln.rows[an][c] for c in cols)

    def own_numbering(an: str) -> str:
        emb = aln.embedding(an)
        if emb is None:
            return "row does not fit the full sequence"
        return " ".join(f"{aln.rows[an][c]}{emb[c][0]}{'' if emb[c][1] else '?'}" if emb[c][0] else "-" for c in cols)

    pats = Counter(pattern(an) for an in leaves)
    w(f"patterns over all {len(leaves)} leaves: " + " ".join(f"{k}={v}" for k, v in pats.most_common()))

    def has_switch(an: str) -> bool:
        return any(aln.rows[an][c] == "C" for c in switch_cols)

    w(f"leaves with a Cys at a cysteine-switch column: {sum(has_switch(x) for x in leaves)} of {len(leaves)}")
    w("leaves with the reference pattern, per node:")
    for ptn in paint_nodes:
        below = tree.leaves_below(tree.an_of[ptn])
        w(f"  under PAINT node {ptn}: {sum(pattern(x) == ref_pattern for x in below)} of {len(below)}")
    for sf in sorted(sf_counts):
        own = [x for x in leaves if tree.subfamily_of[x] == sf]
        w(f"  labelled {sf}: {sum(pattern(x) == ref_pattern for x in own)} of {len(own)}")
    w("")
    w("Every leaf: subfamily; organism; accession; PTN; full length; aligned residues; residues at the "
      "key columns in the leaf's own numbering ('-' = gap in the row, '?' = position not forced); Cys at a "
      "cysteine-switch column; "
      "alignment window between the first and last key column; zinc-motif matches (HE..H..G..H) in the "
      "full PANTHER sequence; current UniProt status")
    deviants: list[str] = []
    elsewhere: list[str] = []
    status_count: Counter = Counter()
    for an in leaves:
        acc = acc_of[an]
        seq = aln.sequence(an) or ""
        entry = get_json(f"{UNIPROT}/{acc}.json", f"uniprot-{acc}.json", missing_ok=True)
        if "sequence" in entry:
            kind = "reviewed" if "Swiss-Prot" in entry["entryType"] else "unreviewed"
            same = entry["sequence"]["value"] == seq
            status = (f"{kind}, {entry.get('proteinExistence', '?').split(':')[0]}, UniProt length "
                      f"{entry['sequence']['length']}, same sequence as PANTHER: {same}")
            status_count[kind] += 1
            if "Fragment" in json.dumps(entry.get("proteinDescription", {}).get("flag", "")):
                status += ", flagged Fragment"
            kinds = Counter(f["type"] + (f":{f.get('description', '')}" if f["type"] == "Domain" else "")
                            for f in entry.get("features", []))
            xrefs = sorted(x["id"] for x in entry.get("uniProtKBCrossReferences", [])
                           if x["database"] == "PANTHER" and ":" not in x["id"])
            status += (f"; UniProt features: signal {kinds['Signal']}, transmembrane {kinds['Transmembrane']}, "
                       f"Peptidase M12B {kinds['Domain:Peptidase M12B']}, Disintegrin {kinds['Domain:Disintegrin']}; "
                       f"UniProt PANTHER family cross-reference: {','.join(xrefs) or 'none'}")
            if FAMILY not in xrefs:
                elsewhere.append(f"{org_of[an]} UniProtKB:{acc} ({tree.ptn_of[an]}, aligned "
                                 f"{sum(c != '-' for c in aln.rows[an])} of {len(seq)} residues): {','.join(xrefs) or 'none'}")
        else:
            reason = (entry.get("inactiveReason") or {}).get("inactiveReasonType", "not found")
            status = f"no current UniProt sequence ({reason})"
            status_count["inactive"] += 1
        motifs = [f"{m.group(0)}@{m.start() + 1}" for m in ZINC_MOTIF.finditer(seq)]
        pat = pattern(an)
        line = (f"  {tree.subfamily_of[an].split(':')[1]} {org_of[an]} UniProtKB:{acc} {tree.ptn_of[an]} "
                f"len {len(seq)} aligned {sum(c != '-' for c in aln.rows[an])} pattern {pat} "
                f"[{own_numbering(an)}] switch-Cys {'yes' if has_switch(an) else 'no'} window {aln.rows[an][lo:hi + 1]} motif "
                f"{','.join(motifs) or 'none'}; {status}")
        w(line)
        if pat != ref_pattern:
            emb = aln.embedding(an) or []
            placed = [emb[c][0] for c in cols if emb and emb[c][0] and emb[c][1]]
            if placed:
                a, b = max(min(placed) - 12, 1), min(max(placed) + 12, len(seq))
                line += f"; full sequence {a}-{b}: {seq[a - 1:b]}"
            deviants.append(line)
    w(f"current UniProt status of the {len(leaves)} leaf accessions: "
      + " ".join(f"{k}={v}" for k, v in sorted(status_count.items())))
    w(f"leaves whose current UniProt entry does not cross-reference PANTHER family {FAMILY} "
      f"({len(elsewhere)}): " + ("; ".join(elsewhere) or "none"))
    w("")
    w(f"Leaves deviating from {ref_pattern} at a key column ({len(deviants)}):")
    out.extend(deviants)
    w("")
    w("Deviant leaves that nevertheless carry the zinc motif HE..H..G..H somewhere in their full sequence "
      "(the alignment gap is then not loss of the motif): "
      + (", ".join(line.split()[2] for line in deviants if " motif none;" not in line) or "none"))
    w("Deviant leaves with no zinc motif anywhere in their full sequence: "
      + (", ".join(line.split()[2] for line in deviants if " motif none;" in line) or "none"))
    w("")

    # ---- 4. experimental annotations --------------------------------------------------
    w("## 4. GO annotations of tree leaves (QuickGO)")
    accs = sorted(acc_of.values())
    rows: list[dict] = []
    for k in range(0, len(accs), 40):
        chunk = accs[k:k + 40]
        page = 1
        while True:
            data = get_json(QUICKGO, f"quickgo-{k}-{page}.json",
                            {"geneProductId": ",".join(chunk), "limit": 200, "page": page})
            rows.extend(data["results"])
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    exp = [r for r in rows if r["goEvidence"] in EXPERIMENTAL]
    w(f"annotation rows returned for {len(accs)} leaf accessions: {len(rows)} (all evidence codes: "
      + " ".join(f"{k}={v}" for k, v in sorted(Counter(r['goEvidence'] for r in rows).items())) + ")")
    w(f"positive control: experimental rows on the reference UniProtKB:{REFERENCE}: "
      f"{sum(r['geneProductId'].split(':')[1].split('-')[0] == REFERENCE for r in exp)}")
    with_exp = Counter(r["geneProductId"].split(":")[1].split("-")[0] for r in exp)
    w(f"leaves with at least one experimental row: {len(with_exp)} of {len(accs)}: "
      + " ".join(f"{org_of[an_of_acc[a]]}:{a}={n}" for a, n in sorted(with_exp.items(), key=lambda kv: org_of[an_of_acc[kv[0]]])))
    names: dict[str, str] = {}
    ids = sorted({r["goId"] for r in rows})
    for k in range(0, len(ids), 100):
        data = get_json(f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{','.join(ids[k:k + 100])}",
                        f"goterms-{k}.json")
        names.update({t["id"]: t["name"] + (" [OBSOLETE]" if t.get("isObsolete") else "") for t in data["results"]})
    paint_terms = sorted({r[2] for r in paint})
    w("")
    w("Experimental rows on tree leaves for the PAINT-asserted terms (exact term only; aspect; term; "
      "qualifier; evidence; reference; leaf; PAINT nodes above the leaf):")
    seen: set = set()

    def fmt(r: dict) -> str | None:
        a = r["geneProductId"].split(":")[1].split("-")[0]
        key = (r["geneProductId"], r["goId"], r["goEvidence"], r["reference"], r["qualifier"])
        if key in seen or a not in an_of_acc:
            return None
        seen.add(key)
        leaf = an_of_acc[a]
        above = [p for p in paint_nodes if tree.is_ancestor(tree.an_of[p], leaf)]
        return (f"  {r['goAspect'][:1].upper()} {r['goId']} {names.get(r['goId'], '?')} | {r['qualifier']} "
                f"{r['goEvidence']} {r['reference']} {r['geneProductId']} {r.get('symbol')} [{org_of[leaf]}, "
                f"{tree.subfamily_of[leaf].split(':')[1]}] by {r['assignedBy']} under {','.join(above)}")

    order = lambda r: (r["goAspect"], r["goId"], r["geneProductId"], r["reference"])  # noqa: E731
    for term in paint_terms:
        hits = [r for r in exp if r["goId"] == term]
        w(f"{term} {names.get(term, '?')}: {len(hits)} experimental rows")
        for r in sorted(hits, key=order):
            line = fmt(r)
            if line:
                w(line)
    w("")
    bare = Counter(r["geneProductId"].split(":")[1].split("-")[0] for r in exp if r["goId"] == "GO:0005515")
    w("All other experimental rows on tree leaves (GO:0005515 protein binding rows are counted, not "
      "listed: " + " ".join(f"{a}={n}" for a, n in sorted(bare.items())) + "):")
    for r in sorted((r for r in exp if r["goId"] not in paint_terms and r["goId"] != "GO:0005515"), key=order):
        line = fmt(r)
        if line:
            w(line)
    w("")
    w("IBA rows GOA carries per PAINT term (leaves annotated / leaves under the asserting node), and the "
      "IBA rows on leaves that deviate at a key column:")
    iba = [r for r in rows if r["goEvidence"] == "IBA"]
    for r in paint:
        ptn, term = r[1], r[2]
        got = {x["geneProductId"].split(":")[1] for x in iba if x["goId"] == term}
        below = {acc_of[x] for x in tree.leaves_below(tree.an_of[ptn])} if ptn in tree.an_of else set()
        w(f"  {term} at {ptn}: IBA on {len(got & below)} of {len(below)} leaves under the node; IBA on "
          f"leaves outside the node: {len(got - below)}")
        per_org = Counter(org_of[an_of_acc[a]] for a in got & below)
        w(f"    {term} IBA leaves per organism: " + " ".join(f"{o}={c}" for o, c in sorted(per_org.items())))
        missing = sorted(below - got)
        w(f"    {term} leaves under the node without the IBA: "
          + (", ".join(f"{org_of[an_of_acc[a]]} UniProtKB:{a}" for a in missing) or "none"))
    deviant_accs = {line.split()[2].split(":")[1] for line in deviants}
    for r in sorted(iba, key=order):
        a = r["geneProductId"].split(":")[1]
        if a in deviant_accs:
            src = ",".join(x["id"] for wf in (r.get("withFrom") or []) for x in wf["connectedXrefs"])
            w(f"  {r['goAspect'][:1].upper()} {r['goId']} {r['qualifier']} IBA UniProtKB:{a} "
              f"[{org_of[an_of_acc[a]]}] with {src}")
    # ---- 5. proposed PAINT actions of the review, checked on the pinned tree --------------
    review_path = HERE / f"{FAMILY}-review.yaml"
    if review_path.exists():
        w("")
        w("## 5. Proposed PAINT actions in the family review, checked against the pinned tree")
        review = yaml.safe_load(review_path.read_text())
        for na in review.get("node_assessments") or []:
            action = na.get("proposed_action")
            if not action:
                continue
            node = na["node_id"].split(":")[1]
            target = (action.get("target_node_id") or "").split(":")[-1]
            if target not in tree.an_of or node not in tree.an_of:
                w(f"{action['paint_action']} {na['asserted_term']['id']} at {node}: target {target or '-'} "
                  "NOT IN THE PINNED TREE")
                continue
            t_an, n_an = tree.an_of[target], tree.an_of[node]
            below = t_an != n_an and tree.is_ancestor(n_an, t_an)
            w(f"{action['paint_action']} {na['asserted_term']['id']} assessed at {node} ({na['assessment']}): "
              f"target {describe(tree, t_an)}"
              + ("" if tree.is_leaf(t_an) else "; " + " ".join(sorted(f"{org_of[x]}:{acc_of[x]}" for x in tree.leaves_below(t_an))))
              + f"; strictly below the assessed node: {below}, {len(tree.path(n_an, t_an)) - 1 if below else '-'} steps")
    (HERE / f"{FAMILY}-analysis.txt").write_text("\n".join(out) + "\n")
    print(f"wrote {FAMILY}-analysis.txt ({len(out)} lines)")


if __name__ == "__main__":
    main()
