"""Tree, alignment and experimental-annotation check for the PANTHER family of this folder.

Run from the repository root, after ``just fetch-panther-release`` (once per machine):

    uv run python interpro/panther/PTHR12879/family_analysis.py

Nothing about the result is hard-coded. Inputs:

* the family tree, family alignment and full-length leaf sequences of the pinned PANTHER
  release (``.cache/panther_release/``, read through ``ai_gene_review.etl.panther_release``;
  the live PANTHER services are only asked which release they serve today);
* the PAINT rows in ``<FAMILY>-paint.tsv``;
* the reference residues: the histidines inside the UniProt ``Motif`` features of
  ``REFERENCE`` (its three histidine boxes), fetched from UniProt;
* the current UniProt entry of every leaf that deviates at a reference column;
* the five residues that start two positions after histidine box 1 (``POST_BOX1``): the
  region a mouse DES1/DES2 chimera study (PMID:15474011) reports as important for C-4
  hydroxylase activity, with the pattern it gives (``XAFGY``, X = T/A/V, Y = T/N);
* GO annotations of all tree leaves from QuickGO, queried by gene product and filtered on
  the evidence-code and term-id fields (never on the term-name field, which this call
  shape returns empty).

Positions are in each protein's own numbering, obtained by laying the PANTHER alignment
row back onto the full-length sequence of the release (PANTHER rows leave out unaligned
stretches, so counting along a row is not safe).

Raw payloads are cached under the git-ignored ``.cache/``; delete that folder to refresh.
Output: ``<FAMILY>-analysis.txt`` beside this script (committed).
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

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "panther_family_analysis" / FAMILY
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
UNIPROT = "https://rest.uniprot.org/uniprotkb"
#: Sequence whose UniProt histidine-box motif features define the columns to check.
REFERENCE = "O15121"
#: Leaf used as the positive control of the QuickGO query (must return experimental rows).
POSITIVE_CONTROL = "O15121"
#: (offset from the last residue of histidine box 1, length) of the region of PMID:15474011.
POST_BOX1 = (2, 5)
POST_BOX1_PATTERN = re.compile(r"[TAV]AFG[TN]")
#: Leaves whose post-box-1 string is printed one by one.
REGION_SHOW = ["O15121", "O09005", "Q5F3C1", "Q6QHC5", "Q8R2F2", "Q3TS87", "M0R9Z4", "W5NC83", "F6QVV3",
               "Q7SYZ6", "F1QW74", "Q7T3B5", "Q94515", "G5EC63", "O44186", "O59715", "Q5AJX2", "C4R613",
               "Q9ZPH4", "Q55D94", "Q583N4", "Q7NHN4", "Q89CD6"]
EXPERIMENTAL = {"EXP", "IDA", "IMP", "IGI", "IPI", "IEP", "HDA", "HMP", "HGI", "HEP", "HTP"}
LEAF = "LEAF"


def get_json(url: str, name: str, params: dict | None = None, allow_missing: bool = False) -> dict:
    """GET a JSON payload, cached under ``.cache/`` (delete the cache to refresh)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, timeout=120, headers={"Accept": "application/json"})
            if allow_missing and r.status_code in (400, 404):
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


