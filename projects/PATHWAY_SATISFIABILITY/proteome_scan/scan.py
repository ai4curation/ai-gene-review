"""Scan UniProt proteomes against every module: which are realized, and where are the holes?

The oracle is the proteome's own first-pass UniProt annotation: per protein, its GO
ids and its PANTHER, InterPro, NCBIfam and Pfam cross-references. The logic is the
module engine (``ai_gene_review.module_logic``); only the predicate is new.

A step (atom) is scored against one proteome at four levels, best first:

* ``named``         - a UniProt accession the module names is in this proteome;
* ``function``      - a protein is annotated to a required GO molecular function or
  an is_a/part_of descendant;
* ``selector``      - a protein carries a family or domain selector of the step,
  exactly as the module states it (a PANTHER family or subfamily, InterPro, NCBIfam, Pfam),
  or is a leaf below one of the step's ``clade_nodes`` in the PANTHER family tree. A
  clade node can only find proteins of a genome PANTHER includes; the tree is the one
  the PANTHER API serves on the day, and its release is written to the output;
* ``parent_family`` - the step selects a PANTHER subfamily and a protein is in the
  same family but another subfamily.

``strict`` satisfaction accepts ``named`` and ``function``, and ``selector`` for a
step that requires no function (a structural subunit); ``lenient`` also accepts
``selector`` for a step that does. A step that holds only leniently is an
**annotation hole**: a member of the step's family is present but nothing in the
proteome is annotated to the step's function; the members are listed as candidates.
A step with a function or a family/domain selector that nothing matches is a
**missing step**. ``parent_family`` never satisfies a step, because another subfamily
is usually a paralog with another substrate; its members are listed on the missing
step as ``paralog_candidates``, which is also how a subfamily selector that is too
narrow for this lineage shows up. A step grounded only by accessions of
another organism, or by a selector a protein table cannot answer (an RFAM RNA
family, a PANTHER PTN node), is **unevaluable** here; such steps are assumed to hold when deciding
whether a module is blocked, so they never produce a hole.

Module status, per proteome:

* ``SATISFIED``            - holds strictly, with no unevaluable step in the way;
* ``SATISFIED_BY_FAMILY``  - holds only leniently (every blocking step is an annotation hole);
* ``UNEVALUABLE``          - holds only if unevaluable steps are assumed present;
* ``NEAR_COMPLETE``        - at most ``--max-gaps`` innermost gaps and at least
  ``--min-fraction`` of evaluable steps hold;
* ``INCOMPLETE``           - some evaluable step holds, but not near complete;
* ``ABSENT``               - no evaluable step holds.

When a module records ``occurrences`` (evidenced statements that an organism does or
does not realize it) and one applies to the proteome, the module's entry gains
``known`` and a ``reading`` of the computed status against it: ``AGREES``,
``ANNOTATION_GAP``, ``GAP``, ``OVER_CALL`` or ``UNDECIDED`` (see ``reading``). This is
the input that separates an absent pathway from an unassigned step.

Taxon scope follows the module's root ``context.taxa``: ``in_clade`` (a listed taxon
is in the proteome's lineage), ``undeclared`` (none listed), ``other_organism`` (only
single organisms outside the lineage, which say where the module was curated) and
``out_of_clade`` (a listed clade excludes the proteome).

Presence is an upper bound: a GO annotation or family hit permits a step, it does not
show the pathway runs. Family-level hits do not separate paralogs.

Usage (from the repository root)::

    uv run python projects/PATHWAY_SATISFIABILITY/proteome_scan/scan.py \
        UP000000625 UP000035170 -o projects/PATHWAY_SATISFIABILITY/proteome_scan/results

This scan differs from ``ai_gene_review.module_scan`` (the ``scan-module`` CLI), which
takes one module and searches target genomes for its members through the InterPro API
and phmmer. This one runs no search: it takes every module and one proteome's existing
annotation, and evaluates the module logic.

Each output file records the run date, the GO release and the PANTHER tree release, a
``summary_in_scope`` block (the counts the README reports) and status counts for every
module by scope. UniProt content is whatever the cached download holds; its release is
not recorded. Per-module detail is given
only for in-scope modules (``in_clade`` or ``undeclared``) that have an annotation hole
or a missing step, and for every module with a known occurrence. Downloads are cached in the git-ignored ``.cache/proteome_scan``.
"""

from __future__ import annotations

