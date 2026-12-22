"""Tree, alignment and annotation check for this PANTHER family's PAINT rows.

Run from the repository root (after ``just fetch-panther-release``):

    uv run python interpro/panther/PTHR16839/tree_msa_check.py

The family is the name of the folder holding this script. Inputs:

* the PANTHER tree, family alignment and full-length leaf sequences of the release the
  repository is pinned to (``PANTHER_RELEASE``), read from the release database that
  ``just fetch-panther-release`` writes to the git-ignored ``.cache/panther_release/``.
  The live PANTHER ``treeinfo`` service is asked only which release it serves and how
  many leaves its tree of this family has, so that a newer live release is reported
  and not silently mixed in;
* ``<FAMILY>-paint.tsv`` (PAINT rows) and ``<FAMILY>-entries.csv`` (reviewed members);
* the UniProt entry (JSON) of every tree leaf, for review status, names, the current
  sequence and, on reviewed entries, signal/propeptide/peptide/amidation features;
* QuickGO, for the annotations of the tree leaves and for a comparator check of who
  carries a ligand-named pathway term (section 9). The query is first run for a
  (leaf, term) pair read from the PAINT seeds, which must return a non-electronic row;
  the script stops if it does not, because an empty answer from a malformed query
  looks the same as a true absence.

Network answers are cached under the git-ignored ``.cache/panther_family_checks/``.

What is and is not computed. The galanin "core" is found by the pattern ``CORE`` in each
leaf's full-length PANTHER sequence; nothing about which leaf has it is hard-coded.
Positions are 1-based on the leaf's own full-length sequence. "Basic pairs" are any two
consecutive K/R residues: they are candidate prohormone-convertase sites, not
demonstrated cleavages, and the report says so where a characterised peptide is known
to read through one. "Gly before the pair" marks a potential C-terminal amidation donor.
Residue states at the human anchor positions are read through the family alignment with
``embed_row``, which lays PANTHER's match-column row back onto the full-length sequence;
a leaf with a gap in the anchor's column is printed as ``-``, a leaf whose row cannot
be laid onto its sequence as ``~``, and a residue whose position is not forced (it could
sit on either side of a stretch PANTHER left out) in lower case.

Output: ``<FAMILY>-tree-msa-check.txt`` beside this script.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import requests

from ai_gene_review.etl.panther_families import PANTHER_RELEASE
from ai_gene_review.etl.panther_release import (
    FamilyTree,
    PantherRelease,
    column_of_position,
    embed_row,
)
from ai_gene_review.etl.panther_trees import served_release

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "panther_family_checks" / f"{PANTHER_RELEASE}-release-db"
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb"
UNIPROT = "https://rest.uniprot.org/uniprotkb"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
# Galanin message core: Gly-Trp-Thr-x-Asn-Ser-x-Gly-Tyr (galanin residues 1-9). The two
# x positions are left open so that substituted cores are found and reported.
CORE = re.compile(r"GWT.NS.GY")
BASIC = set("KR")
EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}
ELECTRONIC = {"IEA"}
PHYLOGENETIC = {"IBA", "IBD", "IKR", "IRD"}
FEATURES = ("Signal", "Propeptide", "Peptide", "Modified residue")
# Comparator check (section 9): a ligand-named signaling pathway term and the gene symbols
# of its peptide ligand(s). The first is the term under assessment for this family.
COMPARATORS = (
    ("GO:0090663", ("GAL", "GALP")),
    ("GO:0038170", ("SST",)),
    ("GO:0038188", ("CCK",)),
    ("GO:0038166", ("AGT",)),
)
COMPARATOR_TAXA = "9606,10090,10116,7955"


def cached_json(name: str, url: str, params: dict | None = None) -> dict:
    """Fetch a JSON document once and keep it in the git-ignored cache."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    r = requests.get(url, params=params, timeout=300, headers={"Accept": "application/json"})
    r.raise_for_status()
    data = r.json()
    path.write_text(json.dumps(data))
    return data


