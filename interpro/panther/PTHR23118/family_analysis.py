"""Tree, alignment and experimental-annotation check for the PANTHER family of this folder.

Run from the repository root (after ``just fetch-panther-release``):

    uv run python interpro/panther/PTHR23118/family_analysis.py

The tree, the family alignment and the full-length leaf sequences are read from the
repository's pinned PANTHER release (``.cache/panther_release``, built by
``just fetch-panther-release``), not from the live PANTHER API: the API serves whatever
release is current, and the script only reports which release that is. Everything else is
fetched live and cached under the git-ignored ``.cache/``; nothing about the result is
hard-coded:

* the PAINT rows in ``<FAMILY>-paint.tsv``, mapped onto the tree;
* every internal node of the tree (id, event, taxon, leaves, species), so that any node
  id used in the family review can be checked against this file;
* the architecture of every leaf: how much sequence precedes the aligned region (the
  family model covers only the C-terminal part of a single-chain ATP-citrate lyase), and
  how much of the model the leaf covers;
* the key residues: the UniProt ``Active site`` / ``Binding site`` features of
  ``REFERENCE`` that fall inside the aligned region, plus the positions in
  ``LITERATURE_SITES`` (inputs taken from the cited paper, checked here against the
  reference sequence), read at their alignment column in every leaf;
* experimental GO annotations of the tree leaves from QuickGO. A PANTHER leaf accession
  is often not the accession a MOD annotates (fly ``Acly`` is annotated on another
  TrEMBL entry of the same gene), so every leaf is expanded to all UniProt accessions
  sharing its primary gene name in its organism before QuickGO is queried by gene
  product. Rows are filtered on the evidence-code field, never on a term-name field,
  and a positive control is printed before any absence is reported.

Output: ``<FAMILY>-analysis.txt`` beside this script (committed).
"""

from __future__ import annotations

import csv
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import requests

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "panther_family_analysis" / FAMILY
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb"
UNIPROT = "https://rest.uniprot.org/uniprotkb"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services"
#: Sequence whose numbering the key residues use.
REFERENCE = "P53396"
#: Residues of REFERENCE named as catalytic or mutation-sensitive in PMID:31873304 (Wei
#: et al. 2020), as inputs: position -> (expected residue, role as stated there). The
#: script checks each against the reference sequence and reads its alignment column.
LITERATURE_SITES: dict[int, tuple[str, str]] = {
    599: ("E", "catalytic residue for cleavage of the citryl-CoA adduct; E599A/Q compromised, E599D active"),
    900: ("H", "CSH module; hydrogen bonds to OAA and the CoA-bridging water"),
    975: ("H", "CSH module; H975A compromised"),
    976: ("R", "CSH module; R976A compromised"),
    1026: ("D", "CSH module; D1026A compromised"),
    1065: ("R", "CSH module; R1065A compromised"),
}
#: Speciation-node taxa used only to group leaves into lineages for the summaries.
LINEAGES = ["Deuterostomia", "Protostomia", "Metazoa-Choanoflagellida", "Fungi", "Dictyostelium",
            "Viridiplantae"]
#: A leaf whose aligned residues number fewer than this is called a fragment of the model.
MIN_MODEL_RESIDUES = 500
#: Residues before the aligned region at or above which a leaf is called single-chain
#: (the N-terminal ATP-grasp half of human ACLY precedes the model), and at or below
#: which it is called a split-subunit form.
SINGLE_CHAIN_MIN_NTERM = 350
SPLIT_MAX_NTERM = 100
EXPERIMENTAL = {"EXP", "IDA", "IMP", "IGI", "IPI", "IEP", "HDA", "HMP", "HGI", "HEP", "HTP"}
#: Split-subunit partner genes looked up by name to report which PANTHER family holds
#: the other (ATP-grasp) subunit: (organism taxon id, gene name).
PARTNER_GENES = [(3702, "ACLA-1"), (3702, "ACLA-2"), (3702, "ACLA-3")]