import argparse
import csv
import datetime
import io
import json
import re
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from ai_gene_review.etl.panther_trees import (
    TREE_URL,
    compact_tree,
    leaves_below,
    served_release,
)
from ai_gene_review.module_logic import (
    Atom,
    Circuit,
    compile_module_file,
    gap_report,
    is_satisfied,
    iter_atoms,
)

UNIPROT = "https://rest.uniprot.org"
GO_OBO = "https://purl.obolibrary.org/obo/go/go-basic.obo"
CACHE = Path(".cache/proteome_scan")
FIELDS = "accession,reviewed,gene_primary,gene_oln,protein_name,go_id,xref_panther,xref_interpro,xref_ncbifam,xref_pfam"
PARENT = re.compile(r"^(?:is_a: |relationship: part_of )(GO:\d+)")
IN_SCOPE = ("in_clade", "undeclared")
PANTHER_FAMILY = re.compile(r"^PANTHER:(PTHR\d+)")
BINOMIAL = re.compile(r"^[A-Z][a-z]+ [a-z]")
#: Selector prefixes a UniProt protein table can answer; RFAM and PANTHER PTN nodes are not.
INDEXED = ("PANTHER:PTHR", "InterPro:", "NCBIfam:", "Pfam:")
LEVELS = ("named", "function", "selector", "parent_family")
MAX_CANDIDATES = 6


def cached(name: str, url: str) -> str:
    """Return the text at ``url``, downloading it once into the cache."""
    path = CACHE / name
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        # PANTHER refuses urllib's default agent.
        request = urllib.request.Request(url, headers={"User-Agent": "module-proteome-scan"})
        with urllib.request.urlopen(request, timeout=600) as resp:
            path.write_bytes(resp.read())
    return path.read_text()


def go_descendants() -> tuple[dict[str, set[str]], dict[str, str], dict[str, str]]:
    """Children by is_a/part_of, alt_id -> primary id, and labels, from go-basic."""
    children: dict[str, set[str]] = defaultdict(set)
    alt: dict[str, str] = {}
    labels: dict[str, str] = {}
    for stanza in cached("go-basic.obo", GO_OBO).split("\n[Term]\n")[1:]:
        stanza = stanza.split("\n[Typedef]")[0]
        term = ""
        for line in stanza.splitlines():
            if line.startswith("id: "):
                term = line[4:]
            elif line.startswith("name: "):
                labels[term] = line[6:]
            elif line.startswith("alt_id: "):
                alt[line[8:]] = term
            elif match := PARENT.match(line):
                children[match.group(1)].add(term)
    return children, alt, labels


def go_release() -> str:
    """The ``data-version`` of the cached go-basic file."""
    match = re.search(r"^data-version: (\S+)", cached("go-basic.obo", GO_OBO), re.MULTILINE)
    return match.group(1) if match else "unknown"


def summarize(results: dict[str, dict]) -> dict:
    """Counts over in-scope modules, the numbers the README table reports.

    Holes and missing steps are counted once per step id, with any ``module#`` prefix
    dropped. That merges a step reached through ``module_ref`` from several modules, and
    also steps of the same id in different modules (the same activity modelled twice).
    When merged holes differ in candidate count, the one from the last module in name
    order is counted. Missing steps are counted only in near-complete modules.

    >>> hole = {"step": "m#a", "candidate_count": 1}
    >>> results = {
    ...   "x": {"scope": "in_clade", "status": "SATISFIED_BY_FAMILY", "annotation_holes": [hole]},
    ...   "y": {"scope": "undeclared", "status": "NEAR_COMPLETE",
    ...         "annotation_holes": [{"step": "a", "candidate_count": 1}, {"step": "b", "candidate_count": 3}],
    ...         "missing_steps": [{"absent": [{"step": "c"}, {"step": "m#c"}]}]},
    ...   "z": {"scope": "out_of_clade", "status": "NEAR_COMPLETE", "missing_steps": [{"absent": [{"step": "d"}]}]}}
    >>> summarize(results)
    {'modules': {'SATISFIED_BY_FAMILY': 1, 'NEAR_COMPLETE': 1}, 'annotation_holes': 2, 'single_candidate_holes': 1, 'missing_steps': 1}
    """
    in_scope = [r for r in results.values() if r["scope"] in IN_SCOPE]
    holes = {h["step"].split("#")[-1]: h for r in in_scope for h in r.get("annotation_holes", [])}
    missing = {
        a["step"].split("#")[-1]
        for r in in_scope
        if r["status"] == "NEAR_COMPLETE"
        for gap in r.get("missing_steps", [])
        for a in gap["absent"]
    }
    return {
        "modules": dict(Counter(r["status"] for r in in_scope)),
        "annotation_holes": len(holes),
        "single_candidate_holes": sum(h["candidate_count"] == 1 for h in holes.values()),
        "missing_steps": len(missing),
    }


