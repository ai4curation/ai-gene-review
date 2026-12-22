"""Tree, alignment and annotation check for this PANTHER family's review.

Run from the repository root (after ``just fetch-panther-release``):

    uv run python interpro/panther/PTHR13874/family_analysis.py

The family is the name of the folder holding this script. Inputs:

* the pinned PANTHER release bundle (``.cache/panther_release``, read through
  ``PantherRelease``): tree with events and taxa, family alignment, full-length leaf
  sequences. The live PANTHER ``treeinfo`` service is asked only which release it now
  serves, and that answer is printed; none of its tree data is used.
* this folder's ``<FAMILY>-paint.tsv`` (PAINT rows) and ``<FAMILY>-entries.csv``
  (reviewed members that PANTHER's HMM assigns to the family);
* the UniProt entry of the human tree leaves (cached under the git-ignored
  ``.cache/panther_family_checks/<release>/``): the anchor's peptide, disulfide and
  cleavage-site features give every position used below;
* QuickGO, queried live and never cached: every annotation that is not IEA or IBA on any
  accession of a tree leaf's gene, the annotations to a fixed list of terms, and
  comparator ligands. Each negative is preceded by a control query that must return rows.

Output: ``<FAMILY>-family-analysis.txt`` beside this script. Nothing about the result is
hard-coded. The mature peptide is located from the anchor's UniProt ``Peptide`` feature and
read in every other leaf at the same alignment columns; positions are reported in each
protein's own numbering through the release's full-length sequences. ``KEY_POSITIONS`` and
``COMPARATORS`` are the questions asked, not answers.
"""

from __future__ import annotations

import csv
import datetime
import json
import re
from collections import Counter
from pathlib import Path

import requests
import yaml

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_families import PANTHER_RELEASE
from ai_gene_review.etl.panther_release import FamilyTree, PantherRelease

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "panther_family_checks" / PANTHER_RELEASE
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb"
UNIPROT = "https://rest.uniprot.org/uniprotkb"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
BASIC = set("KR")
# Ray-finned fish organisms of the PANTHER tree (UniProt mnemonics) whose leaf names are
# listed with their sources, because the fish-only subfamily is named after one of them.
FISH = ("DANRE", "ORYLA", "LEPOC")
# Positions of the mature 21-residue peptide whose state is tabulated per leaf (1-based in
# the peptide). These are the positions the literature on endothelin-1 analogues discusses
# (four cysteines of the two disulfides; Asp8, Glu10, Phe14, Asp18, Trp21). The script only
# reports what each leaf has there.
KEY_POSITIONS = (1, 3, 8, 10, 11, 14, 15, 18, 21)
# Terms looked up by id over all tree-leaf genes and over all of UniProtKB (hit count).
TERMS = (
    "GO:0005576", "GO:0005615", "GO:0005179", "GO:0048018", "GO:0031708", "GO:0031707",
    "GO:0003100", "GO:0006874", "GO:0014826", "GO:0045987", "GO:0086100", "GO:0160135",
    "GO:0007204", "GO:0019229", "GO:0042310",
)
# Ligands of other Gq-coupled receptor families, asked whether they carry a
# "phospholipase C-activating ... receptor signaling pathway" term, and receptors/enzymes of
# this pathway. Accessions are checked against UniProt before use (gene name printed).
COMPARATORS = {
    "P01019": "angiotensinogen (ligand precursor)",
    "P01185": "vasopressin-neurophysin 2-copeptin (ligand precursor)",
    "P01178": "oxytocin-neurophysin 1 (ligand precursor)",
    "P20366": "protachykinin-1 (ligand precursor)",
    "P01042": "kininogen-1 (ligand precursor)",
    "P25101": "endothelin receptor type A",
    "P24530": "endothelin receptor type B",
    "P42892": "endothelin-converting enzyme 1",
}
EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}
SESSION = requests.Session()


def get_json(url: str, params: dict | None = None) -> dict:
    """GET a JSON document (fails loudly on any HTTP error)."""
    r = SESSION.get(url, params=params, timeout=300, headers={"Accept": "application/json"})
    r.raise_for_status()
    return r.json()