def quickgo(params: dict) -> list[dict]:
    """All QuickGO annotation rows for a query (paged)."""
    rows: list[dict] = []
    page = 1
    while True:
        r = requests.get(QUICKGO, params={**params, "limit": 200, "page": page},
                         headers={"Accept": "application/json"}, timeout=120)
        r.raise_for_status()
        j = r.json()
        rows += j["results"]
        if page >= j["pageInfo"]["total"]:
            return rows
        page += 1


def count_live_leaves(node: dict) -> int:
    """Number of leaves under a node of a live ``treeinfo`` response."""
    ch = node.get("children", {}).get("annotation_node", [])
    kids = [ch] if isinstance(ch, dict) else ch
    return 1 if not kids else sum(count_live_leaves(k) for k in kids)


def basic_pairs(seq: str, start: int, end: int) -> list[int]:
    """0-based starts of every K/R-K/R pair in ``seq[start:end]`` (overlaps collapsed)."""
    out: list[int] = []
    i = start
    while i < min(end, len(seq)) - 1:
        if seq[i] in BASIC and seq[i + 1] in BASIC:
            out.append(i)
            i += 2
        else:
            i += 1
    return out


class Report:
    """Collects report lines and the per-leaf facts the later sections reuse."""

    def __init__(self, tree: FamilyTree, seqs: dict[str, str], msa: dict[str, str]) -> None:
        self.tree = tree
        self.msa = msa
        self.lines: list[str] = []
        self.leaves = tree.leaves_below(tree.root)
        self.seq = {an: seqs[tree.nodes[an].long_id] for an in self.leaves}
        self.acc = {an: tree.leaf(an).accession for an in self.leaves}
        self.org = {an: tree.leaf(an).organism for an in self.leaves}

    def w(self, line: str = "") -> None:
        self.lines.append(line)

    def ptn(self, an: str) -> str:
        return self.tree.ptn_of[an]

    def label(self, an: str) -> str:
        """Readable label of a node: organism and accession for a leaf, event and taxon otherwise."""
        n = self.tree.nodes[an]
        if self.tree.is_leaf(an):
            return f"{self.org[an]} UniProtKB:{self.acc[an]}"
        return f"[{n.event}] {n.taxon or 'no taxon'}"

    def node_line(self, an: str) -> str:
        return f"{self.ptn(an)} {self.label(an)} leaves={len(self.tree.leaves_below(an))}"


def core_facts(seq: str) -> dict | None:
    """Where the galanin core is in a sequence and what flanks it.

    Returns None when the pattern is absent. ``pairs_after`` lists every basic pair in
    the 50 residues after the core start as (offset from core residue 1, the pair, the
    residue before it); offset 30 means the pair follows a 30-residue peptide.
    """
    m = CORE.search(seq)
    if m is None:
        return None
    s = m.start()
    pairs = [(p - s, seq[p:p + 2], seq[p - 1]) for p in basic_pairs(seq, s + 9, s + 50)]
    return {
        "start": s + 1,
        "n_matches": len(CORE.findall(seq)),
        "before8": seq[max(0, s - 8):s],
        "first13": seq[s:s + 13],
        "after13": seq[s + 13:s + 45],
        "pairs_after": pairs,
        "pairs_before": [(p - s, seq[p:p + 2]) for p in basic_pairs(seq, max(0, s - 12), s)],
    }


def fmt_pairs(pairs: list[tuple[int, str, str]]) -> str:
    return " ".join(f"{pair}@+{off}{'(Gly before)' if prev == 'G' else ''}" for off, pair, prev in pairs) or "none"