class Trees:
    """PANTHER family trees as the API serves them today, cached; ``releases`` records what was served."""

    def __init__(self) -> None:
        self.releases: set[str] = set()
        self._trees: dict[str, dict] = {}

    def __call__(self, family: str) -> dict:
        if family not in self._trees:
            payload = json.loads(cached(f"tree-{family}.json", f"{TREE_URL}?family={family}"))
            self.releases.add(served_release(payload) or "unknown")
            self._trees[family] = compact_tree(payload)
        return self._trees[family]


def clade_members(tree: dict, node: str) -> set[str]:
    """UniProt accessions of the leaves at or below ``node``.

    >>> tree = {"leaves": {"PTN3": {"uniprot": "P1"}, "PTN4": {"uniprot": ""}}, "under": {"PTN1": ["PTN3", "PTN4"]}}
    >>> clade_members(tree, "PTN1"), clade_members(tree, "PTN9")
    ({'P1'}, set())
    """
    return {acc for leaf in leaves_below(tree, node) if (acc := tree["leaves"][leaf].get("uniprot"))}


def closure(term: str, children: dict[str, set[str]]) -> set[str]:
    """``term`` and all its is_a/part_of descendants.

    >>> sorted(closure("a", {"a": {"b"}, "b": {"c"}}))
    ['a', 'b', 'c']
    """
    seen, stack = {term}, [term]
    while stack:
        for child in children.get(stack.pop(), ()):
            if child not in seen:
                seen.add(child)
                stack.append(child)
    return seen


@dataclass
class Proteome:
    upid: str
    organism: str
    taxon_id: int
    lineage: set[str]
    proteins: dict[str, dict] = field(default_factory=dict)
    by_go: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    by_selector: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))


def split(value: str) -> list[str]:
    """Split a UniProt multi-value TSV cell.

    >>> split("PTHR1;PTHR1:SF2;"), split("GO:1; GO:2")
    (['PTHR1', 'PTHR1:SF2'], ['GO:1', 'GO:2'])
    """
    return [x.strip() for x in (value or "").split(";") if x.strip()]


def load_proteome(upid: str) -> Proteome:
    info = json.loads(cached(f"{upid}.json", f"{UNIPROT}/proteomes/{upid}.json"))
    taxon = info["taxonomy"]["taxonId"]
    tax = json.loads(cached(f"taxon-{taxon}.json", f"{UNIPROT}/taxonomy/{taxon}.json"))
    lineage = {f"NCBITaxon:{taxon}"} | {f"NCBITaxon:{x['taxonId']}" for x in tax.get("lineage", [])}
    params = urllib.parse.urlencode({"query": f"proteome:{upid}", "format": "tsv", "fields": FIELDS})
    proteome = Proteome(upid, info["taxonomy"]["scientificName"], taxon, lineage)
    rows = csv.DictReader(io.StringIO(cached(f"{upid}.tsv", f"{UNIPROT}/uniprotkb/stream?{params}")), delimiter="\t")
    for row in rows:
        accession = row["Entry"]
        proteome.proteins[accession] = {
            "accession": accession,
            "gene": row["Gene Names (primary)"] or row["Gene Names (ordered locus)"],
            "name": re.sub(r" \(.*", "", row["Protein names"]),
            "reviewed": row["Reviewed"] == "reviewed",
        }
        for go in split(row["Gene Ontology IDs"]):
            proteome.by_go[go].add(accession)
        for prefix, column in (("PANTHER", "PANTHER"), ("InterPro", "InterPro"), ("NCBIfam", "NCBIfam"), ("Pfam", "Pfam")):
            for identifier in split(row[column]):
                proteome.by_selector[f"{prefix}:{identifier}"].add(accession)
    return proteome