def main() -> None:
    out: list[str] = []
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the pinned PANTHER release")
    aln = FamilyAlignment(tree, release.alignment(FAMILY), release.sequences(FAMILY))
    nodes = tree.nodes
    ptn = tree.ptn_of
    leaves = tree.leaves_below(tree.root)
    internal = [an for an in nodes if nodes[an].event != LEAF]

    def acc(an: str) -> str:
        return tree.leaf(an).accession

    def org(an: str) -> str:
        return tree.leaf(an).organism

    def place(an: str) -> str:
        n = nodes[an]
        if n.event == LEAF:
            return f"leaf {org(an)} UniProtKB:{acc(an)}"
        if n.event == "SPECIATION" and n.taxon:
            return f"SPECIATION {n.taxon}"
        after, before = tree.taxon_bounds(an)
        return f"{n.event} after {after or '-'} before {'/'.join(before)}"

    def describe(an: str) -> str:
        below = tree.leaves_below(an)
        if nodes[an].event == LEAF:
            return f"{ptn[an]} {place(an)}"
        return f"{ptn[an]} {place(an)}, {len(below)} leaves in {len({org(x) for x in below})} species"

    out.append(f"# {FAMILY} family analysis")
    out.append(f"Pinned PANTHER release read: {manifest.get('release')} "
               f"(bundle last modified {manifest.get('source_last_modified')})")
    try:
        live = requests.get(f"{PANTHER_API}/supportedgenomes", timeout=60,
                            headers={"Accept": "application/json"}).json()
        served = live.get("search", {}).get("product", {}).get("version")
    except (requests.RequestException, ValueError) as e:
        served = f"not reachable ({type(e).__name__})"
    out.append(f"Release served by the live PANTHER API today: {served} "
               f"(not used for the tree or alignment below)")

    # ---- 1. tree ----
    out.append("")
    out.append("## 1. Tree")
    out.append(f"leaves {len(leaves)} in {len({org(x) for x in leaves})} species; internal nodes {len(internal)}; "
               f"event types {dict(Counter(nodes[an].event for an in internal))}")
    out.append(f"root {describe(tree.root)}")
    for c in nodes[tree.root].children:
        out.append(f"  root child {describe(c)}")

    def subfamily(an: str) -> str:
        return tree.subfamily_of.get(an, "")

    sf_roots: dict[str, list[str]] = {}
    for an in nodes:
        parent = nodes[an].parent
        sf = subfamily(an)
        if sf and (parent is None or subfamily(parent) != sf):
            sf_roots.setdefault(sf, []).append(an)
    out.append("")
    out.append("Subfamilies (topmost node carrying each subfamily id; leaves labelled with it; organisms):")
    for sf in sorted(sf_roots, key=lambda s: int(s.split("SF")[1])):
        labelled = [x for x in leaves if subfamily(x) == sf]
        orgs = Counter(org(x) for x in labelled)
        for r in sf_roots[sf]:
            out.append(f"  {sf} at {describe(r)}; leaves labelled {sf}: {len(labelled)}")
        out.append(f"    organisms: {' '.join(f'{o}:{n}' for o, n in sorted(orgs.items()))}")

    paint_rows = []
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) >= 7 and row[1].startswith("PTN"):
                paint_rows.append(row)
    out.append("")
    out.append("PAINT rows mapped on the tree:")
    for row in paint_rows:
        node, term, aspect, ev, neg, seeds = row[1:7]
        an = tree.an_of.get(node)
        if an is None:
            out.append(f"{ev} {node} {term}: NODE NOT IN TREE")
            continue
        out.append(f"{ev} {node} {term} {aspect} negated={neg}: {describe(an)}; "
                   f"path from root {' > '.join(ptn[x] for x in tree.lineage(an))}")
        for c in nodes[an].children:
            out.append(f"  child of {node}: {describe(c)}")
        parent = nodes[an].parent
        if parent:
            for s in nodes[parent].children:
                if s != an:
                    out.append(f"  sister of {node}: {describe(s)}")
        for tok in seeds.split("|"):
            leaf = tree.find_leaf(tok)
            if leaf is None:
                for alias in release.alias_accessions(tok):
                    leaf = leaf or tree.find_leaf(f"UniProtKB:{alias}")
            if leaf is None:
                out.append(f"  seed {tok}: not resolved to a leaf")
            else:
                out.append(f"  seed {tok}: {ptn[leaf]} {org(leaf)} UniProtKB:{acc(leaf)} {subfamily(leaf)}, "
                           f"{len(tree.path(an, leaf)) - 1} steps below {node}")

    out.append("")
    out.append("All internal nodes (depth; node; event and taxon; leaves; species; subfamily label):")
    def child_index(x: str) -> int:
        parent = nodes[x].parent
        return 0 if parent is None else nodes[parent].children.index(x)

    for an in sorted(internal, key=lambda a: [child_index(x) for x in tree.lineage(a)]):
        out.append(f"  {tree.depth(an):2d} {describe(an)} {subfamily(an)}")

    # ---- 2. alignment ----
    out.append("")
    out.append("## 2. Alignment (family alignment of the pinned release)")
    ref_an = tree.find_leaf(f"UniProtKB:{REFERENCE}")
    ref_entry = get_json(f"{UNIPROT}/{REFERENCE}.json", f"{REFERENCE}.json")
    ref_seq = ref_entry["sequence"]["value"]
    out.append(f"rows {len(aln.rows)}; leaves with a row {sum(x in aln.rows for x in leaves)} of {len(leaves)}; "
               f"columns {len(aln.rows[ref_an])}")
    out.append(f"reference UniProtKB:{REFERENCE} sequence version {ref_entry['entryAudit']['sequenceVersion']} "
               f"length {len(ref_seq)}; PANTHER full-length sequence equals the UniProt sequence: "
               f"{aln.sequence(ref_an) == ref_seq}")
    ref_emb = aln.embedding(ref_an)
    sites: list[tuple[int, int, str]] = []  # (position, column, motif name)
    for f in ref_entry.get("features", []):
        if f["type"] != "Motif":
            continue
        start, end = f["location"]["start"]["value"], f["location"]["end"]["value"]
        ev = ",".join(sorted({e.get("evidenceCode", "") for e in f.get("evidences", [])}))
        out.append(f"reference motif {f.get('description')}: {start}-{end} {ref_seq[start - 1:end]} (UniProt evidence {ev})")
        for pos in range(start, end + 1):
            if ref_seq[pos - 1] == "H":
                col = column_of_position(ref_emb, pos)
                if col is None:
                    out.append(f"  H{pos}: not in an alignment column")
                else:
                    sites.append((pos, col, f.get("description", "")))
                    out.append(f"  H{pos} = alignment column {col + 1}")
    cols = [c for _, c, _ in sites]

    def state(an: str, col: int) -> str:
        ch = aln.rows[an][col]
        return ch.upper() if ch.isalpha() else "-"

    def pattern(an: str) -> str:
        return "".join(state(an, c) for c in cols)

    def own(an: str, col: int) -> str:
        """Residue and own-numbering position at a column ('?' when it cannot be placed)."""
        ch = state(an, col)
        if ch == "-":
            return "-"
        emb = aln.embedding(an)
        if emb is None:
            return f"{ch}?"
        pos, certain = emb[col]
        return f"{ch}{pos}" if pos and certain else f"{ch}?"

    box_names = list(dict.fromkeys(name for _, _, name in sites))

    def box_window(an: str, name: str) -> str:
        """Row residues from the first to the last histidine column of one box."""
        box_cols = [c for _, c, n in sites if n == name]
        return "".join(ch.upper() for ch in aln.rows[an][box_cols[0]:box_cols[-1] + 1] if ch.isalpha()) or "-"

    ref_pattern = pattern(ref_an)
    out.append(f"reference pattern at the {len(cols)} histidine columns: {ref_pattern}")
    counts = Counter(pattern(x) for x in leaves)
    out.append(f"patterns over all {len(leaves)} leaves: {dict(counts.most_common())}")

    def tally(an: str) -> str:
        below = tree.leaves_below(an)
        ok = sum(pattern(x) == ref_pattern for x in below)
        return f"{ok} of {len(below)} leaves carry {ref_pattern}"

    out.append("Histidine-box pattern by clade:")
    shown: list[str] = []
    for an in ([tree.root] + list(nodes[tree.root].children)
               + [tree.an_of[r[1]] for r in paint_rows if r[1] in tree.an_of]
               + [r for sf in sf_roots for r in sf_roots[sf]]
               + [an for an in internal if tree.depth(an) <= 3]
               + [an for an in internal if nodes[an].event == "DUPLICATION" and len(tree.leaves_below(an)) >= 4]):
        if an in shown:
            continue
        shown.append(an)
        out.append(f"  under {describe(an)} [{subfamily(an)}]: {tally(an)}")
    out.append("By subfamily label of the leaf:")
    for sf in sorted(sf_roots, key=lambda s: int(s.split("SF")[1])):
        labelled = [x for x in leaves if subfamily(x) == sf]
        ok = sum(pattern(x) == ref_pattern for x in labelled)
        out.append(f"  {sf}: {ok} of {len(labelled)} leaves carry {ref_pattern}")

    deviants = [x for x in leaves if pattern(x) != ref_pattern]
    out.append(f"Leaves deviating at a histidine column: {len(deviants)}")
    for x in deviants:
        seq = aln.sequence(x)
        row = "".join(c for c in aln.rows[x] if c.isalpha())
        entry = get_json(f"{UNIPROT}/{acc(x)}.json", f"{acc(x)}.json", allow_missing=True)
        if "sequence" in entry:
            cur = entry["sequence"]["value"]
            status = (f"current UniProt: {entry.get('entryType')}; {entry.get('proteinExistence')}; length {len(cur)}; "
                      f"same as PANTHER sequence: {cur == seq}; flags: "
                      f"{entry.get('proteinDescription', {}).get('flag', {}).get('value', 'none')}")
            if cur != seq:
                found = [f"{w}@{cur.find(w) + 1}" if cur.count(w) == 1 else f"{w}@{cur.count(w)} matches"
                         for w in (box_window(x, name) for name in box_names) if w != "-"]
                status += f"; box-column residues located in the current sequence: {' '.join(found)}"
            boxes = [f"{m.group(0)}@{m.start() + 1}" for m in re.finditer(r"H.{2,3}HH", cur)]
            first = re.search(r"H.{2,3}HH", cur)
            upstream = [f"{m.group(1)}@{m.start() + 1}"
                        for m in re.finditer(r"(?=(H.{3,4}H))", cur[:first.start()] if first else "")]
            status += (f"; H(x2-3)HH boxes in the current sequence: {' '.join(boxes) or 'none'}; "
                       f"H(x3-4)H upstream of the first of them: {' '.join(upstream) or 'none'}")
        else:
            status = (f"current UniProt: no sequence ({entry.get('entryType', 'not found')}; "
                      f"{(entry.get('inactiveReason') or {}).get('inactiveReasonType', '-')})")
        out.append(f"  {ptn[x]} {org(x)} UniProtKB:{acc(x)} {subfamily(x)} pattern {pattern(x)} "
                   f"[{' '.join(own(x, c) for c in cols)}] PANTHER length {len(seq) if seq else '?'} "
                   f"aligned residues {len(row)} branch {nodes[x].branch_length}; "
                   f"own residues over the box columns: {' '.join(box_window(x, name) for name in box_names)}; {status}")

    out.append("")
    out.append("All leaves (node; organism; accession; subfamily; full length; aligned residues; branch length; "
               "histidine pattern with own numbering):")
    for x in leaves:
        seq = aln.sequence(x)
        row = "".join(c for c in aln.rows[x] if c.isalpha())
        out.append(f"  {ptn[x]} {org(x)} UniProtKB:{acc(x)} {subfamily(x)} len {len(seq) if seq else '?'} "
                   f"aligned {len(row)} branch {nodes[x].branch_length} {pattern(x)} "
                   f"[{' '.join(own(x, c) for c in cols)}]")

    # Region after histidine box 1 (PMID:15474011), read from each leaf's own full-length
    # sequence at a fixed offset from its box-1 histidine (the stretch is not an alignment column
    # in every row, so it is not read from the alignment).
    box1_last_col = max(c for _, c, name in sites if name == box_names[0])

    def region(an: str) -> str:
        emb, seq = aln.embedding(an), aln.sequence(an)
        if emb is None or seq is None or state(an, box1_last_col) == "-":
            return "?"
        pos, certain = emb[box1_last_col]
        if not pos or not certain:
            return "?"
        return seq[pos + POST_BOX1[0] - 1:pos + POST_BOX1[0] - 1 + POST_BOX1[1]]

    out.append("")
    out.append(f"Region after histidine box 1: the {POST_BOX1[1]} residues starting {POST_BOX1[0]} positions after "
               f"the last box-1 histidine, in each leaf's own sequence (reference {REFERENCE}: {region(ref_an)}); "
               f"pattern tested: {POST_BOX1_PATTERN.pattern}; '?' = box-1 column gapped or not placeable")
    groups = [r for sf in sorted(sf_roots, key=lambda s_: int(s_.split("SF")[1])) for r in sf_roots[sf]
              if r != tree.root]
    groups += [an for an in internal if tree.depth(an) <= 3 and an not in groups]
    for an in groups:
        below = tree.leaves_below(an)
        cnt = Counter(region(x) for x in below)
        hit = sum(bool(POST_BOX1_PATTERN.fullmatch(region(x))) for x in below)
        out.append(f"  under {describe(an)} [{subfamily(an)}]: {hit} of {len(below)} match; "
                   f"strings {dict(cnt.most_common(8))}")
    out.append("  per leaf (string; match):")
    for x in leaves:
        if acc(x) in REGION_SHOW:
            out.append(f"    {org(x)} UniProtKB:{acc(x)} {subfamily(x)}: {region(x)} "
                       f"{bool(POST_BOX1_PATTERN.fullmatch(region(x)))}")

    # Columns that separate the two arms of the largest duplication (alignment inference only).
    dups = [an for an in internal if nodes[an].event == "DUPLICATION"]
    big = max(dups, key=lambda a: len(tree.leaves_below(a)))
    arms = sorted(nodes[big].children, key=lambda a: -len(tree.leaves_below(a)))[:2]
    out.append("")
    out.append(f"Columns separating the two largest arms of the largest duplication {describe(big)} "
               f"(each arm >=90% one residue, different between arms; reference numbering; alignment inference only):")
    out.append(f"  arm A {describe(arms[0])} [{subfamily(arms[0])}]; arm B {describe(arms[1])} [{subfamily(arms[1])}]")

    def consensus(group: list[str], col: int) -> tuple[str, float]:
        cnt = Counter(state(x, col) for x in group)
        aa, n = cnt.most_common(1)[0]
        return aa, n / len(group)

    a_leaves, b_leaves = tree.leaves_below(arms[0]), tree.leaves_below(arms[1])
    diag: list[tuple[int, int, str, str]] = []
    for col, (pos, certain) in enumerate(ref_emb):
        if not pos or not certain:
            continue
        (aa, fa), (ab, fb) = consensus(a_leaves, col), consensus(b_leaves, col)
        if aa != ab and fa >= 0.9 and fb >= 0.9 and "-" not in (aa, ab):
            diag.append((pos, col, aa, ab))
    out.append(f"  {len(diag)} columns: " + " ".join(f"{ref_seq[p - 1]}{p}:{a}/{b}" for p, _, a, b in diag))
    if diag:
        out.append("  Other clades scored at those columns (matches to arm A / arm B residue, of the columns occupied):")
        others = [c for c in nodes[big].children if c not in arms]
        others += [r for sf in sf_roots for r in sf_roots[sf] if r not in arms and r not in others and r != tree.root]
        sister_parent = nodes[big].parent
        while sister_parent is not None:
            others += [s for s in nodes[sister_parent].children
                       if s not in tree.lineage(big) and s not in others]
            sister_parent = nodes[sister_parent].parent
        for an in others:
            for x in tree.leaves_below(an)[:6]:
                a_hit = sum(state(x, c) == a for _, c, a, _ in diag)
                b_hit = sum(state(x, c) == b for _, c, _, b in diag)
                out.append(f"    under {ptn[an]} ({place(an)}) [{subfamily(an)}]: {org(x)} UniProtKB:{acc(x)} "
                           f"A {a_hit} / B {b_hit} of {len(diag)}")

    cons = []
    for col, (pos, certain) in enumerate(ref_emb):
        if pos and certain:
            aa, frac = consensus(leaves, col)
            if frac >= 0.95 and aa != "-":
                cons.append(f"{ref_seq[pos - 1]}{pos}({aa} {round(frac * len(leaves))}/{len(leaves)})")
    out.append(f"Reference positions whose column is >=95% one residue over all {len(leaves)} leaves: {' '.join(cons)}")

    # ---- 3. annotations ----
    out.append("")
    out.append("## 3. GO annotations of tree leaves (QuickGO)")
    accs = sorted({acc(x) for x in leaves if acc(x)})
    leaf_of = {acc(x): x for x in leaves}
    rows: list[dict] = []
    for k in range(0, len(accs), 40):
        page = 1
        while True:
            data = get_json(QUICKGO, f"quickgo-{k}-{page}.json",
                            {"geneProductId": ",".join(accs[k:k + 40]), "limit": 200, "page": page})
            rows.extend(data["results"])
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    hits = [r for r in rows if r["goEvidence"] in EXPERIMENTAL]
    out.append(f"annotation rows returned for {len(accs)} leaf accessions: {len(rows)} (all evidence codes); "
               f"evidence codes {dict(Counter(r['goEvidence'] for r in rows).most_common())}")
    control = [r for r in hits if r["geneProductId"].endswith(POSITIVE_CONTROL)]
    out.append(f"positive control: experimental rows on UniProtKB:{POSITIVE_CONTROL}: {len(control)}")
    paint_nodes = list(dict.fromkeys(r[1] for r in paint_rows if r[1] in tree.an_of))
    out.append(f"experimental rows: {len(hits)} on {len({r['geneProductId'] for r in hits})} gene products "
               "(aspect; term; qualifier; evidence; reference; with; leaf; assigned_by; PAINT nodes above the leaf):")
    seen = set()
    for r in sorted(hits, key=lambda r: (r["goAspect"], r["goId"], r["geneProductId"], r["reference"])):
        a = r["geneProductId"].split(":")[1].split("-")[0]
        src = ",".join(x["id"] for w in (r.get("withFrom") or []) for x in w["connectedXrefs"])
        key = (a, r["goId"], r["goEvidence"], r["reference"], r["qualifier"], src)
        if key in seen or a not in leaf_of:
            continue
        seen.add(key)
        x = leaf_of[a]
        under = [p for p in paint_nodes if tree.is_ancestor(tree.an_of[p], x)]
        out.append(f"  {r['goAspect'][:1].upper()} {r['goId']} {r['qualifier']} {r['goEvidence']} {r['reference']} "
                   f"with {src or '-'} UniProtKB:{a} {r.get('symbol')} [{org(x)} {subfamily(x)}] "
                   f"assigned_by {r['assignedBy']} under {','.join(under) or 'no PAINT node'}")
    out.append("Non-experimental, non-electronic rows on leaves (ISS, ISO, ISA, TAS, NAS, IC, ND; IBA counted below):")
    seen = set()
    for r in sorted(rows, key=lambda r: (r["goAspect"], r["goId"], r["geneProductId"], r["reference"])):
        if r["goEvidence"] in EXPERIMENTAL or r["goEvidence"] in {"IEA", "IBA"}:
            continue
        a = r["geneProductId"].split(":")[1].split("-")[0]
        src = ",".join(x["id"] for w in (r.get("withFrom") or []) for x in w["connectedXrefs"])
        key = (a, r["goId"], r["goEvidence"], r["reference"], src)
        if key in seen or a not in leaf_of:
            continue
        seen.add(key)
        out.append(f"  {r['goAspect'][:1].upper()} {r['goId']} {r['qualifier']} {r['goEvidence']} {r['reference']} "
                   f"with {src or '-'} UniProtKB:{a} {r.get('symbol')} [{org(leaf_of[a])}]")
    iba = [r for r in rows if r["goEvidence"] == "IBA"]
    out.append(f"IBA rows on tree leaves: {len(iba)}; by term and PAINT node:")
    by_term: Counter = Counter()
    for r in iba:
        src = [x["id"] for w in (r.get("withFrom") or []) for x in w["connectedXrefs"]]
        node = next((s for s in src if s.startswith("PTN")), "?")
        by_term[(r["goId"], r["qualifier"], node)] += 1
    for (go, qual, node), n in sorted(by_term.items()):
        out.append(f"  {go} {qual} from {node}: {n} leaves")
    watch = {acc(x) for x in deviants}
    for c in nodes[tree.root].children:
        if len(tree.leaves_below(c)) < len(leaves) / 2:
            watch |= {acc(x) for x in tree.leaves_below(c)}
    out.append("IBA rows on leaves that deviate at a histidine column or sit in the smaller root branch:")
    n_watch = 0
    for r in sorted(iba, key=lambda r: (r["geneProductId"], r["goId"])):
        a = r["geneProductId"].split(":")[1].split("-")[0]
        if a in watch:
            n_watch += 1
            src = ",".join(x["id"] for w in (r.get("withFrom") or []) for x in w["connectedXrefs"])
            out.append(f"  {r['goAspect'][:1].upper()} {r['goId']} {r['qualifier']} IBA {r['reference']} "
                       f"UniProtKB:{a} {r.get('symbol')} [{org(leaf_of[a])}] with {src}")
    if not n_watch:
        out.append(f"  none (watched accessions: {' '.join(sorted(watch)) or 'none'}; "
                   f"all-evidence rows on them: {sum(r['geneProductId'].split(':')[1].split('-')[0] in watch for r in rows)})")
    (HERE / f"{FAMILY}-analysis.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