def main() -> None:
    """Write the tree, alignment and annotation report for FAMILY."""
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the PANTHER {PANTHER_RELEASE} release database")
    rep = Report(tree, release.sequences(FAMILY), release.alignment(FAMILY))
    w, leaves = rep.w, rep.leaves
    internal = [an for an in tree.nodes if not tree.is_leaf(an)]

    w(f"# {FAMILY} tree, alignment and annotation check (generated by tree_msa_check.py)")
    w(f"pinned data: PANTHER {manifest['release']} release database; tree/alignment bundle "
      f"last modified {manifest['source_last_modified']}; sequences {manifest['sequence_source_last_modified']}")
    live = requests.get(f"{PANTHER_API}/treeinfo", params={"family": FAMILY}, timeout=300,
                        headers={"Accept": "application/json"})
    if live.ok:
        payload = live.json()
        top = payload["search"]["tree_topology"]["annotation_node"]
        w(f"live PANTHER treeinfo service: serves release {served_release(payload)}; its {FAMILY} tree has "
          f"root {top['persistent_id']} and {count_live_leaves(top)} leaves. The live tree is NOT used below; "
          f"every statement is from the pinned PANTHER {manifest['release']} data.")
    else:
        w(f"live PANTHER treeinfo service: HTTP {live.status_code}; live release not determined")
    w(f"tree: {len(leaves)} leaves in {len(set(rep.org.values()))} species, {len(internal)} internal nodes; "
      f"alignment rows for {sum(an in rep.msa for an in leaves)} of {len(leaves)} leaves; "
      f"alignment length {len(next(iter(rep.msa.values())))} columns")
    w()

    # ---- 1. topology -----------------------------------------------------------------
    w("## 1. Topology: every internal node (candidate targets for a proposed PAINT action)")
    subfams = Counter(tree.subfamily_of.get(an, "-") for an in leaves)
    w("subfamily labels on leaves: " + ", ".join(f"{k}={v}" for k, v in sorted(subfams.items())))
    for an in internal:
        n = tree.nodes[an]
        below = tree.leaves_below(an)
        orgs = Counter(rep.org[x] for x in below)
        w(f"{'  ' * tree.depth(an)}{rep.ptn(an)} {n.event} {n.taxon or 'no taxon'}: {len(below)} leaves, "
          f"{len(orgs)} species; children " + "; ".join(rep.node_line(c) for c in n.children))
    w()
    w("duplication nodes and the leaves on each side:")
    for an in internal:
        if tree.nodes[an].event == "DUPLICATION":
            after, before = tree.taxon_bounds(an)
            w(f"  {rep.ptn(an)} (after {after or '?'}; before {', '.join(before) or '?'}): "
              + " | ".join(f"{rep.ptn(c)}: " + ",".join(f"{rep.org[x]}:{rep.acc[x]}" for x in tree.leaves_below(c))
                           for c in tree.nodes[an].children))
    w()

    # ---- 2. PAINT rows ---------------------------------------------------------------
    w("## 2. PAINT rows mapped onto the tree")
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        paint = [r for r in csv.reader(fh, delimiter="\t") if len(r) > 6 and r[1].startswith("PTN")]
    seed_pairs: list[tuple[str, str]] = []
    for r in paint:
        node, term, aspect, ev, neg, seeds, date = r[1], r[2], r[3], r[4], r[5], r[6], r[-1]
        an = tree.an_of.get(node)
        if an is None:
            w(f"{ev} {node} {term}: NODE NOT IN TREE")
            continue
        w(f"{ev} {node} {term} ({aspect}) negated={neg} date={date}: {rep.label(an)}; "
          f"{len(tree.leaves_below(an))} leaves")
        held: set[str] = set()
        for seed in filter(None, seeds.split("|")):
            leaf = tree.find_leaf(seed)
            if leaf is None:
                w(f"    seed {seed}: no tree leaf carries this id")
                continue
            seed_pairs.append((rep.acc[leaf], term))
            path = tree.path(an, leaf)
            child = path[1] if len(path) > 1 else an
            held.add(child)
            w(f"    seed {seed}: leaf {rep.ptn(leaf)} {rep.label(leaf)}, {len(path) - 1} steps below the node, "
              f"in child clade {rep.node_line(child)}")
        unseeded = [c for c in tree.nodes[an].children if c not in held]
        if unseeded:
            w("    child clades with no seed: " + "; ".join(rep.node_line(c) for c in unseeded))
    w()

    # ---- 3. leaves: UniProt status and sequence identity ------------------------------
    w("## 3. Tree leaves: UniProt entry, review status, PANTHER sequence vs current UniProt sequence")
    entries: dict[str, dict] = {}
    for an in leaves:
        acc = rep.acc[an]
        entry = cached_json(f"uniprot-{acc}.json", f"{UNIPROT}/{acc}.json")
        entries[an] = entry
        genes = entry.get("genes") or [{}]
        gene = genes[0].get("geneName", {}).get("value") or (genes[0].get("orfNames") or [{}])[0].get("value", "-")
        desc = entry.get("proteinDescription", {})
        name = (desc.get("recommendedName") or (desc.get("submissionNames") or [{}])[0]).get("fullName", {}).get("value", "-")
        useq = entry.get("sequence", {}).get("value", "")
        status = "reviewed" if "Swiss-Prot" in entry.get("entryType", "") else (
            "INACTIVE in UniProt" if entry.get("entryType") == "Inactive" else "unreviewed")
        flag = desc.get("flag")
        frag = f"; UniProt flag: {flag if isinstance(flag, str) else flag.get('value', flag)}" if flag else ""
        w(f"{rep.ptn(an)} {rep.org[an]} {acc} gene={gene} name='{name}' {status}; PANTHER length {len(rep.seq[an])}, "
          f"UniProt length {len(useq)} (sequence version {entry.get('entryAudit', {}).get('sequenceVersion', '-')}); "
          f"identical: {useq == rep.seq[an]}{frag}")
    w()
    leaf_accs = set(rep.acc.values())
    w("reviewed members listed in the InterPro entries file and whether they are tree leaves:")
    with (HERE / f"{FAMILY}-entries.csv").open() as fh:
        for m in csv.DictReader(fh):
            w(f"  {m['id']} {m['gene'] or '-'} {m['source_tax_name']} length {m['length']} {m['subfamily']}: "
              + ("tree leaf" if m["id"] in leaf_accs else "NOT a tree leaf (receives no IBA from this tree)"))
    w()
    w("UniProt processing features of the reviewed tree leaves (their own numbering):")
    for an in leaves:
        entry = entries[an]
        if "Swiss-Prot" not in entry.get("entryType", ""):
            continue
        for f in entry.get("features", []):
            if f["type"] in FEATURES:
                s, e = f["location"]["start"].get("value"), f["location"]["end"].get("value")
                seg = rep.seq[an][s - 1:e] if s and e and e - s < 40 and entry["sequence"]["value"] == rep.seq[an] else ""
                evs = ",".join(sorted({x.get("id", "") + (":" + x["source"] if x.get("source") else "")
                                       for x in f.get("evidences", [])}))
                w(f"  {rep.org[an]} {rep.acc[an]} {f['type']} {s}-{e} {f.get('description', '')} {seg} [{evs}]")
    w()

    # ---- 4. galanin core per leaf ----------------------------------------------------
    w("## 4. Galanin core (pattern GWT.NS.GY) and its flanks in every tree leaf")
    w("columns: residues 1-13 from the core start | 8 residues before | basic pairs in the 12 residues before "
      "(offset from core residue 1) | 32 residues after residue 13 | basic pairs after the core as PAIR@+offset "
      "(offset = number of residues from core residue 1 to the pair; '(Gly before)' = potential amidation donor)")
    facts: dict[str, dict | None] = {}
    for an in leaves:
        f = core_facts(rep.seq[an])
        facts[an] = f
        if f is None:
            w(f"{rep.ptn(an)} {rep.org[an]} {rep.acc[an]}: NO CORE MATCH")
            continue
        w(f"{rep.ptn(an)} {rep.org[an]} {rep.acc[an]} core@{f['start']} (matches in sequence: {f['n_matches']}): "
          f"{f['first13']} | {f['before8']} | "
          + (" ".join(f"{p}@{o}" for o, p in f["pairs_before"]) or "none")
          + f" | {f['after13']} | {fmt_pairs(f['pairs_after'])}")
    w()
    cores = Counter(f["first13"] for f in facts.values() if f)
    w("residues 1-13 variants over all leaves: " + ", ".join(f"{k}={v}" for k, v in cores.most_common()))
    immediately = Counter("basic pair immediately before core residue 1" if f and any(o == -2 for o, _ in f["pairs_before"])
                          else "no basic pair immediately before core residue 1" for f in facts.values())
    w("N-terminal flank: " + ", ".join(f"{k}={v}" for k, v in immediately.items()))
    for an in leaves:
        f = facts[an]
        if f and not any(o == -2 for o, _ in f["pairs_before"]):
            w(f"  {rep.ptn(an)} {rep.org[an]} {rep.acc[an]}: before core = {f['before8']}; basic pairs before: "
              + (" ".join(f"{p}@{o}" for o, p in f["pairs_before"]) or "none"))
    first_pair: dict[str, list[str]] = defaultdict(list)
    for an in leaves:
        f = facts[an]
        if f and f["pairs_after"]:
            off, pair, prev = f["pairs_after"][0]
            first_pair[f"first basic pair at +{off} ({pair}), {'Gly' if prev == 'G' else 'no Gly'} before"].append(
                f"{rep.org[an]}:{rep.acc[an]}")
        elif f:
            first_pair["no basic pair within 50 residues"].append(f"{rep.org[an]}:{rep.acc[an]}")
    w("first basic pair after the core (a candidate C-terminal processing site, not a demonstrated one):")
    for k, v in sorted(first_pair.items(), key=lambda kv: -len(kv[1])):
        w(f"  {k}: {len(v)} leaves: {' '.join(v)}")
    w()

    # ---- 5. human anchor positions through the alignment ------------------------------
    w("## 5. Mature-peptide positions of the human leaf read through the family alignment")
    humans = [an for an in leaves if rep.org[an] == "HUMAN"]
    for h in humans:
        entry = entries[h]
        if entry["sequence"]["value"] != rep.seq[h]:
            w(f"anchor {rep.acc[h]}: PANTHER sequence differs from UniProt; not used as anchor")
            continue
        emb_h = embed_row(rep.msa[h], rep.seq[h])
        if emb_h is None:
            w(f"anchor {rep.acc[h]}: alignment row cannot be laid onto the sequence")
            continue
        embs = {an: embed_row(rep.msa[an], rep.seq[an]) for an in leaves}
        for f in entry.get("features", []):
            if f["type"] not in ("Peptide", "Propeptide"):
                continue
            s, e = f["location"]["start"].get("value"), f["location"]["end"].get("value")
            if not s or not e:
                continue
            w(f"### anchor UniProtKB:{rep.acc[h]} (sequence version {entry['entryAudit']['sequenceVersion']}) "
              f"{f['type']} {s}-{e} {f.get('description', '')}; preceded by {rep.seq[h][max(0, s - 3):s - 1]}, "
              f"followed by {rep.seq[h][e:e + 2]}")
            if e - s + 1 > 35:
                idents = []
                for an in leaves:
                    emb = embs[an]
                    if emb is None:
                        continue
                    cols = [column_of_position(emb_h, p) for p in range(s, e + 1)]
                    same = sum(1 for p, c in zip(range(s, e + 1), cols)
                               if c is not None and emb[c][0] and rep.seq[an][emb[c][0] - 1] == rep.seq[h][p - 1])
                    present = sum(1 for c in cols if c is not None and emb[c][0])
                    idents.append(f"{rep.org[an]}:{rep.acc[an]}={same}/{present}")
                w(f"  identical / aligned residues over the {e - s + 1} anchor positions: " + " ".join(idents))
                continue
            for p in range(s - 2, e + 3):
                col = column_of_position(emb_h, p)
                states: Counter = Counter()
                odd: list[str] = []
                for an in leaves:
                    emb = embs[an]
                    res = "~"
                    if emb is not None and col is not None:
                        pos, certain = emb[col]
                        res = "-" if not pos else rep.seq[an][pos - 1] if certain else rep.seq[an][pos - 1].lower()
                    states[res] += 1
                    if res != rep.seq[h][p - 1]:
                        odd.append(f"{rep.org[an]}:{rep.acc[an]}={res}")
                rel = p - s + 1
                tag = f"peptide residue {rel}" if 1 <= rel <= e - s + 1 else "flank"
                w(f"  human {rep.seq[h][p - 1]}{p} ({tag}): " + " ".join(f"{k}={v}" for k, v in states.most_common())
                  + (f"  differing: {' '.join(odd)}" if odd and len(odd) <= 14 else ""))
    w("('-' = the leaf has a gap at the anchor's column; '~' = the leaf's row could not be laid onto its "
      "sequence; lower case = the residue's position in the leaf is not forced.)")
    w()

    # ---- 6. inserted segment after residue 13 ----------------------------------------
    w("## 6. Leaves with extra or missing residues between core residue 13 and the anchor's later peptide positions")
    w("For each leaf the alignment gives the leaf position that sits in the column of an anchor residue. 'extra' is "
      "(leaf residues between its core residue 13 and that position) minus (anchor residues between the same two "
      "points): 0 = same spacing as the anchor, positive = inserted residues, negative = fewer residues. The "
      "reference column is the first anchor position at or after peptide residue 19 that the leaf occupies.")
    for h in humans:
        fh_ = facts[h]
        emb_h = embed_row(rep.msa[h], rep.seq[h])
        if fh_ is None or emb_h is None:
            continue
        h13 = fh_["start"] + 12
        tally: Counter = Counter()
        for an in leaves:
            f = facts[an]
            emb = embed_row(rep.msa[an], rep.seq[an])
            if f is None or emb is None:
                continue
            l13 = f["start"] + 12
            found = None
            for q in range(h13 + 6, h13 + 14):
                col = column_of_position(emb_h, q)
                if col is not None and emb[col][0]:
                    found = (q, emb[col][0])
                    break
            if found is None:
                w(f"  {rep.ptn(an)} {rep.org[an]} {rep.acc[an]}: no aligned residue at anchor positions {h13 + 6}-{h13 + 13}")
                continue
            q, lpos = found
            extra = (lpos - l13) - (q - h13)
            tally[extra] += 1
            if extra:
                w(f"  {rep.ptn(an)} {rep.org[an]} {rep.acc[an]}: extra={extra:+d} (reference anchor {rep.seq[h][q - 1]}{q} = leaf "
                  f"{rep.seq[an][lpos - 1]}{lpos}); leaf residues after core residue 13 up to that position: "
                  f"{rep.seq[an][l13:lpos]}")
        w(f"anchor {rep.acc[h]}: leaves by extra residues: " + ", ".join(f"{k:+d}: {v}" for k, v in sorted(tally.items())))
    w()

    # ---- 7. where the galanin-like peptide (GALP) precursors sit ----------------------
    w("## 7. Other PANTHER families holding the reviewed galanin-like peptide (GALP) precursors")
    hits = requests.get(f"{UNIPROT}/search", timeout=120, headers={"Accept": "application/json"},
                        params={"query": "gene_exact:GALP AND reviewed:true AND taxonomy_id:7742", "fields": "accession,organism_name,xref_panther",
                                "size": 50})
    hits.raise_for_status()
    fams: set[str] = set()
    for res in hits.json()["results"]:
        acc = res["primaryAccession"]
        placed = release.locate_accession(acc)
        xr = [x["id"] for x in res.get("uniProtKBCrossReferences", []) if x["database"] == "PANTHER"]
        fams.update(f for f, _ in placed)
        w(f"  {acc} {res['organism']['scientificName']}: UniProt PANTHER xref {','.join(xr) or '-'}; "
          f"leaf of pinned-release tree: {', '.join(f for f, _ in placed) or 'none'}")
    for fam in sorted(fams - {FAMILY}):
        t2 = release.tree(fam)
        if t2 is None:
            continue
        l2 = t2.leaves_below(t2.root)
        root = t2.nodes[t2.root]
        seqs2 = release.sequences(fam)
        w(f"  {fam}: root {t2.ptn_of[t2.root]} {root.event} {root.taxon or 'no taxon'}, {len(l2)} leaves: "
          + " ".join(sorted(Counter(t2.leaf(x).organism for x in l2).elements())))
        n_core = sum(1 for x in l2 if CORE.search(seqs2[t2.nodes[x].long_id]))
        w(f"  {fam}: leaves whose sequence matches the galanin core pattern: {n_core} of {len(l2)}")
    w()

    # ---- 8. QuickGO ------------------------------------------------------------------
    w("## 8. QuickGO annotations of the tree leaves")
    control = None
    for acc, term in seed_pairs:
        rows = quickgo({"geneProductId": acc, "goId": term})
        hit = [r for r in rows if r["goEvidence"] not in ELECTRONIC | PHYLOGENETIC]
        if hit:
            control = (acc, term, sorted({r["goEvidence"] for r in hit}))
            break
    if control is None:
        raise SystemExit("positive control failed: no PAINT seed returned a non-electronic row for its term; "
                         "the QuickGO query cannot be trusted to report absences")
    w(f"positive control: geneProductId={control[0]} goId={control[1]} returns non-electronic evidence {control[2]}; "
      "the per-leaf query below uses the same service and reads goId/goEvidence, not the term-name field")
    by_acc: dict[str, list[dict]] = defaultdict(list)
    accs = sorted(leaf_accs)
    for i in range(0, len(accs), 40):
        for r in quickgo({"geneProductId": ",".join(accs[i:i + 40])}):
            by_acc[r["geneProductId"].split(":", 1)[1].split("-")[0]].append(r)
    terms = sorted({r["goId"] for rows in by_acc.values() for r in rows})
    names: dict[str, str] = {}
    for i in range(0, len(terms), 50):
        r = requests.get(f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{','.join(terms[i:i + 50])}",
                         headers={"Accept": "application/json"}, timeout=120)
        r.raise_for_status()
        for t in r.json()["results"]:
            names[t["id"]] = t["name"] + (" [OBSOLETE]" if t.get("isObsolete") else "")
    w(f"rows returned: {sum(len(v) for v in by_acc.values())} for {len(by_acc)} of {len(accs)} leaf accessions")
    w("leaves with no QuickGO row at all: " + (" ".join(f"{rep.org[an]}:{rep.acc[an]}" for an in leaves
                                                          if rep.acc[an] not in by_acc) or "none"))
    w()
    w("non-electronic, non-phylogenetic rows (qualifier term name evidence reference with/from):")
    for an in leaves:
        rows = [r for r in by_acc.get(rep.acc[an], []) if r["goEvidence"] not in ELECTRONIC | PHYLOGENETIC]
        if not rows:
            continue
        w(f"### {rep.ptn(an)} {rep.org[an]} {rep.acc[an]} ({len(rows)} rows; "
          f"{sum(r['goEvidence'] in EXPERIMENTAL for r in rows)} experimental)")
        seen: set[tuple] = set()
        for r in sorted(rows, key=lambda r: (r["goAspect"], r["goId"], r["goEvidence"], r["reference"])):
            wf = ",".join(f"{x['db']}:{x['id']}" for g in (r.get("withFrom") or []) for x in g["connectedXrefs"])
            key = (r["geneProductId"], r["qualifier"], r["goId"], r["goEvidence"], r["reference"], wf)
            if key in seen:
                continue
            seen.add(key)
            gp = "" if r["geneProductId"].endswith(rep.acc[an]) else f" [{r['geneProductId']}]"
            w(f"  {r['goAspect'][0].upper()} {r['qualifier']} {r['goId']} {names.get(r['goId'], '?')} "
              f"{r['goEvidence']} {r['reference']}{' with ' + wf if wf else ''}{gp}")
    w()
    w("PAINT terms of this family: which leaves carry an experimental row to the term (exact id), and which carry the IBA")
    for term in sorted({r[2] for r in paint}):
        exp = sorted({f"{rep.org[an]}:{rep.acc[an]}({r['goEvidence']})" for an in leaves
                      for r in by_acc.get(rep.acc[an], []) if r["goId"] == term and r["goEvidence"] in EXPERIMENTAL})
        other = sorted({f"{rep.org[an]}:{rep.acc[an]}({r['goEvidence']})" for an in leaves
                        for r in by_acc.get(rep.acc[an], [])
                        if r["goId"] == term and r["goEvidence"] not in EXPERIMENTAL | ELECTRONIC | PHYLOGENETIC})
        iba = [an for an in leaves if any(r["goId"] == term and r["goEvidence"] == "IBA" for r in by_acc.get(rep.acc[an], []))]
        w(f"  {term} {names.get(term, '?')}: experimental on {len(exp)} leaves: {' '.join(exp) or 'none'}; "
          f"other non-electronic: {' '.join(other) or 'none'}; IBA on {len(iba)} of {len(leaves)} leaves"
          + (f"; leaves without the IBA: {' '.join(rep.org[an] + ':' + rep.acc[an] for an in leaves if an not in iba)}"
             if iba else ""))
    w()
    w("galanin-pathway terms not asserted by PAINT here: rows on the tree leaves (any evidence)")
    for term in ("GO:0090663", "GO:0031763", "GO:0031764", "GO:0031765", "GO:0031766", "GO:0004966", "GO:0007186",
                 "GO:0007188", "GO:0007193"):
        if term not in names:
            r = requests.get(f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{term}",
                             headers={"Accept": "application/json"}, timeout=120)
            r.raise_for_status()
            names[term] = r.json()["results"][0]["name"]
        rows = sorted({f"{rep.org[an]}:{rep.acc[an]}({r['goEvidence']},{r['reference']})" for an in leaves
                       for r in by_acc.get(rep.acc[an], []) if r["goId"] == term})
        w(f"  {term} {names[term]}: {' '.join(rows) or 'no row on any leaf'}")

    w()

    # ---- 9. comparator check for the ligand-named pathway term -------------------------
    w("## 9. Who carries the galanin pathway term, and do other peptide ligands carry their own pathway term?")
    w("QuickGO, exact term, human/mouse/rat/zebrafish; symbols with the evidence codes they carry. The comparator "
      "terms and ligand genes are inputs (COMPARATORS in the script); the rows are whatever QuickGO returns.")
    for term, ligands in COMPARATORS:
        rows = quickgo({"goId": term, "goUsage": "exact", "taxonId": COMPARATOR_TAXA})
        r = requests.get(f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{term}",
                         headers={"Accept": "application/json"}, timeout=120)
        r.raise_for_status()
        by_symbol: dict[str, set[str]] = defaultdict(set)
        for row in rows:
            by_symbol[f"{row['symbol']}({row['taxonId']})"].add(row["goEvidence"])
        w(f"  {term} {r.json()['results'][0]['name']}: {len(rows)} rows on {len(by_symbol)} gene products")
        w("    non-electronic: " + (" ".join(f"{k}:{'/'.join(sorted(v - ELECTRONIC))}" for k, v in sorted(by_symbol.items())
                                             if v - ELECTRONIC) or "none"))
        for lig in ligands:
            hit = {k: v for k, v in by_symbol.items() if k.split("(")[0].upper() == lig}
            w(f"    ligand gene {lig}: " + (" ".join(f"{k}:{'/'.join(sorted(v))}" for k, v in sorted(hit.items()))
                                             or "no row"))

    (HERE / f"{FAMILY}-tree-msa-check.txt").write_text("\n".join(rep.lines) + "\n")
    print(f"wrote {FAMILY}-tree-msa-check.txt ({len(rep.lines)} lines)")


if __name__ == "__main__":
    main()