class Oracle:
    """Score atoms against one proteome; results are cached per atom."""

    def __init__(
        self,
        proteome: Proteome,
        children: dict[str, set[str]],
        alt: dict[str, str],
        trees: Callable[[str], dict] | None = None,
    ):
        self.proteome, self.children, self.alt, self.trees = proteome, children, alt, trees
        self._closures: dict[str, set[str]] = {}
        self._scores: dict[Atom, dict[str, set[str]]] = {}

    def function_hits(self, term: str) -> set[str]:
        term = self.alt.get(term, term)
        if term not in self._closures:
            self._closures[term] = closure(term, self.children)
        hits: set[str] = set()
        for descendant in self._closures[term]:
            hits |= self.proteome.by_go.get(descendant, set())
        return hits

    def score(self, atom: Atom) -> dict[str, set[str]]:
        """Proteins supporting ``atom`` at each level."""
        if atom not in self._scores:
            support: dict[str, set[str]] = {level: set() for level in LEVELS}
            support["named"] = {u.split("-")[0] for u in atom.uniprots} & self.proteome.proteins.keys()
            for term in atom.function_ids:
                support["function"] |= self.function_hits(term)
            for selector in (*atom.family_ids, *atom.domain_ids):
                support["selector"] |= self.proteome.by_selector.get(selector, set())
                if selector.startswith("PANTHER:PTHR") and ":SF" in selector:
                    parent = selector.rpartition(":SF")[0]
                    support["parent_family"] |= self.proteome.by_selector.get(parent, set())
            if self.trees and atom.clade_node_ids:
                families = {m.group(1) for s in atom.family_ids if (m := PANTHER_FAMILY.match(s))}
                for family in sorted(families):
                    for node in atom.clade_node_ids:
                        members = clade_members(self.trees(family), node.split(":", 1)[1])
                        support["selector"] |= members & self.proteome.proteins.keys()
            support["parent_family"] -= support["selector"]
            self._scores[atom] = support
        return self._scores[atom]

    def level(self, atom: Atom) -> str | None:
        """The best level at which ``atom`` holds; ``parent_family`` is not holding."""
        support = self.score(atom)
        return next((level for level in LEVELS[:3] if support[level]), None)

    def strict(self, atom: Atom) -> bool:
        level = self.level(atom)
        return level in ("named", "function") or (level == "selector" and not atom.function_ids)

    def evaluable(self, atom: Atom) -> bool:
        """True when this proteome could show the step present or absent."""
        selectors = (*atom.family_ids, *atom.domain_ids)
        indexed = any(s.startswith(INDEXED) for s in selectors)
        return bool(atom.function_ids or self.score(atom)["named"] or indexed or self.score(atom)["selector"])


def scope(doc: dict, lineage: set[str]) -> str:
    """Taxon scope of a module's root ``context.taxa`` for a proteome lineage.

    >>> taxa = lambda *t: {"module": {"context": {"taxa": [{"term": {"id": i, "label": l}} for i, l in t]}}}
    >>> scope(taxa(("NCBITaxon:2", "Bacteria")), {"NCBITaxon:2"})
    'in_clade'
    >>> scope(taxa(("NCBITaxon:9606", "Homo sapiens")), {"NCBITaxon:2"})
    'other_organism'
    >>> scope(taxa(("NCBITaxon:33208", "Metazoa")), {"NCBITaxon:2"}), scope({"module": {}}, set())
    ('out_of_clade', 'undeclared')
    """
    taxa = [t.get("term") or {} for t in ((doc["module"].get("context") or {}).get("taxa") or [])]
    taxa = [t for t in taxa if str(t.get("id", "")).startswith("NCBITaxon:")]
    if not taxa:
        return "undeclared"
    if any(t["id"] in lineage for t in taxa):
        return "in_clade"
    if all(BINOMIAL.match(t.get("label") or "") for t in taxa):
        return "other_organism"
    return "out_of_clade"


def known_occurrence(doc: dict, lineage: set[str]) -> str | None:
    """What the module's ``occurrences`` say about a proteome with this lineage.

    An occurrence applies to its taxon and everything below it. Returns ``PRESENT``,
    ``ABSENT``, ``CONFLICT`` when statements about taxa in the lineage disagree, or
    None when no statement applies.

    >>> occ = lambda taxon, status: {"taxon": {"term": {"id": taxon}}, "status": status}
    >>> doc = {"occurrences": [occ("NCBITaxon:562", "ABSENT"), occ("NCBITaxon:9606", "PRESENT")]}
    >>> known_occurrence(doc, {"NCBITaxon:562", "NCBITaxon:2"}), known_occurrence(doc, {"NCBITaxon:4932"})
    ('ABSENT', None)
    >>> known_occurrence({"occurrences": [occ("NCBITaxon:2", "PRESENT"), occ("NCBITaxon:562", "ABSENT")]}, {"NCBITaxon:562", "NCBITaxon:2"})
    'CONFLICT'
    """
    statuses = {
        o["status"]
        for o in doc.get("occurrences") or []
        if ((o.get("taxon") or {}).get("term") or {}).get("id") in lineage
    }
    if not statuses:
        return None
    return statuses.pop() if len(statuses) == 1 else "CONFLICT"