def get_json(url: str, name: str, params: dict | None = None) -> dict:
    """GET a JSON payload, cached under ``.cache/`` (delete the cache to refresh)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, timeout=180, headers={"Accept": "application/json"})
            if r.status_code in (400, 404):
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


def served_release() -> str:
    """The release the live PANTHER API serves now (never cached; 'not reachable' on failure)."""
    try:
        r = requests.get(f"{PANTHER_API}/supportedgenomes", timeout=60, headers={"Accept": "application/json"})
        r.raise_for_status()
        return str(r.json()["search"]["product"]["version"])
    except (requests.RequestException, ValueError, KeyError) as e:
        return f"not reachable ({type(e).__name__})"


def main() -> None:
    """Write the analysis report for FAMILY."""
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the pinned PANTHER release")
    msa = release.alignment(FAMILY)
    full = release.sequences(FAMILY)
    leaves = tree.leaves_below(tree.root)
    internal = [an for an in tree.nodes if not tree.is_leaf(an)]
    out: list[str] = []
    w = out.append

    def ptn(an: str) -> str:
        return tree.ptn_of.get(an, an)

    def acc(an: str) -> str:
        return tree.leaf(an).accession

    def org(an: str) -> str:
        return tree.leaf(an).organism

    def species(an: str) -> int:
        return len({org(x) for x in tree.leaves_below(an)})

    def taxon(an: str) -> str:
        n = tree.nodes[an]
        if n.taxon:
            return n.taxon
        after, before = tree.taxon_bounds(an)
        return f"after {after or '?'}, before {'/'.join(before)}"

    def describe(an: str) -> str:
        if tree.is_leaf(an):
            return f"{ptn(an)} leaf {org(an)} UniProtKB:{acc(an)}"
        return (f"{ptn(an)} {tree.nodes[an].event} {taxon(an)} leaves={len(tree.leaves_below(an))} "
                f"species={species(an)}")

    def lineage_of(an: str) -> str:
        taxa = [tree.nodes[x].taxon for x in tree.lineage(an)]
        for name in LINEAGES:
            if name in taxa:
                return name
        return f"other ({org(an)})"

    w(f"# {FAMILY} family analysis (generated by family_analysis.py; do not edit)")
    w(f"tree, alignment and sequences: pinned PANTHER release {manifest['release']} "
      f"({manifest['source']}, last modified {manifest['source_last_modified']})")
    w(f"release served by the live PANTHER API when this was run: {served_release()} "
      f"(not used for the tree or the alignment)")
    w("")

    # ---- 1. topology ------------------------------------------------------------------
    w("## 1. Tree")
    events = Counter(tree.nodes[an].event for an in internal)
    w(f"leaves {len(leaves)} in {species(tree.root)} species; internal nodes {len(internal)}; "
      f"events {dict(sorted(events.items()))}; alignment rows {len(msa)}; "
      f"alignment columns {len(next(iter(msa.values())))}")
    w(f"root: {describe(tree.root)}")
    for c in tree.nodes[tree.root].children:
        w(f"  root child: {describe(c)}")
    w("leaves per lineage (first matching speciation taxon of "
      f"{', '.join(LINEAGES)}): "
      + "; ".join(f"{k}={v}" for k, v in sorted(Counter(lineage_of(x) for x in leaves).items())))
    w("subfamily clades (nodes whose subfamily differs from the parent's):")
    sf_roots: list[str] = []
    for an in tree.nodes:
        parent = tree.nodes[an].parent
        if parent is None or tree.subfamily_of.get(an) != tree.subfamily_of.get(parent):
            sf_roots.append(an)
    sf_leaves = Counter(tree.subfamily_of.get(x, "") for x in leaves)
    for an in sf_roots:
        sf = tree.subfamily_of.get(an, "")
        orgs = Counter(org(x) for x in tree.leaves_below(an))
        w(f"  {sf} at {describe(an)}; leaves assigned to this subfamily in the whole tree: {sf_leaves[sf]}; "
          f"organisms below the node: " + " ".join(f"{o}={n}" for o, n in sorted(orgs.items())))
    w("duplication nodes:")
    for an in internal:
        if tree.nodes[an].event == "DUPLICATION":
            w(f"  {describe(an)}: " + " | ".join(describe(c) for c in tree.nodes[an].children))
    w("every internal node (depth = edges from the root):")
    for an in internal:
        w(f"  depth {tree.depth(an)} {describe(an)} subfamily {tree.subfamily_of.get(an, '-')}")
    w("")

    # ---- 2. PAINT rows ----------------------------------------------------------------
    w("## 2. PAINT rows mapped on the tree")
    paint: list[list[str]] = []
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) >= 7 and row[1].startswith("PTN"):
                paint.append(row)
    for row in paint:
        node, term, aspect, ev, neg, seeds = row[1:7]
        an = tree.an_of.get(node)
        if an is None:
            w(f"{ev} {node} {term}: NODE NOT IN THE PINNED TREE")
            continue
        w(f"{ev} {node} {term} ({aspect}) negated={neg} date={row[-1]}: {describe(an)}")
        seed_leaves = []
        for seed in filter(None, seeds.split("|")):
            leaf = tree.find_leaf(seed)
            if leaf is None:  # an id the tree does not carry (TAIR locus codes): the release's alias table
                hits = {tree.find_leaf(f"UniProtKB:{a}") for a in release.alias_accessions(seed)} - {None}
                leaf = hits.pop() if len(hits) == 1 else None
            if leaf is None:
                w(f"    seed {seed}: not resolved to a leaf of this tree")
                continue
            seed_leaves.append(leaf)
            branch = next((c for c in tree.nodes[an].children if tree.is_ancestor(c, leaf)), None)
            w(f"    seed {seed}: leaf {ptn(leaf)} {org(leaf)} UniProtKB:{acc(leaf)} "
              f"({lineage_of(leaf)}; subfamily {tree.subfamily_of.get(leaf)}) under branch "
              f"{describe(branch) if branch else 'the node itself'}")
        if seed_leaves:
            top = seed_leaves[0]
            for leaf in seed_leaves[1:]:
                top = tree.mrca(top, leaf)
            w(f"    common ancestor of the resolved seeds: {describe(top)}, "
              f"{tree.depth(top) - tree.depth(an)} steps below the PAINT node")
            lin = Counter(lineage_of(x) for x in tree.leaves_below(an))
            seeded = {lineage_of(x) for x in seed_leaves}
            w("    lineages below the PAINT node with no seed: "
              + ("; ".join(f"{k} ({v} leaves)" for k, v in sorted(lin.items()) if k not in seeded) or "none"))
    w("")

    # ---- 3. architecture --------------------------------------------------------------
    w("## 3. Leaf architecture relative to the family model")
    w(f"The alignment holds model (match) columns only. 'nterm' = residues of the leaf's full-length "
      f"PANTHER sequence before its first aligned residue; 'model' = aligned residues. Classes: "
      f"fragment = model < {MIN_MODEL_RESIDUES}; single-chain = nterm >= {SINGLE_CHAIN_MIN_NTERM}; "
      f"split = nterm <= {SPLIT_MAX_NTERM}; otherwise intermediate. These are length classes of the "
      f"deposited sequences, not assays.")
    emb: dict[str, list[tuple[int, bool]] | None] = {}
    arch: dict[str, str] = {}
    nterm: dict[str, int] = {}
    model: dict[str, int] = {}
    for leaf in leaves:
        seq = full.get(tree.nodes[leaf].long_id, "")
        e = embed_row(msa[leaf], seq) if seq else None
        emb[leaf] = e
        model[leaf] = sum(c != "-" for c in msa[leaf])
        # embed_row gives the earliest possible position where a residue is not forced, so the
        # start of the aligned region is taken from the first forced residue, counting back the
        # aligned residues before it (exact when nothing was left out between them).
        nterm[leaf] = -1
        if e:
            placed = [(p, certain) for p, certain in e if p]
            k = next((i for i, (_, certain) in enumerate(placed) if certain), None)
            if k is not None:
                nterm[leaf] = placed[k][0] - 1 - k
        if model[leaf] < MIN_MODEL_RESIDUES:
            arch[leaf] = "fragment"
        elif nterm[leaf] >= SINGLE_CHAIN_MIN_NTERM:
            arch[leaf] = "single-chain"
        elif 0 <= nterm[leaf] <= SPLIT_MAX_NTERM:
            arch[leaf] = "split"
        else:
            arch[leaf] = "intermediate"
    by_lin: dict[str, Counter] = defaultdict(Counter)
    for leaf in leaves:
        by_lin[lineage_of(leaf)][arch[leaf]] += 1
    for lin, cnt in sorted(by_lin.items()):
        w(f"  {lin}: " + ", ".join(f"{k}={v}" for k, v in sorted(cnt.items())))
    w("  all leaves: " + ", ".join(f"{k}={v}" for k, v in sorted(Counter(arch.values()).items())))
    ref_leaf = tree.find_leaf(f"UniProtKB:{REFERENCE}")
    if ref_leaf is None:
        raise SystemExit(f"{REFERENCE} is not a leaf of {FAMILY}")
    ref_emb = emb[ref_leaf]
    assert ref_emb is not None
    ref_forced = [p for p, certain in ref_emb if p and certain]
    w(f"  reference UniProtKB:{REFERENCE}: full length {len(full[tree.nodes[ref_leaf].long_id])}, nterm "
      f"{nterm[ref_leaf]}, model {model[ref_leaf]}; first and last uniquely placed aligned positions "
      f"{ref_forced[0]} and {ref_forced[-1]}")
    w("leaves that are not single-chain or split by these classes (fragment or intermediate), and every "
      "leaf with a branch length >= 0.3:")
    for leaf in leaves:
        bl = tree.nodes[leaf].branch_length or 0.0
        if arch[leaf] in ("fragment", "intermediate") or bl >= 0.3:
            w(f"  {ptn(leaf)} {org(leaf)} UniProtKB:{acc(leaf)} {tree.subfamily_of.get(leaf)} {arch[leaf]}: "
              f"full {len(full.get(tree.nodes[leaf].long_id, ''))}, nterm {nterm[leaf]}, model {model[leaf]}, "
              f"branch {bl}")
    w("split-subunit partner genes (the ATP-grasp subunit) in the pinned release:")
    for tax, gene in PARTNER_GENES:
        hits = get_json(f"{UNIPROT}/search", f"partner-{tax}-{gene}.json",
                        {"query": f"gene_exact:{gene} AND organism_id:{tax}", "fields": "accession,reviewed,length",
                         "size": 25})
        for h in hits.get("results", []):
            a = h["primaryAccession"]
            where = sorted({fam for fam, _ in release.locate_accession(a)})
            w(f"  {gene} (taxon {tax}) UniProtKB:{a} {h['entryType']} length {h['sequence']['length']}: "
              f"PANTHER family {', '.join(where) or 'not a leaf of any tree in the pinned release'}")
    w("")

    # ---- 4. key residues --------------------------------------------------------------
    w("## 4. Key residues read at their alignment column")
    ref_entry = get_json(f"{UNIPROT}/{REFERENCE}.json", f"uniprot-{REFERENCE}.json")
    ref_seq = ref_entry["sequence"]["value"]
    pinned_ref = full[tree.nodes[ref_leaf].long_id]
    w(f"reference UniProtKB:{REFERENCE} sequence version {ref_entry['entryAudit']['sequenceVersion']}, "
      f"length {len(ref_seq)}; pinned PANTHER full-length sequence identical to current UniProt: "
      f"{ref_seq == pinned_ref}")
    # Only uniquely placed reference positions are mapped to a column: where embed_row could
    # place a residue on either side of a left-out stretch the position is not trusted.
    col_of = {p: (i, certain) for i, (p, certain) in enumerate(ref_emb) if p and certain}
    sites: list[tuple[int, str, str]] = []
    outside: list[str] = []
    for f in ref_entry.get("features", []):
        if f["type"] not in ("Active site", "Binding site"):
            continue
        s, e = f["location"]["start"]["value"], f["location"]["end"]["value"]
        what = f.get("description") or f.get("ligand", {}).get("name", "")
        evid = ",".join(sorted({f"{x.get('evidenceCode')}|{x.get('source', '')}:{x.get('id', '')}"
                                for x in f.get("evidences", [])}))
        label = f"{f['type']} {s}{'' if s == e else f'-{e}'} ({what}; {evid})"
        if s != e:
            inside = sum(p in col_of for p in range(s, e + 1))
            outside.append(f"{label}: range feature, {inside} of {e - s + 1} positions aligned; not scored per residue")
        elif s in col_of:
            sites.append((s, ref_seq[s - 1], f"UniProt {f['type']} ({what}; {evid})"))
        else:
            outside.append(f"{label}: not at a uniquely placed aligned position (outside the model region)")
    for pos, (aa, role) in sorted(LITERATURE_SITES.items()):
        ok = ref_seq[pos - 1] == aa
        if not ok or pos not in col_of:
            outside.append(f"literature site {aa}{pos}: reference residue {ref_seq[pos - 1]}, "
                           f"aligned {pos in col_of}; NOT USED")
            continue
        sites.append((pos, aa, f"PMID:31873304 ({role})"))
    sites.sort()
    w("UniProt features of the reference not scored:")
    for line in outside:
        w(f"  {line}")
    w("scored sites (reference numbering; column is 1-based; 'certain' = the row embeds uniquely there):")
    for pos, aa, src in sites:
        col, certain = col_of[pos]
        counts = Counter(msa[x][col] for x in leaves)
        w(f"  {aa}{pos} column {col + 1} certain={certain}; {src}; residues over {len(leaves)} leaves: "
          + " ".join(f"{k}={v}" for k, v in counts.most_common()))
    ref_pattern = "".join(aa for _, aa, _ in sites)
    cols = [col_of[pos][0] for pos, _, _ in sites]

    def pattern(leaf: str) -> str:
        return "".join(msa[leaf][c] for c in cols)

    w(f"reference pattern at {'/'.join(f'{aa}{pos}' for pos, aa, _ in sites)}: {ref_pattern}")
    w("Rule applied to every leaf: a leaf is 'intact' when its row carries the reference residue at every "
      "scored column; 'gap' when it differs only by alignment gaps (the row does not cover the column, so "
      "nothing is known about the residue); 'substituted' when at least one column holds a different residue.")
    state: dict[str, str] = {}
    for leaf in leaves:
        pat = pattern(leaf)
        if pat == ref_pattern:
            state[leaf] = "intact"
        elif all(a == b or a == "-" for a, b in zip(pat, ref_pattern)):
            state[leaf] = "gap"
        else:
            state[leaf] = "substituted"
    w("  all leaves: " + ", ".join(f"{k}={v}" for k, v in sorted(Counter(state.values()).items())))
    for lin in sorted(by_lin):
        cnt = Counter(state[x] for x in leaves if lineage_of(x) == lin)
        w(f"  lineage {lin}: " + ", ".join(f"{k}={v}" for k, v in sorted(cnt.items())))
    for sf in sorted(sf_leaves):
        cnt = Counter(state[x] for x in leaves if tree.subfamily_of.get(x) == sf)
        w(f"  subfamily {sf}: " + ", ".join(f"{k}={v}" for k, v in sorted(cnt.items())))
    for a_class in sorted(set(arch.values())):
        cnt = Counter(state[x] for x in leaves if arch[x] == a_class)
        w(f"  architecture {a_class}: " + ", ".join(f"{k}={v}" for k, v in sorted(cnt.items())))
    def own_positions(leaf: str) -> str:
        """Site residues in the leaf's own numbering ('?' where the row does not embed uniquely)."""
        e = emb[leaf]
        return " ".join("-" if msa[leaf][c] == "-" else f"{msa[leaf][c]}{e[c][0]}" if e and e[c][1]
                        else f"{msa[leaf][c]}?" for c in cols)

    def identity(leaf: str) -> str:
        pairs = [(a, b) for a, b in zip(msa[leaf], msa[ref_leaf]) if a != "-" and b != "-"]
        same = sum(a == b for a, b in pairs)
        return f"{same}/{len(pairs)} ({100 * same / len(pairs):.0f}%)" if pairs else "0/0"

    w("every leaf that is not intact (pattern in site order; own position of each aligned residue where "
      "the row embeds in the full-length sequence; current UniProt status):")
    for leaf in leaves:
        if state[leaf] == "intact":
            continue
        a = acc(leaf)
        own = own_positions(leaf)
        entry = get_json(f"{UNIPROT}/{a}.json", f"uniprot-{a}.json")
        if "sequence" in entry:
            pinned = full.get(tree.nodes[leaf].long_id, "")
            flags = [x for x in ("Fragment", "Precursor") if x in json.dumps(entry.get("proteinDescription", {}).get("flag", {}))]
            status = (f"{entry['entryType']}; {entry.get('proteinExistence')}; current length "
                      f"{entry['sequence']['length']}; pinned sequence identical to current: "
                      f"{pinned == entry['sequence']['value']}" + (f"; flag {','.join(flags)}" if flags else ""))
        else:
            status = f"no current UniProt sequence ({entry.get('entryType', 'not found')})"
        w(f"  {state[leaf]} {ptn(leaf)} {org(leaf)} UniProtKB:{a} {tree.subfamily_of.get(leaf)} {arch[leaf]} "
          f"full {len(full.get(tree.nodes[leaf].long_id, ''))} model {model[leaf]} branch "
          f"{tree.nodes[leaf].branch_length}: {pattern(leaf)} [{own}]; identity to the reference over "
          f"co-aligned columns {identity(leaf)}; {status}")
    w("alignment windows (7 columns either side) at every column where a leaf holds a residue other than the "
      "reference's; 'others' = residues of all other leaves at that column:")
    for leaf in leaves:
        for (pos, aa, _), c in zip(sites, cols):
            if msa[leaf][c] in ("-", aa):
                continue
            others = Counter(msa[x][c] for x in leaves if x != leaf)
            w(f"  {org(leaf)} UniProtKB:{acc(leaf)} at {aa}{pos}: leaf {msa[leaf][max(0, c - 7):c + 8]} | reference "
              f"{msa[ref_leaf][max(0, c - 7):c + 8]} | others " + " ".join(f"{k}={v}" for k, v in others.most_common()))
    w("every leaf (tree order): node, organism, accession, subfamily, lineage, architecture, full length, "
      "nterm, model residues, branch length, site pattern, state, [site residues in own numbering]:")
    for leaf in leaves:
        w(f"  {ptn(leaf)} {org(leaf)} UniProtKB:{acc(leaf)} {tree.subfamily_of.get(leaf)} {lineage_of(leaf)} "
          f"{arch[leaf]} {len(full.get(tree.nodes[leaf].long_id, ''))} {nterm[leaf]} {model[leaf]} "
          f"{tree.nodes[leaf].branch_length} {pattern(leaf)} {state[leaf]} [{own_positions(leaf)}]")
    w("")

    # ---- 5. experimental annotations --------------------------------------------------
    w("## 5. Experimental GO annotations of tree leaves (QuickGO)")
    gene_accs: dict[str, set[str]] = {}
    unresolved: list[str] = []
    for leaf in leaves:
        a = acc(leaf)
        accs = {a}
        entry = get_json(f"{UNIPROT}/{a}.json", f"uniprot-{a}.json")
        gene = (entry.get("genes") or [{}])[0].get("geneName", {}).get("value")
        tax = entry.get("organism", {}).get("taxonId")
        if "sequence" not in entry:
            unresolved.append(f"{org(leaf)} UniProtKB:{a} ({entry.get('entryType', 'not found')})")
        if gene and tax:
            hits = get_json(f"{UNIPROT}/search", f"gene-{a}.json",
                            {"query": f'gene_exact:"{gene}" AND organism_id:{tax}', "fields": "accession", "size": 100})
            accs |= {h["primaryAccession"] for h in hits.get("results", [])}
        gene_accs[leaf] = accs
    leaf_of_acc: dict[str, str] = {}
    shared: set[str] = set()
    for leaf, accs in gene_accs.items():
        for a in accs:
            if a in leaf_of_acc and leaf_of_acc[a] != leaf:
                shared.add(a)
            leaf_of_acc.setdefault(a, leaf)
    for leaf in leaves:  # a leaf's own accession always maps to itself
        leaf_of_acc[acc(leaf)] = leaf
    w(f"leaf accessions: {len(leaves)}; accessions queried after expanding each leaf to the UniProt entries "
      f"sharing its primary gene name and organism: {len(leaf_of_acc)}; accessions reached from more than one "
      f"leaf (kept on the first, e.g. same-named paralogs): {len(shared)}")
    w("leaves with no current UniProt sequence (queried by the leaf accession only): "
      + ("; ".join(unresolved) or "none"))
    all_accs = sorted(leaf_of_acc)
    rows: list[dict] = []
    for k in range(0, len(all_accs), 40):
        page = 1
        while True:
            data = get_json(f"{QUICKGO}/annotation/search", f"quickgo-{k}-{page}.json",
                            {"geneProductId": ",".join(all_accs[k:k + 40]), "limit": 200, "page": page})
            rows.extend(data["results"])
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    exp = [r for r in rows if r["goEvidence"] in EXPERIMENTAL]
    w(f"annotation rows returned: {len(rows)}; by evidence code: "
      + " ".join(f"{k}={v}" for k, v in sorted(Counter(r['goEvidence'] for r in rows).items())))
    paint_terms = list(dict.fromkeys(r[2] for r in paint))
    for term in paint_terms:
        n = sum(r["goId"] == term and r["geneProductId"] == f"UniProtKB:{REFERENCE}" for r in exp)
        w(f"positive control: experimental rows for {term} on UniProtKB:{REFERENCE}: {n}")
    descendants: dict[str, set[str]] = {}
    for term in paint_terms:
        data = get_json(f"{QUICKGO}/ontology/go/terms/{term}/descendants", f"descendants-{term.replace(':', '_')}.json",
                        {"relations": "is_a,part_of"})
        descendants[term] = set((data.get("results") or [{}])[0].get("descendants", [])) | {term}
        w(f"{term}: {len(descendants[term]) - 1} is_a/part_of descendants fetched from QuickGO")
    w("experimental rows (aspect, term, qualifier, evidence, reference, annotated accession -> tree leaf, "
      "lineage, assigned_by; '*' = the PAINT term or a descendant of one):")
    seen: set[tuple] = set()
    for r in sorted(exp, key=lambda r: (r["goAspect"], r["goId"], r["geneProductId"], r["reference"])):
        a = r["geneProductId"].split(":")[1].split("-")[0]
        key = (r["geneProductId"], r["goId"], r["goEvidence"], r["reference"], r["qualifier"])
        if key in seen or a not in leaf_of_acc:
            continue
        seen.add(key)
        leaf = leaf_of_acc[a]
        star = "*" if any(r["goId"] in d for d in descendants.values()) else " "
        w(f" {star}{r['goAspect'][:1].upper()} {r['goId']} {r['qualifier']} {r['goEvidence']} {r['reference']} "
          f"{r['geneProductId']} {r.get('symbol')} -> {org(leaf)} UniProtKB:{acc(leaf)} [{lineage_of(leaf)}] "
          f"assigned_by {r['assignedBy']}")
    w("experimental support for each PAINT term (the term or a descendant), by lineage of the annotated leaf:")
    for term in paint_terms:
        lin = defaultdict(set)
        for r in exp:
            a = r["geneProductId"].split(":")[1].split("-")[0]
            if r["goId"] in descendants[term] and a in leaf_of_acc and "NOT" not in r["qualifier"]:
                lin[lineage_of(leaf_of_acc[a])].add(f"{org(leaf_of_acc[a])}:{acc(leaf_of_acc[a])}")
        w(f"  {term}: " + ("; ".join(f"{k}: {', '.join(sorted(v))}" for k, v in sorted(lin.items())) or "none"))
    w("IBA rows on the leaf accessions themselves, per PAINT term, and leaves that do not carry the row:")
    leaf_accs = {acc(x): x for x in leaves}
    for row in paint:
        node, term = row[1], row[2]
        have = {r["geneProductId"].split(":")[1] for r in rows
                if r["goEvidence"] == "IBA" and r["goId"] == term and r["geneProductId"].split(":")[1] in leaf_accs}
        quals = Counter(r["qualifier"] for r in rows if r["goEvidence"] == "IBA" and r["goId"] == term
                        and r["geneProductId"].split(":")[1] in leaf_accs)
        missing = [x for x in leaves if acc(x) not in have]
        w(f"  {node} {term}: IBA on {len(have)} of {len(leaves)} leaf accessions; qualifiers "
          f"{dict(quals)}; without the row: {len(missing)} "
          f"({', '.join(f'{k}={v}' for k, v in sorted(Counter(arch[x] for x in missing).items())) or '-'}; "
          f"{', '.join(f'{k}={v}' for k, v in sorted(Counter(state[x] for x in missing).items())) or '-'})")
        w("    leaves without the row: "
          + (", ".join(f"{org(x)}:{acc(x)}({arch[x]},{state[x]})" for x in missing) or "none"))
        w("    not intact at the scored sites but carrying the IBA: "
          + (", ".join(f"{org(x)}:{acc(x)}({state[x]},{arch[x]})" for x in leaves
                       if state[x] != "intact" and acc(x) in have) or "none"))

    (HERE / f"{FAMILY}-analysis.txt").write_text("\n".join(out) + "\n")
    print(f"wrote {FAMILY}-analysis.txt ({len(out)} lines)")


if __name__ == "__main__":
    main()
