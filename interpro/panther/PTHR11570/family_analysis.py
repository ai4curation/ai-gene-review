"""Tree, alignment and experimental-annotation check for the PANTHER family of this folder.

Run from the repository root (after ``just fetch-panther-release``, once per machine):

    uv run python interpro/panther/PTHR11570/family_analysis.py

Inputs, none of them hard-coded results:

* the family tree, family alignment and full-length leaf sequences of the PANTHER release
  the repository is pinned to, read from ``.cache/panther_release/`` through
  ``ai_gene_review.etl.panther_release`` (the live PANTHER services are not called, so a
  newer release served there cannot leak in);
* the PAINT rows in ``<FAMILY>-paint.tsv`` and the Swiss-Prot members in
  ``<FAMILY>-entries.csv``;
* the key residues: every ``ACT_SITE`` and ``BINDING`` feature, and the pyruvic-acid
  ``MOD_RES``, of the anchor's committed UniProt flat file (``ANCHOR_FILE``);
* experimental GO annotations of every tree leaf from QuickGO, queried by gene product
  and filtered on the evidence code (never on a term-name field), with a positive
  control, plus the IBA rows GOA carries for the leaves that deviate at a key residue.

Positions are given in a protein's own numbering only through
``FamilyAlignment.embedding`` (PANTHER rows leave out unaligned stretches, so residues
are never counted along a row). QuickGO payloads are cached under the git-ignored
``.cache/``; delete that folder to refresh. Output: ``<FAMILY>-analysis.txt`` (committed).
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
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
#: Anchor whose UniProt features define the key-residue columns.
ANCHOR = "P17707"
ANCHOR_FILE = Path("genes/human/AMD1/AMD1-uniprot.txt")
#: Positions of the anchor used to class a leaf: the serine that becomes the pyruvoyl
#: group, the catalytic proton donor, and the two residues UniProt records for the
#: autoprocessing reaction. A leaf that differs there is reported as SUBSTITUTED; whether
#: a given substitution abolishes activity is a judgement made in the review, not here.
#: The other feature positions are reported for every leaf but not used for the class.
CORE = (68, 82, 229, 243)
#: Leaves printed in full whatever their state (characterised members, one per lineage).
SHOW = ["P17707", "P0DMN7", "D3Z6H8", "P17708", "P79888", "P91931", "O02655", "P21182",
        "Q9P7E3", "Q8T1E3", "Q96286", "Q9S7T9", "Q9LSU6", "Q3E9D5", "Q04694", "Q0JC10",
        "Q587A7", "Q4Q6X9", "Q587B3", "Q4Q6X8", "Q8EFU4"]
#: Nodes whose coverage is printed for the review's proposed actions and prose (the
#: PAINT nodes are added automatically).
NODES_OF_INTEREST = ["PTN000170868", "PTN000902591", "PTN000902589", "PTN000170808",
                     "PTN007515005", "PTN000902584", "PTN000170871", "PTN000902569"]
EXPERIMENTAL = {"EXP", "IDA", "IMP", "IGI", "IPI", "IEP", "HDA", "HMP", "HGI", "HEP", "HTP"}


def quickgo(params: dict, name: str) -> dict:
    """One QuickGO annotation-search page, cached under ``.cache/``."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    for attempt in range(4):
        try:
            r = requests.get(QUICKGO, params=params, timeout=120, headers={"Accept": "application/json"})
            r.raise_for_status()
            data = r.json()
            path.write_text(json.dumps(data))
            return data
        except (requests.RequestException, ValueError) as e:  # external service
            print(f"{name}: {e}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    raise SystemExit(f"could not fetch {name}")


def anchor_features(path: Path) -> tuple[str, int, list[tuple[int, str, str]]]:
    """Sequence, sequence version and (position, feature key, note) of the anchor's flat file."""
    text = path.read_text()
    version = int(re.search(r"sequence version (\d+)\.", text).group(1))
    seq = re.sub(r"\s", "", text.split("\nSQ ", 1)[1].split("\n", 1)[1].split("//")[0])
    feats: list[tuple[int, str, str]] = []
    for m in re.finditer(r"^FT   (ACT_SITE|BINDING|MOD_RES) +(\d+)\n((?:FT {19}.*\n)+)", text, re.M):
        note = " ".join(x[21:].strip() for x in m.group(3).splitlines())
        note = re.sub(r'/evidence=.*', "", note).strip()
        if m.group(1) == "MOD_RES" and "Pyruvic acid" not in note:
            continue
        feats.append((int(m.group(2)), m.group(1), note))
    return seq, version, feats


def main() -> None:
    """Write the analysis report for FAMILY."""
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the pinned PANTHER release")
    aln = FamilyAlignment(tree, release.alignment(FAMILY), release.sequences(FAMILY))
    leaves = tree.leaves_below(tree.root)
    out: list[str] = []
    w = out.append

    def ptn(an: str) -> str:
        return tree.ptn_of.get(an, an)

    def place(an: str) -> str:
        n = tree.nodes[an]
        if tree.is_leaf(an):
            lf = tree.leaf(an)
            return f"leaf {lf.organism} UniProtKB:{lf.accession}"
        return f"{n.event} {n.taxon or 'no taxon'}"

    def cover(an: str) -> str:
        below = tree.leaves_below(an)
        sfs = Counter(tree.subfamily_of.get(x, "") for x in below)
        species = {tree.leaf(x).organism for x in below}
        return (f"{len(below)} leaves, {len(species)} species, subfamilies "
                + ", ".join(f"{k.split(':')[-1]}={v}" for k, v in sorted(sfs.items())))

    w(f"# {FAMILY} family analysis (generated by family_analysis.py; do not edit)")
    w(f"PANTHER release {manifest['release']} from {manifest['source']} "
      f"(Last-Modified {manifest['source_last_modified']}); full-length sequences from "
      f"{manifest['sequence_source']}. The live PANTHER services are not used.")
    w("")

    # ---- 1. tree -------------------------------------------------------------------
    w("## 1. Tree")
    internal = [an for an in tree.nodes if not tree.is_leaf(an)]
    w(f"leaves {len(leaves)} in {len({tree.leaf(x).organism for x in leaves})} species; internal nodes "
      f"{len(internal)}; events {dict(Counter(tree.nodes[a].event for a in internal))}")

    def walk(an: str, depth: int, maxdepth: int) -> None:
        n = tree.nodes[an]
        w(f"{'  ' * depth}{ptn(an)} {place(an)}; branch {n.branch_length}; "
          + ("" if tree.is_leaf(an) else cover(an)))
        if depth < maxdepth:
            for c in n.children:
                walk(c, depth + 1, maxdepth)

    w("Top of the tree (four levels below the root):")
    walk(tree.root, 0, 4)
    w("")
    w("Subfamilies (leaves; species; common ancestor of the subfamily's leaves; whether that ancestor's "
      "clade holds leaves of other subfamilies):")
    sf_names: dict[str, str] = {}
    obo = (HERE.parent / "panther.obo").read_text()
    for m in re.finditer(r"^id: PANTHER:(PTHR\d+:SF\d+)\nname: (.*)$", obo, re.M):
        sf_names[m.group(1)] = m.group(2)
    by_sf: dict[str, list[str]] = {}
    for lf in leaves:
        by_sf.setdefault(tree.subfamily_of.get(lf, ""), []).append(lf)
    sf_mrca: dict[str, str] = {}
    for sf, members in sorted(by_sf.items(), key=lambda kv: int(kv[0].split("SF")[-1])):
        top = members[0]
        for x in members[1:]:
            top = tree.mrca(top, x)
        sf_mrca[sf] = top
        others = Counter(tree.subfamily_of.get(x, "") for x in tree.leaves_below(top) if x not in members)
        orgs = Counter(tree.leaf(x).organism for x in members)
        w(f"  {sf} \"{sf_names.get(sf, '?')}\": {len(members)} leaves in {len(orgs)} species; ancestor {ptn(top)} "
          f"{place(top)} ({len(tree.leaves_below(top))} leaves); other subfamilies inside: "
          + (", ".join(f"{k.split(':')[-1]}={v}" for k, v in sorted(others.items())) or "none"))
    w("")

    # ---- 2. PAINT rows -------------------------------------------------------------
    w("## 2. PAINT rows mapped onto the tree")

    def seed_leaf(token: str) -> str | None:
        leaf = tree.find_leaf(token)
        if leaf:
            return leaf
        for acc in release.alias_accessions(token):
            leaf = tree.find_leaf(f"UniProtKB:{acc}")
            if leaf:
                return leaf
        return None

    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        paint = [r for r in csv.reader(fh, delimiter="\t") if len(r) > 8 and r[1].startswith("PTN")]
    seed_tokens: dict[str, set[str]] = {}
    for r in paint:
        node, term, aspect, ev, neg, seeds, taxon, date = r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8]
        an = tree.an_of.get(node)
        if an is None:
            w(f"{ev} {node} {term}: NODE NOT IN THE PINNED TREE")
            continue
        w(f"{ev} {node} {term} ({aspect}) negated={neg} {taxon} date={date}: {place(an)}; {cover(an)}")
        if ev != "IBD":
            w(f"    with/from {seeds}")
            continue
        used: set[str] = set()
        for token in filter(None, seeds.split("|")):
            leaf = seed_leaf(token)
            if leaf is None:
                w(f"    seed {token}: not resolved to a leaf of this tree")
                continue
            seed_tokens.setdefault(tree.leaf(leaf).accession, set()).add(term)
            child = next(c for c in tree.nodes[an].children if tree.is_ancestor(c, leaf))
            used.add(child)
            w(f"    seed {token}: {ptn(leaf)} {place(leaf)} {tree.subfamily_of.get(leaf, '')}; "
              f"in branch {ptn(child)} ({place(child)})")
        for c in tree.nodes[an].children:
            if c not in used:
                w(f"    branch with no seed: {ptn(c)} {place(c)}; {cover(c)}")
    w("")
    w("Nodes named in the review (event, taxon, coverage; leaves listed when six or fewer):")
    for node in dict.fromkeys([r[1] for r in paint] + NODES_OF_INTEREST):
        an = tree.an_of.get(node)
        if an is None:
            w(f"  {node}: NOT IN THE PINNED TREE")
            continue
        parent = tree.nodes[an].parent
        line = (f"  {node}: {place(an)}; {cover(an)}; parent "
                f"{ptn(parent) + ' ' + place(parent) if parent else 'none (root)'}")
        below = tree.leaves_below(an)
        if len(below) <= 6:
            line += "; leaves: " + ", ".join(
                f"{ptn(x)} {tree.leaf(x).organism} UniProtKB:{tree.leaf(x).accession} "
                f"({tree.subfamily_of.get(x, '').split(':')[-1]})" for x in below)
        w(line)
    w("")

    # ---- 3. key residues -----------------------------------------------------------
    w("## 3. Key residues in the family alignment")
    seq, version, feats = anchor_features(ANCHOR_FILE)
    anchor = next(x for x in leaves if tree.leaf(x).accession == ANCHOR)
    w(f"anchor UniProtKB:{ANCHOR} ({ANCHOR_FILE}, sequence version {version}, length {len(seq)}); "
      f"PANTHER full-length sequence identical to that file: {aln.sequence(anchor) == seq}")
    emb = aln.embedding(anchor)
    positions = sorted({p for p, _, _ in feats})
    cols: dict[int, int] = {}
    for p in positions:
        col = column_of_position(emb, p)
        certain = col is not None and emb[col][1]
        notes = "; ".join(f"{k} {n}".strip() for q, k, n in feats if q == p)
        w(f"  {seq[p - 1]}{p}: {notes}; alignment column "
          f"{col + 1 if col is not None else 'none'}{'' if certain else ' (position not forced)'}"
          f"{'; SCORED' if p in CORE else ''}")
        if col is not None:
            cols[p] = col
    ncols = len(aln.rows[anchor])
    w(f"alignment: {len(aln.rows)} rows, {ncols} columns; rows for {sum(x in aln.rows for x in leaves)} of {len(leaves)} leaves")
    reviewed = {row["id"] for row in csv.DictReader((HERE / f"{FAMILY}-entries.csv").open())}

    def state(lf: str, p: int) -> str:
        return aln.rows[lf][cols[p]]

    def pattern(lf: str, ps: tuple[int, ...] | list[int]) -> str:
        return "".join(state(lf, p) for p in ps)

    def own(lf: str, p: int) -> str:
        """Residue and own-numbering position of a leaf at the anchor position's column."""
        ch = state(lf, p)
        if ch == "-":
            return "-"
        e = aln.embedding(lf)
        if e is None:
            return f"{ch}?"
        pos, certain = e[cols[p]]
        return f"{ch}{pos}{'' if certain else '?'}"

    ref_all, ref_core = pattern(anchor, positions), pattern(anchor, CORE)
    w(f"anchor residues at all feature positions {positions}: {ref_all}; at the scored positions {list(CORE)}: {ref_core}")
    w("A leaf is classed by the scored positions: INTACT (all four as the anchor), SUBSTITUTED (a different "
      "residue at one or more), GAP (no residue aligned at one or more and no substitution; uninformative, "
      "usually a partial gene model).")

    def klass(lf: str) -> str:
        pat = pattern(lf, CORE)
        if pat == ref_core:
            return "INTACT"
        if any(a != b and a != "-" for a, b in zip(pat, ref_core)):
            return "SUBSTITUTED"
        return "GAP"

    classes = {lf: klass(lf) for lf in leaves}
    w(f"all leaves: {dict(Counter(classes.values()))}")
    w("residues over all leaves at each feature position ('-' = no residue aligned):")
    for p in positions:
        w(f"  {seq[p - 1]}{p}: " + " ".join(f"{k}={v}" for k, v in Counter(state(x, p) for x in leaves).most_common()))
    w("per subfamily (class counts at the scored positions; patterns over all feature positions):")
    for sf, members in sorted(by_sf.items(), key=lambda kv: int(kv[0].split("SF")[-1])):
        w(f"  {sf}: {dict(Counter(classes[x] for x in members))}; "
          + " ".join(f"{k}={v}" for k, v in Counter(pattern(x, positions) for x in members).most_common()))
    w("per clade (nodes of section 2):")
    for node in dict.fromkeys([tree.ptn_of[tree.root]] + [r[1] for r in paint] + NODES_OF_INTEREST):
        an = tree.an_of.get(node)
        if an is not None:
            below = tree.leaves_below(an)
            w(f"  {node} ({place(an)}): {dict(Counter(classes[x] for x in below))} of {len(below)} leaves")

    def describe(lf: str) -> str:
        leaf = tree.leaf(lf)
        full = aln.sequence(lf)
        return (f"{ptn(lf)} {leaf.organism} UniProtKB:{leaf.accession} "
                f"{tree.subfamily_of.get(lf, '').split(':')[-1]} "
                f"{'Swiss-Prot' if leaf.accession in reviewed else 'not in the Swiss-Prot member list'}; "
                f"{classes[lf]}; [{' '.join(own(lf, p) for p in positions)}]; aligned residues "
                f"{sum(c != '-' for c in aln.rows[lf])} of {len(full) if full else '?'}; branch {tree.nodes[lf].branch_length}; "
                f"INTACT leaves of the same species: "
                f"{sum(classes[x] == 'INTACT' and tree.leaf(x).organism == leaf.organism and x != lf for x in leaves)}")

    w("Leaves that are not INTACT at the scored positions, and leaves that differ from the anchor at any "
      "other feature position (own numbering; '?' = position not forced by the row):")
    for lf in leaves:
        if pattern(lf, positions) != ref_all:
            w("  " + describe(lf))
    w("Selected characterised members and lineage representatives:")
    by_acc = {tree.leaf(x).accession: x for x in leaves}
    for acc in SHOW:
        w("  " + (describe(by_acc[acc]) if acc in by_acc else f"UniProtKB:{acc}: not a leaf of the pinned tree"))
    # windows around the cleavage site and the N-terminal acidic pair, anchor columns only
    def window(lf: str, lo: int, hi: int) -> str:
        return "".join(aln.rows[lf][cols_all[p]] if p in cols_all else "." for p in range(lo, hi + 1))

    cols_all = {p: c for p in range(1, len(seq) + 1) if (c := column_of_position(emb, p)) is not None}
    w(f"Windows in anchor coordinates (anchor residues 1-16, 60-84, 221-249; '.' = anchor position not in "
      f"an alignment column; anchor: {window(anchor, 1, 16)} | {window(anchor, 60, 84)} | {window(anchor, 221, 249)}):")
    shown = [by_acc[a] for a in SHOW if a in by_acc]
    for lf in dict.fromkeys(shown + [x for x in leaves if classes[x] != "INTACT"]):
        leaf = tree.leaf(lf)
        w(f"  {leaf.organism} UniProtKB:{leaf.accession}: {window(lf, 1, 16)} | {window(lf, 60, 84)} | {window(lf, 221, 249)}")
    w("")

    # ---- 4. experimental annotations ------------------------------------------------
    w("## 4. Experimental GO annotations of tree leaves (QuickGO)")
    accs = sorted(by_acc)
    rows: list[dict] = []
    for k in range(0, len(accs), 40):
        page = 1
        while True:
            data = quickgo({"geneProductId": ",".join(accs[k:k + 40]), "limit": 200, "page": page},
                           f"quickgo-{k}-{page}.json")
            rows.extend(data["results"])
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    exp = [r for r in rows if r["goEvidence"] in EXPERIMENTAL]
    stamp = CACHE / "retrieved.txt"
    if not stamp.exists():
        stamp.write_text(time.strftime("%Y-%m-%d", time.gmtime()))
    w(f"QuickGO retrieved {stamp.read_text().strip()} (date the cached payloads were fetched; GOA changes "
      "after that date are not reflected until the cache is deleted and the script rerun)")
    w(f"rows returned for {len(accs)} leaf accessions: {len(rows)} (all evidence codes "
      f"{dict(Counter(r['goEvidence'] for r in rows).most_common())}); experimental rows {len(exp)}")
    control = [r for r in exp if r["geneProductId"].endswith(ANCHOR) and r["goId"] == "GO:0004014"]
    w(f"positive control: experimental GO:0004014 rows on UniProtKB:{ANCHOR}: {len(control)} "
      f"(the query can return a positive: {bool(control)})")
    paint_nodes = [tree.an_of[r[1]] for r in paint if r[1] in tree.an_of]
    seen: set[tuple] = set()
    w("experimental rows (aspect, term, qualifier, evidence, reference, leaf, subfamily, assigned by; "
      "'seed' = a PAINT seed for that term; protein-binding IPI rows are counted, not listed):")
    ppi = Counter()
    for r in sorted(exp, key=lambda r: (r["goAspect"], r["goId"], r["geneProductId"], r["reference"])):
        acc = r["geneProductId"].split(":")[1].split("-")[0]
        key = (acc, r["goId"], r["goEvidence"], r["reference"], r["qualifier"])
        if key in seen or acc not in by_acc:
            continue
        seen.add(key)
        if r["goId"] in ("GO:0005515", "GO:0042802"):
            ppi[(acc, r["goId"])] += 1
            continue
        lf = by_acc[acc]
        under = [ptn(x) for x in dict.fromkeys(paint_nodes) if tree.is_ancestor(x, lf)]
        seed = " seed" if r["goId"] in seed_tokens.get(acc, set()) else ""
        w(f"  {r['goAspect'][0].upper()} {r['goId']} {r['qualifier']} {r['goEvidence']} {r['reference']} "
          f"{tree.leaf(lf).organism} UniProtKB:{acc} {r.get('symbol')} {tree.subfamily_of.get(lf, '').split(':')[-1]} "
          f"{r['assignedBy']}{seed}; under {','.join(under) or 'no PAINT node'}")
    w("protein-binding IPI rows not listed: " + (", ".join(f"UniProtKB:{a} {g} x{n}" for (a, g), n in sorted(ppi.items())) or "none"))
    w("PAINT seeds and the experimental rows found for the seeded term on the seed itself:")
    for acc, terms in sorted(seed_tokens.items()):
        for term in sorted(terms):
            hits = sorted({f"{r['goEvidence']} {r['reference']}" for r in exp
                           if r["geneProductId"].split(":")[1].split("-")[0] == acc and r["goId"] == term})
            w(f"  UniProtKB:{acc} {tree.leaf(by_acc[acc]).organism} {term}: "
              + ("; ".join(hits) or "none on this exact term (a descendant term or a since-changed row may be the source)"))
    w("IBA rows GOA carries for leaves that are not INTACT at the scored positions:")
    deviant = {tree.leaf(x).accession for x in leaves if classes[x] != "INTACT"}
    n_iba = 0
    for r in sorted(rows, key=lambda r: (r["geneProductId"], r["goId"])):
        acc = r["geneProductId"].split(":")[1].split("-")[0]
        if r["goEvidence"] == "IBA" and acc in deviant:
            n_iba += 1
            src = ",".join(x["db"] + ":" + x["id"] for wf in (r.get("withFrom") or []) for x in wf["connectedXrefs"])
            w(f"  UniProtKB:{acc} {tree.leaf(by_acc[acc]).organism} {classes[by_acc[acc]]} {r['qualifier']} "
              f"{r['goId']} IBA with {src}")
    w(f"  ({n_iba} rows; IBA rows on all leaves: {sum(r['goEvidence'] == 'IBA' for r in rows)})")

    (HERE / f"{FAMILY}-analysis.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