def reading(status: str, known: str) -> str:
    """How a module's computed status reads against what is known of the organism.

    * ``AGREES``         - known present and satisfied, or known absent and absent or incomplete;
    * ``ANNOTATION_GAP`` - known present, and the module holds only through family members
      that lack the function annotation;
    * ``GAP``            - known present, and a step has nothing: a lead worth pursuing;
    * ``OVER_CALL``      - known absent, yet the module is satisfied or near complete, which
      measures how far family and function matches over-reach;
    * ``UNDECIDED``      - the status rests on steps this proteome cannot judge, or the
      occurrence statements conflict.

    >>> [reading(s, "PRESENT") for s in ("SATISFIED", "SATISFIED_BY_FAMILY", "NEAR_COMPLETE", "ABSENT", "UNEVALUABLE")]
    ['AGREES', 'ANNOTATION_GAP', 'GAP', 'GAP', 'UNDECIDED']
    >>> [reading(s, "ABSENT") for s in ("ABSENT", "INCOMPLETE", "NEAR_COMPLETE", "SATISFIED")]
    ['AGREES', 'AGREES', 'OVER_CALL', 'OVER_CALL']
    >>> reading("SATISFIED", "CONFLICT")
    'UNDECIDED'
    """
    if status == "UNEVALUABLE" or known == "CONFLICT":
        return "UNDECIDED"
    if known == "PRESENT":
        return {"SATISFIED": "AGREES", "SATISFIED_BY_FAMILY": "ANNOTATION_GAP"}.get(status, "GAP")
    return "AGREES" if status in ("ABSENT", "INCOMPLETE") else "OVER_CALL"


def describe(proteome: Proteome, accessions: set[str]) -> list[dict]:
    """Up to ``MAX_CANDIDATES`` proteins, reviewed first."""
    proteins = sorted((proteome.proteins[a] for a in accessions), key=lambda p: (not p["reviewed"], p["accession"]))
    return [{k: v for k, v in p.items() if v not in ("", False)} for p in proteins[:MAX_CANDIDATES]]


def scan_module(circuit: Circuit, oracle: Oracle, labels: dict[str, str], max_gaps: int, min_fraction: float) -> dict:
    atoms = list(dict.fromkeys(iter_atoms(circuit)))
    evaluable = [a for a in atoms if oracle.evaluable(a)]
    levels = {a: oracle.level(a) for a in atoms}

    strict = oracle.strict

    def lenient(atom: Atom) -> bool:
        return levels[atom] is not None

    def optimistic(atom: Atom) -> bool:
        return lenient(atom) or not oracle.evaluable(atom)

    holding = [a for a in evaluable if lenient(a)]
    result: dict = {
        "steps": len(atoms),
        "evaluable_steps": len(evaluable),
        "steps_holding": len(holding),
        "steps_by_level": dict(Counter(levels[a] for a in holding)),
    }
    if is_satisfied(circuit, strict):
        result["status"] = "SATISFIED"
        return result
    gaps = gap_report(circuit, optimistic)
    fraction = len(holding) / len(evaluable) if evaluable else 0.0
    if is_satisfied(circuit, lenient):
        result["status"] = "SATISFIED_BY_FAMILY"
    elif not gaps:
        result["status"] = "UNEVALUABLE"
    elif not holding:
        result["status"] = "ABSENT"
        return result
    elif len(gaps) <= max_gaps and fraction >= min_fraction:
        result["status"] = "NEAR_COMPLETE"
    else:
        result["status"] = "INCOMPLETE"
        result["gaps"] = len(gaps)
        return result

    # Annotation holes: steps that block the strict reading and hold only through a family member.
    holes = []
    for gap in gap_report(circuit, strict):
        for atom in gap.absent:
            support = oracle.score(atom)
            if not lenient(atom):
                continue
            level = levels[atom]
            holes.append({
                "step": atom.node_id,
                "label": atom.label,
                "function": [f"{t} {labels.get(t, '')}".strip() for t in atom.function_ids],
                "basis": level,
                "selectors": [s for s in (*atom.family_ids, *atom.domain_ids) if oracle.proteome.by_selector.get(s)],
                "candidate_count": len(support[level]),
                "candidates": describe(oracle.proteome, support[level]),
            })
    if holes:
        result["annotation_holes"] = list({h["step"]: h for h in holes}.values())
    if gaps:
        result["missing_steps"] = [
            {
                "gap": "/".join(gap.path),
                "layer": gap.layer,
                "partial": gap.partial,
                "absent": [
                    {
                        "step": a.node_id,
                        "label": a.label,
                        "function": [f"{t} {labels.get(t, '')}".strip() for t in a.function_ids],
                        "selectors": [*a.family_ids, *a.domain_ids],
                        "paralog_candidates": describe(oracle.proteome, oracle.score(a)["parent_family"]),
                    }
                    for a in gap.absent
                    if oracle.evaluable(a)
                ],
            }
            for gap in gaps
        ]
    return result