def cached_json(name: str, url: str, params: dict | None = None) -> dict:
    """Fetch a JSON document once and keep it in the git-ignored cache."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    data = get_json(url, params)
    path.write_text(json.dumps(data))
    return data


def quickgo(**params: str) -> list[dict]:
    """All QuickGO annotation rows for a query (paged)."""
    rows: list[dict] = []
    page = 1
    while True:
        data = get_json(QUICKGO, {**params, "limit": 200, "page": page})
        rows.extend(data["results"])
        if page >= data["pageInfo"]["total"]:
            return rows
        page += 1


def quickgo_hits(**params: str) -> int:
    """Number of QuickGO annotation rows matching a query."""
    return int(get_json(QUICKGO, {**params, "limit": 1})["numberOfHits"])


def features(entry: dict, kind: str) -> list[tuple[int, int, str]]:
    """``(start, end, description)`` of every UniProt feature of one type."""
    out = []
    for f in entry.get("features", []):
        if f["type"] == kind:
            loc = f["location"]
            out.append((loc["start"]["value"], loc["end"]["value"], f.get("description", "")))
    return out


class Family:
    """The pinned tree and alignment, with helpers that speak PTN ids and own numbering."""

    def __init__(self) -> None:
        self.release = PantherRelease()
        tree = self.release.tree(FAMILY)
        if tree is None:
            raise SystemExit(f"{FAMILY} is not in the pinned PANTHER {PANTHER_RELEASE} bundle")
        self.tree: FamilyTree = tree
        self.alignment = FamilyAlignment(
            tree, self.release.alignment(FAMILY), self.release.sequences(FAMILY)
        )
        self.leaves = tree.leaves_below(tree.root)

    def ptn(self, an: str) -> str:
        return self.tree.ptn_of.get(an, an)

    def sf(self, an: str) -> str:
        return self.tree.subfamily_of.get(an, "") or "-"

    def name(self, an: str) -> str:
        """Short label of a leaf: organism, gene id, accession."""
        leaf = self.tree.leaf(an)
        return f"{leaf.organism} {leaf.db}={leaf.gene_id} UniProtKB:{leaf.accession}"

    def describe(self, an: str) -> str:
        """PTN id, event, taxon, subfamily and leaf count of any node."""
        node = self.tree.nodes[an]
        if self.tree.is_leaf(an):
            return f"{self.ptn(an)} leaf {self.name(an)} sf={self.sf(an)}"
        taxon = node.taxon
        if not taxon:
            after, before = self.tree.taxon_bounds(an)
            taxon = f"after {after or 'root'}, before {'/'.join(before)}"
        below = self.tree.leaves_below(an)
        species = len({self.tree.leaf(x).organism for x in below})
        return (f"{self.ptn(an)} [{node.event}] {taxon} sf={self.sf(an)} "
                f"leaves={len(below)} species={species}")

    def column_of(self, an: str, position: int) -> int | None:
        """Alignment column holding a 1-based position of a leaf's full sequence."""
        embedding = self.alignment.embedding(an)
        if embedding is None:
            return None
        for column, (pos, _) in enumerate(embedding):
            if pos == position:
                return column
        return None

    def residue(self, an: str, column: int) -> tuple[str, int | None]:
        """Residue of a leaf at an alignment column and its own position ('-' for a gap)."""
        row = self.alignment.rows[an]
        ch = row[column]
        if not ch.isalpha():
            return "-", None
        embedding = self.alignment.embedding(an)
        pos = embedding[column][0] if embedding else None
        return ch.upper(), pos or None