def scan(
    upid: str, modules: list[tuple[str, dict, Circuit]], go, max_gaps: int, min_fraction: float, trees: Trees | None = None
) -> dict:
    children, alt, labels = go
    proteome = load_proteome(upid)
    oracle = Oracle(proteome, children, alt, trees)
    results = {}
    for stem, doc, circuit in modules:
        entry = {"scope": scope(doc, proteome.lineage), **scan_module(circuit, oracle, labels, max_gaps, min_fraction)}
        known = known_occurrence(doc, proteome.lineage)
        if known:
            entry["known"] = known
            entry["reading"] = reading(entry["status"], known)
            if entry["reading"] == "GAP" and "missing_steps" not in entry:
                # Known to run here, so every missing step matters, however incomplete the module looks.
                detail = scan_module(circuit, oracle, labels, len(list(iter_atoms(circuit))), 0.0)
                entry["missing_steps"] = detail.get("missing_steps", [])
        results[stem] = entry
    proteins = proteome.proteins.values()
    counts: dict[str, Counter] = defaultdict(Counter)
    for entry in results.values():
        counts[entry["scope"]][entry["status"]] += 1
    return {
        "proteome": upid,
        "run_date": datetime.datetime.now(tz=datetime.UTC).date().isoformat(),
        "go_release": go_release(),
        "organism": proteome.organism,
        "taxon": f"NCBITaxon:{proteome.taxon_id}",
        "proteins": len(proteome.proteins),
        "reviewed": sum(p["reviewed"] for p in proteins),
        "with_go": len(set().union(*proteome.by_go.values())) if proteome.by_go else 0,
        "with_panther": len(set().union(*(v for k, v in proteome.by_selector.items() if k.startswith("PANTHER:")), set())),
        "panther_tree_releases": sorted(trees.releases) if trees else [],
        "summary_in_scope": summarize(results),
        "known_occurrences": dict(Counter(e["reading"] for e in results.values() if "reading" in e)),
        "status_by_scope": {s: dict(c) for s, c in sorted(counts.items())},
        # Detail only where a curator has something to act on: in-scope modules with a hole or a gap.
        "modules": {
            stem: entry
            for stem, entry in results.items()
            if "known" in entry
            or (entry["scope"] in IN_SCOPE and (entry.get("annotation_holes") or entry.get("missing_steps")))
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("upids", nargs="+", help="UniProt proteome ids")
    parser.add_argument("--modules", type=Path, default=Path("modules"))
    parser.add_argument("-o", "--output", type=Path, required=True, help="output directory, one YAML per proteome")
    parser.add_argument("--max-gaps", type=int, default=2)
    parser.add_argument("--min-fraction", type=float, default=0.75)
    args = parser.parse_args(argv)
    go = go_descendants()
    modules = []
    for path in sorted(args.modules.glob("*.yaml")):
        modules.append((path.stem, yaml.safe_load(path.read_text()), compile_module_file(path)))
    args.output.mkdir(parents=True, exist_ok=True)
    trees = Trees()
    for upid in args.upids:
        report = scan(upid, modules, go, args.max_gaps, args.min_fraction, trees)
        (args.output / f"{upid}.yaml").write_text(yaml.safe_dump(report, sort_keys=False, width=200))
        print(upid, report["organism"], report["proteins"], report["status_by_scope"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