def main() -> None:
    """Write the report for FAMILY."""
    fam = Family()
    tree = fam.tree
    out: list[str] = []
    w = out.append
    today = datetime.date.today().isoformat()

    manifest = fam.release.manifest()
    live = get_json(f"{PANTHER_API}/treeinfo", {"family": FAMILY})["search"]["product"]
    w(f"# {FAMILY} family analysis (generated by family_analysis.py on {today})")
    w(f"pinned PANTHER release used for tree, alignment and sequences: {manifest.get('release')} "
      f"(bundle source last modified {manifest.get('source_last_modified')})")
    w(f"live PANTHER treeinfo service serves: {live.get('source')} version {live.get('version')} "
      f"(not used for any tree or alignment data below)")
    rows = fam.alignment.rows
    w(f"tree: {len(fam.leaves)} leaves, {len(tree.nodes) - len(fam.leaves)} internal nodes; "
      f"alignment rows for {sum(x in rows for x in fam.leaves)} leaves, "
      f"{len(next(iter(rows.values())))} columns; full-length sequences for "
      f"{sum(fam.alignment.sequence(x) is not None for x in fam.leaves)} leaves")
    w("")

    # ---- 1. topology ------------------------------------------------------------------
    w("## 1. Topology (every internal node, depth-first)")

    def walk(an: str, depth: int) -> None:
        if tree.is_leaf(an):
            seq = fam.alignment.sequence(an)
            w("  " * depth + f"{fam.ptn(an)} {fam.name(an)} sf={fam.sf(an)} len={len(seq) if seq else '?'}")
            return
        w("  " * depth + fam.describe(an))
        for child in tree.nodes[an].children:
            walk(child, depth + 1)

    walk(tree.root, 0)
    w("")
    sf_count = Counter(fam.sf(x) for x in fam.leaves)
    for sf, n in sorted(sf_count.items()):
        members = [x for x in fam.leaves if fam.sf(x) == sf]
        orgs = Counter(tree.leaf(x).organism for x in members)
        top = members[0]
        for x in members[1:]:
            top = tree.mrca(top, x)
        w(f"subfamily {sf}: {n} leaves; common ancestor {fam.describe(top)}; "
          + " ".join(f"{o}={c}" for o, c in sorted(orgs.items())))
    w("")

    # ---- 2. PAINT rows ----------------------------------------------------------------
    w("## 2. PAINT rows mapped onto the pinned tree")
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        paint = [r for r in csv.reader(fh, delimiter="\t") if len(r) > 6 and r[1].startswith("PTN")]
    for r in paint:
        node, term, ev, seeds, date = r[1], r[2], r[4], r[6], r[-1]
        an = tree.an_of.get(node)
        if an is None:
            w(f"{ev} {node} {term}: NODE NOT IN PINNED TREE")
            continue
        w(f"{ev} {node} {term} date={date}: {fam.describe(an)}")
        seeded: set[str] = set()
        for seed in filter(None, seeds.split("|")):
            leaf = tree.find_leaf(seed)
            if leaf is None:
                w(f"    seed {seed}: no leaf of the pinned tree carries this id")
                continue
            if not tree.is_ancestor(an, leaf):
                w(f"    seed {seed}: leaf {fam.name(leaf)} is OUTSIDE the node's clade")
                continue
            path = tree.path(an, leaf)
            child = path[1] if len(path) > 1 else an
            seeded.add(child)
            w(f"    seed {seed}: {fam.name(leaf)} sf={fam.sf(leaf)} in child branch {fam.ptn(child)}")
        for child in tree.nodes[an].children:
            if child not in seeded:
                w(f"    child branch with no seed: {fam.describe(child)}")
    w("")

    # ---- 3. anchor and its features ---------------------------------------------------
    w("## 3. Human anchors: UniProt features and agreement with the release sequence")
    humans = [x for x in fam.leaves if tree.leaf(x).organism == "HUMAN"]
    entries: dict[str, dict] = {}
    peptide_cols: list[int] = []
    anchor_an = ""
    for h in humans:
        acc = tree.leaf(h).accession
        entry = cached_json(f"uniprot-{acc}.json", f"{UNIPROT}/{acc}.json")
        entries[acc] = entry
        useq = entry["sequence"]["value"]
        gene = entry.get("genes", [{}])[0].get("geneName", {}).get("value", "")
        w(f"UniProtKB:{acc} {gene} sf={fam.sf(h)} length {len(useq)} sequence version "
          f"{entry['entryAudit']['sequenceVersion']}; identical to the release's full-length sequence: "
          f"{useq == fam.alignment.sequence(h)}")
        for kind in ("Signal", "Propeptide", "Peptide", "Region", "Site", "Disulfide bond", "Natural variant"):
            for s, e, desc in features(entry, kind):
                seg = useq[s - 1 : e] if e - s < 45 else useq[s - 1 : s + 20] + "..."
                w(f"    {kind} {s}-{e} {desc} {seg if kind in ('Peptide', 'Region', 'Site') else ''}".rstrip())
    reference = yaml.safe_load((HERE / f"{FAMILY}-review.yaml").read_text())
    anchor_acc = reference["reference_protein"]["id"].split(":")[1]
    anchor_an = next(x for x in humans if tree.leaf(x).accession == anchor_acc)
    aseq = entries[anchor_acc]["sequence"]["value"]
    mature = min((p for p in features(entries[anchor_acc], "Peptide")), key=lambda p: p[1] - p[0])
    big = max((p for p in features(entries[anchor_acc], "Peptide")), key=lambda p: p[1] - p[0])
    m_start, m_end = mature[0], mature[1]
    w(f"anchor for all projections: UniProtKB:{anchor_acc} (the review's reference_protein); mature peptide = "
      f"shortest Peptide feature {m_start}-{m_end} {aseq[m_start - 1 : m_end]}; longest Peptide feature "
      f"{big[0]}-{big[1]} ({big[2]})")
    span = list(range(m_start - 4, big[1] + 5))
    cols = {p: fam.column_of(anchor_an, p) for p in span}
    missing = [p for p, c in cols.items() if c is None]
    w(f"anchor positions {span[0]}-{span[-1]} map to alignment columns "
      f"{cols[span[0]]}-{cols[span[-1]]} (0-based); positions without a column: {missing or 'none'}")
    peptide_cols = [cols[p] for p in range(m_start, m_end + 1)]
    w("")

    # ---- 4. mature peptide per leaf ----------------------------------------------------
    w("## 4. Mature peptide and processing sites in every tree leaf")
    w("Read at the anchor's alignment columns; numbering is each leaf's own (release full-length sequence).")
    w("up2 = the two residues N-terminal of peptide residue 1 in the leaf's own sequence; P1' = residue after "
      "peptide residue 21; furin = first R-x-[KR]-R at or after peptide residue 22 within 25 residues, with the "
      "peptide-relative number of its last Arg (big endothelin ends there). cys = residues at peptide "
      "positions 1,3,11,15. A '-' is an alignment gap or a residue missing from the gene model.")
    records: list[dict] = []
    for leaf in fam.leaves:
        seq = fam.alignment.sequence(leaf) or ""
        got = [fam.residue(leaf, c) for c in peptide_cols]
        pep = "".join(r for r, _ in got)
        start = got[0][1]
        end = got[-1][1]
        contiguous = (
            "-" not in pep and start is not None and end is not None
            and seq[start - 1 : end] == pep
        )
        up2 = seq[max(0, start - 3) : start - 1] if contiguous and start else ""
        p1 = seq[end : end + 1] if contiguous and end else ""
        furin = ""
        if contiguous and end:
            m = re.search(r"R.[KR]R", seq[end : end + 25])
            if m:
                furin = f"{m.group()}@{21 + m.end()}"
        rec = {
            "leaf": leaf, "sf": fam.sf(leaf), "org": tree.leaf(leaf).organism, "pep": pep,
            "start": start, "contiguous": contiguous, "up2": up2, "p1": p1, "furin": furin,
            "cys": "".join(pep[i - 1] for i in (1, 3, 11, 15)),
            "ident": sum(a == b for a, b in zip(pep, aseq[m_start - 1 : m_end])),
        }
        records.append(rec)
        w(f"{rec['sf']} {fam.ptn(leaf)} {fam.name(leaf)} len={len(seq)}: {pep} @{start}-{end} "
          f"contiguous={contiguous} up2={up2 or '?'} P1'={p1 or '?'} furin={furin or 'none'} "
          f"cys={rec['cys']} identity-to-anchor={rec['ident']}/21")
    w("")

    # ---- 5. summaries per subfamily and per clade ---------------------------------------
    w("## 5. Summary per subfamily and per child branch of the root")

    def summarise(label: str, recs: list[dict]) -> None:
        n = len(recs)
        complete = [r for r in recs if r["contiguous"]]
        w(f"{label}: {n} leaves; complete contiguous 21-mer in {len(complete)}/{n}"
          + ("" if len(complete) == n else "; incomplete: "
             + ", ".join(f"{fam.name(r['leaf'])} ({r['pep']})" for r in recs if not r["contiguous"])))
        w(f"    four cysteines (1,3,11,15) in {sum(r['cys'] == 'CCCC' for r in complete)}/{len(complete)} complete; "
          f"dibasic up2 in {sum(len(r['up2']) == 2 and set(r['up2']) <= BASIC for r in complete)}/{len(complete)}; "
          f"Trp21 in {sum(r['pep'][20] == 'W' for r in complete)}/{len(complete)}; "
          f"furin site found in {sum(bool(r['furin']) for r in complete)}/{len(complete)}")
        w("    P1' residues: " + " ".join(f"{k}={v}" for k, v in Counter(r["p1"] for r in complete).most_common())
          + "; furin sites: " + " ".join(f"{k}={v}" for k, v in Counter(r["furin"] or "none" for r in complete).most_common()))
        w("    21-mers: " + " ".join(f"{k}={v}" for k, v in Counter(r["pep"] for r in recs).most_common()))
        for pos in KEY_POSITIONS:
            states = Counter(r["pep"][pos - 1] for r in recs)
            w(f"    peptide position {pos} (anchor {aseq[m_start + pos - 2]}{m_start + pos - 1}): "
              + " ".join(f"{k}={v}" for k, v in states.most_common()))

    summarise("whole family", records)
    for sf in sorted(sf_count):
        summarise(f"subfamily {sf}", [r for r in records if r["sf"] == sf])
    for child in tree.nodes[tree.root].children:
        below = set(tree.leaves_below(child))
        summarise(f"root child branch {fam.ptn(child)}", [r for r in records if r["leaf"] in below])
    w("")
    w("leaves whose peptide differs from the anchor at any KEY_POSITIONS residue or is incomplete:")
    for r in records:
        diffs = [f"{aseq[m_start + p - 2]}{p}{r['pep'][p - 1]}" for p in KEY_POSITIONS
                 if r["pep"][p - 1] != aseq[m_start + p - 2]]
        if diffs or not r["contiguous"]:
            own = "" if not r["start"] else f" (own numbering starts at {r['start']})"
            w(f"    {r['sf']} {fam.ptn(r['leaf'])} {fam.name(r['leaf'])}: {r['pep']} "
              f"{' '.join(diffs) or 'no key-position change'}{own}; contiguous={r['contiguous']}")
    w("")

    # ---- 6. second (endothelin-like) cysteine repeat ------------------------------------
    w("## 6. Endothelin-like region of the propeptide (anchor's UniProt Region feature)")
    for s, e, desc in features(entries[anchor_acc], "Region"):
        if "ndothelin" not in desc:
            continue
        rcols = [fam.column_of(anchor_an, p) for p in range(s, e + 1)]
        if any(c is None for c in rcols):
            w(f"region {s}-{e} {desc}: not all positions map to alignment columns")
            continue
        w(f"region {s}-{e} {desc} {aseq[s - 1 : e]} at columns {rcols[0]}-{rcols[-1]}")
        cys_idx = [i for i, ch in enumerate(aseq[s - 1 : e]) if ch == "C"]
        per_sf: dict[str, Counter] = {}
        for leaf in fam.leaves:
            frag = "".join(fam.residue(leaf, c)[0] for c in rcols)  # type: ignore[arg-type]
            per_sf.setdefault(fam.sf(leaf), Counter())["".join(frag[i] for i in cys_idx)] += 1
            w(f"    {fam.sf(leaf)} {fam.name(leaf)}: {frag}")
        for sf, c in sorted(per_sf.items()):
            w(f"  residues at the anchor's {len(cys_idx)} Cys columns, {sf}: "
              + " ".join(f"{k}={v}" for k, v in c.most_common()))
    w("")

    # ---- 7. reviewed members ------------------------------------------------------------
    w("## 7. Reviewed (Swiss-Prot) members listed in the entries file: tree leaf or not")
    acc_leaf = {tree.leaf(x).accession: x for x in fam.leaves}
    with (HERE / f"{FAMILY}-entries.csv").open() as fh:
        for m in csv.DictReader(fh):
            where = f"tree leaf {fam.ptn(acc_leaf[m['id']])}" if m["id"] in acc_leaf else "NOT a tree leaf (no IBA)"
            w(f"{m['id']} {m['gene'] or '-'} {m['source_tax_name']} {m['name']} length {m['length']} "
              f"InterPro subfamily {m['subfamily'] or '-'}: {where}")
    w("")

    # ---- 7b. names of the ray-finned fish leaves -----------------------------------------
    w("## 7b. Names of the ray-finned fish leaves in UniProt and NCBI Gene")
    w("PANTHER subfamily names are taken from member protein names, so the sources of those names are listed. "
      "NCBI Gene is asked for the GeneID that UniProt cross-references; nothing here is curated by this script.")
    fish = [x for x in fam.leaves if tree.leaf(x).organism in FISH]
    listing = get_json(f"{UNIPROT}/search", {
        "query": " OR ".join(f"accession:{tree.leaf(x).accession}" for x in fish),
        "fields": "accession,gene_names,protein_name,xref_geneid", "size": 100})["results"]
    by_accession = {r["primaryAccession"]: r for r in listing}
    gene_ids: dict[str, str] = {}
    for acc, r in by_accession.items():
        ids = [x["id"] for x in r.get("uniProtKBCrossReferences", []) if x["database"] == "GeneID"]
        if ids:
            gene_ids[acc] = ids[0]
    ncbi = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
                    {"db": "gene", "id": ",".join(sorted(set(gene_ids.values()))), "retmode": "json"})["result"]
    for leaf in fish:
        acc = tree.leaf(leaf).accession
        r = by_accession.get(acc, {})
        desc = r.get("proteinDescription", {})
        names = desc.get("recommendedName") or (desc.get("submissionNames") or [{}])[0]
        full = names.get("fullName", {})
        evid = ",".join(sorted({e.get("evidenceCode", "") for e in full.get("evidences", [])})) or "no evidence tag"
        genes = "; ".join(
            " ".join(filter(None, [g.get("geneName", {}).get("value", ""),
                                   *[s["value"] for s in g.get("synonyms", [])],
                                   *[s["value"] for s in g.get("orfNames", [])]]))
            for g in r.get("genes", [])) or "-"
        gid = gene_ids.get(acc)
        g = ncbi.get(gid, {}) if gid else {}
        w(f"{fam.sf(leaf)} {fam.name(leaf)}: UniProt name '{full.get('value', '?')}' ({evid}); UniProt genes: {genes}; "
          + (f"NCBI GeneID {gid}: symbol {g.get('name')}, description '{g.get('description')}', "
             f"aliases '{g.get('otheraliases') or '-'}', chromosome {g.get('chromosome') or '-'}" if gid
             else "no GeneID cross-reference in UniProt"))
    w("")

    # ---- 8. QuickGO ---------------------------------------------------------------------
    w(f"## 8. QuickGO annotations of tree-leaf genes (queried {today})")
    control = quickgo_hits(geneProductId=anchor_acc)
    w(f"control: all annotations on UniProtKB:{anchor_acc} = {control} rows (the query can return a positive)")
    if control == 0:
        raise SystemExit("QuickGO control query returned nothing; refusing to report negatives")
    gene_accs: dict[str, list[str]] = {}
    for leaf in fam.leaves:
        lid = tree.leaf(leaf)
        accs = {lid.accession}
        if lid.db in {"ZFIN", "Xenbase", "MGI", "RGD", "HGNC"}:
            local = lid.gene_id.split("=")[-1]
            xref = {"ZFIN": f"zfin-{local}", "Xenbase": f"xenbase-{local}", "MGI": f"mgi-{local}",
                    "RGD": f"rgd-{local}", "HGNC": f"hgnc-{local}"}[lid.db]
            hits = get_json(f"{UNIPROT}/search", {"query": f"xref:{xref}", "fields": "accession", "size": 100})
            accs |= {h["primaryAccession"] for h in hits["results"]}
        gene_accs[leaf] = sorted(accs)
    all_accs = sorted({a for accs in gene_accs.values() for a in accs})
    w(f"accessions queried: {len(all_accs)} for {len(fam.leaves)} leaves (leaf accession plus every UniProtKB "
      "accession cross-referenced to the leaf's HGNC/MGI/RGD/ZFIN/Xenbase gene id)")
    annots: list[dict] = []
    for i in range(0, len(all_accs), 40):
        annots.extend(quickgo(geneProductId=",".join(all_accs[i : i + 40])))
    by_acc: dict[str, list[dict]] = {}
    for a in annots:
        by_acc.setdefault(a["geneProductId"].split(":")[1], []).append(a)
    w(f"rows returned: {len(annots)}; evidence codes: "
      + " ".join(f"{k}={v}" for k, v in Counter(a["goEvidence"] for a in annots).most_common()))
    w("leaves with no annotation other than IEA/IBA on any queried accession are listed at the end.")
    silent: list[str] = []
    for leaf in fam.leaves:
        mine = [a for acc in gene_accs[leaf] for a in by_acc.get(acc, []) if a["goEvidence"] not in {"IEA", "IBA"}]
        if not mine:
            silent.append(fam.name(leaf))
            continue
        w(f"{fam.sf(leaf)} {fam.name(leaf)} (accessions {', '.join(gene_accs[leaf])}):")
        seen = set()
        for a in sorted(mine, key=lambda a: (a["goAspect"], a["goId"], a["goEvidence"], a["reference"])):
            key = (a["goId"], a["qualifier"], a["goEvidence"], a["reference"])
            if key in seen:
                continue
            seen.add(key)
            mark = "EXP" if a["goEvidence"] in EXPERIMENTAL else "   "
            w(f"    {mark} {a['geneProductId']} {a['qualifier']} {a['goId']} {a['goEvidence']} "
              f"{a['reference']} by {a.get('assignedBy')} {a.get('date')}")
    w(f"leaves with only IEA/IBA rows or none ({len(silent)}): " + "; ".join(silent))
    w("")
    w("### terms looked up by id")
    labels = {t["id"]: t["name"] for t in get_json(
        f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{','.join(TERMS)}")["results"]}
    for term in TERMS:
        total = quickgo_hits(goId=term, goUsage="exact")
        fam_rows = [a for a in annots if a["goId"] == term]
        exp = sorted({f"{a['symbol']}({a['geneProductId'].split(':')[1]}) {a['goEvidence']} {a['reference']}"
                      for a in fam_rows if a["goEvidence"] in EXPERIMENTAL})
        iba = sorted({a["geneProductId"].split(":")[1] for a in fam_rows if a["goEvidence"] == "IBA"})
        w(f"{term} {labels.get(term, '?')}: {total} rows in all of QuickGO (exact term); on tree-leaf genes "
          f"{len(fam_rows)} rows, IBA on {len(iba)} accessions; experimental: " + ("; ".join(exp) or "none"))
        if 0 < total <= 25:
            holders = sorted({f"{a['symbol']}({a['geneProductId'].split(':')[1]}, taxon {a['taxonId']}) "
                              f"{a['goEvidence']} {a['reference']}" for a in quickgo(goId=term, goUsage="exact")})
            w(f"    every row of {term} in QuickGO: " + "; ".join(holders))
    w("")
    w("### comparator check for the phospholipase C-activating receptor signaling terms")
    plc = get_json("https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0007200/descendants",
                   {"relations": "is_a"})["results"][0]["descendants"]
    plc_terms = ["GO:0007200", *plc]
    w(f"GO:0007200 and its {len(plc)} is_a descendants are the term set")
    for acc, role in {**{tree.leaf(h).accession: "endothelin (this family)" for h in humans}, **COMPARATORS}.items():
        entry = entries.get(acc) or cached_json(f"uniprot-{acc}.json", f"{UNIPROT}/{acc}.json")
        gene = entry.get("genes", [{}])[0].get("geneName", {}).get("value", "?")
        rows_all = quickgo(geneProductId=acc)
        hits = sorted({f"{a['goId']} {a['goEvidence']} {a['reference']}" for a in rows_all if a["goId"] in plc_terms})
        w(f"{acc} {gene} [{role}]: {len(rows_all)} rows in total; PLC-activating GPCR pathway rows: "
          + ("; ".join(hits) or "none"))
    w("")

    # ---- 9. nodes named in the review ---------------------------------------------------
    w("## 9. Nodes named in the review file")
    text = (HERE / f"{FAMILY}-review.yaml").read_text()
    for ptn in sorted(set(re.findall(r"PTN\d{9}", text))):
        an = tree.an_of.get(ptn)
        w(fam.describe(an) if an else f"{ptn}: NOT IN PINNED TREE")
    for na in reference.get("node_assessments", []):
        action = na.get("proposed_action")
        if action:
            target = (action.get("target_node_id") or "").removeprefix("PANTHER:")
            an = tree.an_of.get(target)
            w(f"proposed action on {na['node_id']} {na['asserted_term']['id']}: {action['paint_action']} "
              f"target {fam.describe(an) if an else target or '(none)'}")
    (HERE / f"{FAMILY}-family-analysis.txt").write_text("\n".join(out) + "\n")
    print(f"wrote {FAMILY}-family-analysis.txt ({len(out)} lines)")


if __name__ == "__main__":
    main()
