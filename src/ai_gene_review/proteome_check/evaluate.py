"""Decide which modules one proteome satisfies, and on what evidence.

Each module is compiled to its boolean circuit by :mod:`ai_gene_review.module_logic`
and evaluated with a proteome oracle built from release-pinned bulk files. A step
(:class:`~ai_gene_review.module_logic.Atom`) can be supported five ways:

``NAMED``
    the module names an accession of this organism that is in the proteome;
``FAMILY``
    a protein in the proteome matches the step's own family selector (PANTHER,
    InterPro, Pfam or NCBIfam) and carries any InterPro domain the step requires;
``ORTHOLOG``
    PANTHER's gene tree places a protein of this organism as an ortholog (LDO or O) of
    an exemplar the module names;
``SUBFAMILY``
    used only for an exemplar with no ortholog row: a protein shares its PANTHER
    subfamily. This reaches exemplars of organisms outside the ortholog archive and
    bacterial ones, whose plastid counterparts PANTHER calls xenologs;
``FUNCTION``
    GOA annotates some protein to the step's molecular function or an ``is_a``
    descendant, whether or not the module's selectors reach that protein. This counts
    only for a catalytic or transporter activity carried by at most ``max_genes`` genes.
    Regulator, adaptor and binding terms do not identify a carrier: "cysteine-type
    endopeptidase inhibitor activity" would let any cystatin stand in for securin.

All but the last are *sequence* evidence. A step is **concordant** when a sequence
carrier is itself annotated to the step's function (a named accession counts as
concordant: the curator asserted it). The module is evaluated at rising permissiveness
and gets the first verdict that holds:

``SATISFIED``             every required step is concordant, or has sequence evidence and
                          states no function to check;
``SATISFIED_UNCONFIRMED`` needs a sequence carrier that GOA does not annotate to the
                          step's function (an annotation gap or a paralog match);
``SATISFIED_BY_FUNCTION`` needs a step reached only through GOA (the module's selectors
                          miss the carrier);
``UNEVALUABLE``           fails only on steps with no usable selector (no family, no exemplar
                          PANTHER has placed, and only a generic function such as
                          "electron transfer activity");
``UNSATISFIED``           some required step has no support of any kind.

Taxon context: the engine ignores ``context.taxa`` on nested nodes, so a second,
*taxon-aware* verdict drops variants and optional-izes parts whose declared taxa all lie
outside the organism's lineage.
"""

from __future__ import annotations

import json
import os
import tempfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from functools import partial
from multiprocessing import Pool
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional

import yaml

from ai_gene_review.etl.panther_families import PANTHER_RELEASE
from ai_gene_review.module_logic import (
    Atom,
    Circuit,
    compile_module_file,
    core_atoms,
    gap_report,
    is_satisfied,
    iter_atoms,
)
from ai_gene_review.proteome_check.config import Config
from ai_gene_review.proteome_check.index import (
    Proteome,
    bare,
    fetch_sources,
    load_exemplars,
    load_proteome,
    organelle_counts,
)

VERDICTS = ("SATISFIED", "SATISFIED_UNCONFIRMED", "SATISFIED_BY_FUNCTION", "UNEVALUABLE", "UNSATISFIED")


@dataclass(frozen=True)
class Support:
    """What the proteome offers for one step."""

    named: frozenset[str] = frozenset()
    family: frozenset[str] = frozenset()
    ortholog: frozenset[str] = frozenset()
    subfamily: frozenset[str] = frozenset()
    function: frozenset[str] = frozenset()       #: informative function carriers
    function_exp: frozenset[str] = frozenset()
    function_genes: int = 0                      #: genes with the function, before any cut-off
    states_function: bool = False
    evaluable: bool = True
    stale_named: tuple[str, ...] = ()            #: this organism's accessions absent from the proteome
    parent_family: frozenset[str] = frozenset()  #: carriers of the PTHR family when its subfamily has none
    concordant: frozenset[str] = frozenset()     #: sequence carriers annotated to the function
    selectable: bool = False                     #: a family, domain or placed exemplar could find a carrier

    @property
    def sequence(self) -> frozenset[str]:
        """Every carrier reached by name, family, orthology or subfamily."""
        return self.named | self.family | self.ortholog | self.subfamily

    @property
    def tier(self) -> str:
        """The strongest reading of this step.

        >>> Support(named=frozenset({"A"})).tier
        'CONCORDANT'
        >>> Support(family=frozenset({"A"}), states_function=True).tier
        'UNCONFIRMED'
        >>> Support(family=frozenset({"A"})).tier
        'CONCORDANT'
        >>> Support(function=frozenset({"A"}), states_function=True).tier
        'FUNCTION_ONLY'
        >>> Support(states_function=True).tier, Support(evaluable=False).tier
        ('ABSENT', 'UNEVALUABLE')
        """
        if self.named or self.concordant or (self.sequence and not self.states_function):
            return "CONCORDANT"
        if self.sequence:
            return "UNCONFIRMED"
        if self.function:
            return "FUNCTION_ONLY"
        return "ABSENT" if self.evaluable else "UNEVALUABLE"


#: Step tiers accepted by each verdict, from strictest to most permissive.
ACCEPTED: dict[str, frozenset[str]] = {
    "SATISFIED": frozenset({"CONCORDANT"}),
    "SATISFIED_UNCONFIRMED": frozenset({"CONCORDANT", "UNCONFIRMED"}),
    "SATISFIED_BY_FUNCTION": frozenset({"CONCORDANT", "UNCONFIRMED", "FUNCTION_ONLY"}),
    "UNEVALUABLE": frozenset({"CONCORDANT", "UNCONFIRMED", "FUNCTION_ONLY", "UNEVALUABLE"}),
}


def support(atom: Atom, p: Proteome, max_genes: int = 100, blind: bool = False) -> Support:
    """Collect the proteome's support for ``atom``.

    ``blind`` ignores the organism's own accessions that the module names, so only its family,
    foreign-exemplar and function selectors count.
    """
    uniprots = tuple(dict.fromkeys(bare(a) for a in atom.uniprots))
    named = frozenset(a for a in uniprots if a in p.members)
    stale = tuple(a for a in uniprots
                  if a not in p.members and a in p.exemplars and p.exemplars[a].taxon == p.taxon)
    ids = [i.split(":", 1)[1] for i in atom.family_ids if ":" in i]
    required = {d.split(":", 1)[1] for d in atom.domain_ids if ":" in d}

    def with_domains(accs: Iterable[str]) -> set[str]:
        return {a for a in accs if required <= p.domains.get(a, set())}

    family = with_domains(a for i in ids for a in p.families.get(i, ()))
    if not ids and required:
        family = set.intersection(*(p.families.get(d, set()) for d in required))
    parent: set[str] = set()
    if not family:
        parent = {a for i in ids if i.startswith("PTHR") and ":" in i for a in p.families.get(i.split(":")[0], ())}
    ortholog: set[str] = set()
    subfamily: set[str] = set()
    for acc in uniprots:
        exemplar = p.exemplars.get(acc)
        if acc in p.members or exemplar is None or exemplar.taxon == p.taxon:
            continue
        if acc in p.orthologs:
            ortholog |= p.orthologs[acc]
        else:
            subfamily |= {a for s in exemplar.panther if ":" in s for a in p.families.get(s, ())}
    ortholog, subfamily = with_domains(ortholog), with_domains(subfamily)

    functions = [p.go.primary(f) for f in atom.function_ids]
    carriers = {a for f in functions for a in p.functions.get(f, ())}
    carriers_exp = {a for f in functions for a in p.functions_exp.get(f, ())}
    specific = {a for f in functions if f in p.carrier_terms for a in p.functions.get(f, ())}
    informative = len({p.locus[a] for a in specific}) <= max_genes
    # Absence means something only where a selector could have found a carrier: a family or domain,
    # an exemplar PANTHER has placed, a named protein of this organism, or a carrier-identifying function.
    placed = any(a in p.exemplars and (p.exemplars[a].panther or p.exemplars[a].taxon == p.taxon) for a in uniprots)
    testable_function = informative and any(f in p.carrier_terms for f in functions)
    if blind:
        named = frozenset()
    return Support(
        named=named, family=frozenset(family), ortholog=frozenset(ortholog), subfamily=frozenset(subfamily),
        function=frozenset(specific) if informative else frozenset(),
        function_exp=frozenset(carriers_exp), function_genes=len({p.locus[a] for a in carriers}),
        states_function=bool(functions),
        evaluable=bool(ids or required or placed or testable_function), selectable=bool(ids or required or placed),
        stale_named=stale, parent_family=frozenset(parent),
        concordant=frozenset((named | family | ortholog | subfamily) & carriers),
    )


def verdict(circuit: Circuit, tier: Callable[[Atom], str]) -> str:
    """First verdict of :data:`ACCEPTED` under which the circuit is satisfied.

    >>> verdict(Atom("a", "a", None, "P1"), lambda a: "UNCONFIRMED")
    'SATISFIED_UNCONFIRMED'
    >>> verdict(Atom("a", "a", None, "P1"), lambda a: "ABSENT")
    'UNSATISFIED'
    """
    for name, accepted in ACCEPTED.items():
        if is_satisfied(circuit, lambda atom: tier(atom) in accepted):
            return name
    return "UNSATISFIED"


# --------------------------------------------------------------------------- #
# Module loading and taxon scope
# --------------------------------------------------------------------------- #
def context_taxa(node: dict) -> list[str]:
    """Bare NCBI ids of a node's declared taxa; free-text taxa become ``'?'``.

    >>> context_taxa({"context": {"taxa": [{"term": {"id": "NCBITaxon:3702"}}, {"preferred_term": "algae"}]}})
    ['3702', '?']
    """
    taxa = (node.get("context") or {}).get("taxa") or []
    return [str((t.get("term") or {}).get("id") or "?").split(":")[-1] for t in taxa]


def outside(node: dict, lineage: set[str]) -> bool:
    """True when every declared taxon is a resolved id outside ``lineage``.

    >>> rice = {"context": {"taxa": [{"term": {"id": "NCBITaxon:39947"}}]}}
    >>> outside(rice, {"3702", "3193"}), outside({}, {"3702"})
    (True, False)
    """
    taxa = context_taxa(node)
    return bool(taxa) and "?" not in taxa and not set(taxa) & lineage


def prune(node: dict, lineage: set[str], dropped: list[str]) -> dict:
    """Copy ``node`` without the variants, and with optional parts for the parts, declared for other taxa.

    A variant set whose variants are all foreign is kept unchanged, because an empty
    set would hold vacuously; it is reported as ``<id>:ALL_FOREIGN``.
    """
    out = dict(node)
    if node.get("parts"):
        out["parts"] = []
        for part in node["parts"]:
            part = dict(part)
            if outside(part["node"], lineage) and not part.get("optional"):
                dropped.append(part["node"].get("id", "?"))
                part["optional"] = True
            part["node"] = prune(part["node"], lineage, dropped)
            out["parts"].append(part)
    if node.get("variant_sets"):
        out["variant_sets"] = []
        for vs in node["variant_sets"]:
            vs = dict(vs)
            native = [v for v in vs.get("variants") or [] if not outside(v, lineage)]
            foreign = [v.get("id", "?") for v in vs.get("variants") or [] if outside(v, lineage)]
            if native:
                dropped.extend(foreign)
                vs["variants"] = [prune(v, lineage, dropped) for v in native]
            elif foreign:
                dropped.append(f"{vs.get('id', '?')}:ALL_FOREIGN")
            out["variant_sets"].append(vs)
    return out


@dataclass
class Module:
    """One compiled module with the facts used to place it in scope."""

    stem: str
    title: str
    taxa: list[str]
    concepts: list[str]
    circuit: Circuit
    dropped: list[str]
    pruned: Optional[Circuit] = None


def _load(path: Path, lineage: set[str]) -> tuple[Module, Optional[dict]]:
    """Compile one module file; return it with a taxon-pruned document when that differs."""
    doc = yaml.load(path.read_text(), Loader=yaml.CSafeLoader)
    root = doc["module"]
    dropped: list[str] = []
    pruned = prune(root, lineage, dropped)
    concepts = [tid for c in root.get("concepts") or []
                if (tid := str((c.get("term") or {}).get("id", ""))).startswith("GO:")]
    module = Module(path.stem, doc.get("title") or root.get("label") or path.stem, context_taxa(root),
                    concepts, compile_module_file(path), dropped)
    return module, ({**doc, "module": pruned} if dropped else None)


def _compile_in(directory: Path, stem: str) -> Circuit:
    return compile_module_file(directory / f"{stem}.yaml")


def references(circuit: Circuit) -> set[str]:
    """Stems of the modules reached through ``module_ref`` (from atom namespaces)."""
    return {a.node_id.split("#")[0] for a in iter_atoms(circuit) if "#" in a.node_id}


def load_modules(directory: Path, lineage: set[str], jobs: int) -> list[Module]:
    """Compile every module, plus the taxon-aware circuit where pruning changes it."""
    paths = sorted(directory.glob("*.yaml"))
    with Pool(jobs) as pool:
        loaded = pool.map(partial(_load, lineage=lineage), paths, chunksize=16)
        changed = {m.stem: doc for m, doc in loaded if doc is not None}
        modules = [m for m, _ in loaded]
        affected = [m for m in modules if m.stem in changed or references(m.circuit) & set(changed)]
        with tempfile.TemporaryDirectory() as tmp:
            for path in paths:
                target = Path(tmp) / path.name
                if path.stem in changed:
                    target.write_text(yaml.dump(changed[path.stem], Dumper=yaml.CSafeDumper))
                else:
                    os.symlink(path.resolve(), target)
            for module, circuit in zip(affected, pool.map(partial(_compile_in, Path(tmp)),
                                                          [m.stem for m in affected])):
                module.pruned = circuit
    return modules


def scope_of(module: Module, lineage: set[str], broad: frozenset[str], mapped: set[str], named: bool,
             extra: dict[str, str]) -> str:
    """Why a module is in the run, or ``CONTROL`` when it is not.

    ``LINEAGE_SCOPED`` modules declare a taxon of the organism's lineage below the ``broad``
    ones, ``EUKARYOTE_SCOPED`` only a broad one.
    """
    taxa = set(module.taxa)
    if taxa & (lineage - broad):
        return "LINEAGE_SCOPED"
    if taxa & broad:
        return "EUKARYOTE_SCOPED"
    if module.stem in extra:
        return extra[module.stem]
    if not taxa and (named or module.stem in mapped):
        return "UNSCOPED_LINEAGE_EVIDENCE"
    if module.stem in mapped or named:
        return "MAPPED_OTHER_TAXON"
    return "CONTROL"


# --------------------------------------------------------------------------- #
# Reporting
# --------------------------------------------------------------------------- #
def required_atoms(circuit: Circuit) -> set[Atom]:
    """Atoms on every route."""
    return set(core_atoms(circuit))


def describe_gaps(circuit: Circuit, supports: dict[Atom, Support], accepted: frozenset[str],
                  p: Proteome) -> Iterator[dict]:
    """Yield the innermost gaps at one permissiveness level with what the proteome offers instead."""
    for gap in gap_report(circuit, lambda a: supports[a].tier in accepted):
        steps = []
        for atom in gap.absent:
            s = supports[atom]
            step: dict[str, Any] = {"step": atom.node_id, "tier": s.tier}
            if atom.function_ids:
                step["function"] = [f"{f} {p.go.names.get(p.go.primary(f), 'OBSOLETE_OR_UNKNOWN')}"
                                    for f in atom.function_ids]
                step["genes_with_function"] = s.function_genes
            if atom.family_ids:
                step["family"] = list(atom.family_ids)
            if atom.uniprots:
                step["exemplars"] = [f"{a} [{p.exemplars[bare(a)].taxon if bare(a) in p.exemplars else '?'}]"
                                     for a in atom.uniprots]
            if s.stale_named:
                step["accessions_not_in_proteome"] = list(s.stale_named)
            if s.sequence:
                step["sequence_carriers"] = p.genes(s.sequence)[:8]
            if s.function:
                step["function_carriers"] = p.genes(s.function_exp & s.function or s.function)[:8]
            if s.parent_family:
                step["parent_family_members"] = p.genes(s.parent_family)[:8]
            steps.append(step)
        yield {"path": " > ".join(gap.path), "layer": gap.layer, "partial": gap.partial, "absent": steps}


def process_support(module: Module, p: Proteome) -> dict[str, Any]:
    """GOA biological-process support for the module's own GO process concepts."""
    any_, exp = set(), set()
    for concept in module.concepts:
        term = p.go.primary(concept)
        any_ |= p.processes.get(term, set())
        exp |= p.processes_exp.get(term, set())
    return {"concepts": module.concepts, "genes_any": len(p.genes(any_)), "genes_experimental": len(p.genes(exp))}


#: Adjudicated causes that a change to the module would settle, not a change to the organism.
FIXABLE = {"LINEAGE_ROUTE_NOT_MODELLED", "STEP_NOT_UNIVERSAL", "CARRIER_MISSED"}


def load_adjudications(path: Path) -> dict[str, dict]:
    """Curated readings by module; empty before any have been written."""
    return {row["module"]: row for row in yaml.safe_load(path.read_text())["adjudications"]} if path.exists() else {}


def step_name(atom: Atom) -> str:
    """Annoton id without the prefix of the module it was included from.

    >>> step_name(Atom("oxphos#cox5a", "cox5a", None, "P1"))
    'cox5a'
    """
    return atom.node_id.split("#")[-1]


def repaired_verdict(circuit: Circuit, supports: dict[Atom, Support], reading: dict) -> str:
    """Verdict if every step whose adjudicated cause is :data:`FIXABLE` counted as supported."""
    fixed = {s["step"] for s in reading.get("steps", []) if s["cause"] in FIXABLE}
    return verdict(circuit, lambda a: "CONCORDANT" if step_name(a) in fixed else supports[a].tier)


def table(result: dict[str, Any], modules_url: str) -> str:
    """Markdown table with one row per module of the run."""
    lines = [f"# Verdict for every module in the {result['proteome']['code']} run", "",
             "Generated by `just proteome-check`. [README](README.md) defines the columns.", "",
             "| Module | Scope | Verdict | Without named proteins | Cause | If the module were fixed |",
             "|---|---|---|---|---|---|"]
    order = {v: i for i, v in enumerate(reversed(VERDICTS))}
    for r in sorted(result["modules"], key=lambda r: (order[r["verdict"]], r["module"])):
        blind = r["blind_verdict"] if r["blind_verdict"] != r["verdict"] else "same"
        lines.append(f"| [{r['module']}]({modules_url}/{r['module']}.yaml) | {r['group']} | {r['verdict']} | {blind} "
                     f"| {r.get('cause', '')} | {r.get('verdict_if_fixed', '')} |")
    return "\n".join(lines) + "\n"


def load_scope(config: Config, known: set[str]) -> dict[str, str]:
    """Hand-placed modules and their group; fails on a module that does not exist."""
    extra = {row["module"]: row["group"]
             for path in config.scope_files for row in yaml.safe_load(path.read_text())["modules"]}
    if unknown := set(extra) - known:
        raise ValueError(f"scope files name unknown modules: {sorted(unknown)}")
    return extra


def load_pathways(config: Config) -> dict[str, list[str]]:
    """Module stem -> names of the pathways that the organism's pathway map lists it under."""
    pathways: dict[str, list[str]] = defaultdict(list)
    if config.pathway_map:
        for row in yaml.safe_load(config.pathway_map.read_text())["pathways"]:
            for stem in row.get("modules") or []:
                pathways[stem].append(row["name"])
    return pathways


@dataclass
class Run:
    """The result document together with the in-memory evidence other reports use."""

    result: dict[str, Any]
    proteome: Proteome
    supports: dict[str, dict[Atom, Support]]  #: by module stem, for the modules in the run
    circuits: dict[str, Circuit]


def run(config: Config, jobs: int = 4, max_genes: int = 100) -> Run:
    """Evaluate every module against the configured proteome."""
    fetch_sources(config)
    lineage_doc = json.loads((config.organism_cache / "lineage.json").read_text())
    lineage = {str(x["taxonId"]) for x in lineage_doc["lineage"]} | {config.taxon}
    with ThreadPoolExecutor(1) as pool, Pool(1) as worker:
        pending = pool.submit(worker.apply, load_proteome, (config,))
        modules = load_modules(config.modules, lineage, max(1, jobs - 1))
        p = pending.result()
    p.exemplars = load_exemplars((a for m in modules for atom in iter_atoms(m.circuit) for a in atom.uniprots), config)
    extra = load_scope(config, {m.stem for m in modules})
    pathways = load_pathways(config)
    readings = load_adjudications(config.directory / "adjudications.yaml")
    memo: dict[tuple[Atom, bool], Support] = {}

    def supports(circuit: Circuit, blind: bool = False) -> dict[Atom, Support]:
        for atom in iter_atoms(circuit):
            if (atom, blind) not in memo:
                memo[atom, blind] = support(atom, p, max_genes, blind)
        return {atom: memo[atom, blind] for atom in iter_atoms(circuit)}

    results: list[dict[str, Any]] = []
    controls: list[dict[str, Any]] = []
    evidence: dict[str, dict[Atom, Support]] = {}
    circuits: dict[str, Circuit] = {}
    for m in modules:
        sup = supports(m.circuit)
        named = any(s.named for s in sup.values())
        group = scope_of(m, lineage, config.broad_taxa, set(pathways), named, extra)
        call = verdict(m.circuit, lambda a: sup[a].tier)
        record: dict[str, Any] = {"module": m.stem, "title": m.title, "group": group, "taxa": m.taxa,
                                  "verdict": call}
        if group == "CONTROL":
            controls.append({**record, "steps": len(sup)})
            continue
        evidence[m.stem] = sup
        circuits[m.stem] = m.circuit
        blind_sup = supports(m.circuit, blind=True)
        record["blind_verdict"] = verdict(m.circuit, lambda a: blind_sup[a].tier)
        if m.pruned is not None:
            pruned_sup = supports(m.pruned)
            record["taxon_aware_verdict"] = verdict(m.pruned, lambda a: pruned_sup[a].tier)
            record["dropped_for_taxon"] = m.dropped
            if VERDICTS.index(record["taxon_aware_verdict"]) > VERDICTS.index(call):
                # A route declared for another organism was holding the module up: say what fails without it.
                worse = VERDICTS[VERDICTS.index(record["taxon_aware_verdict"]) - 1]
                record["taxon_aware_gaps"] = list(describe_gaps(m.pruned, pruned_sup, ACCEPTED[worse], p))
        record["steps"] = len(sup)
        record["required_steps"] = len(required_atoms(m.circuit))
        record["named_steps"] = sum(bool(s.named) for s in sup.values())
        record["step_tiers"] = dict(sorted(Counter(s.tier for s in sup.values()).items()))
        record["pathways"] = pathways.get(m.stem, [])
        record["process_support"] = process_support(m, p)
        stale = sorted({a for s in sup.values() for a in s.stale_named})
        if stale:
            record["accessions_not_in_proteome"] = stale
        if call != "SATISFIED":
            # Report what fails one level stricter than the verdict reached, i.e. why it is not better.
            level = VERDICTS[VERDICTS.index(call) - 1]
            record["gaps_at"] = level
            record["gaps"] = list(describe_gaps(m.circuit, sup, ACCEPTED[level], p))
        if m.stem in readings:
            record["cause"] = readings[m.stem]["cause"]
            if call == "UNSATISFIED" and record["cause"] != "PROCESS_ABSENT":
                record["verdict_if_fixed"] = repaired_verdict(m.circuit, sup, readings[m.stem])
        results.append(record)

    main = json.loads((config.organism_cache / f"{config.components[0].proteome}.json").read_text())
    return Run({
        "proteome": {
            "code": config.code, "organism": config.label, "taxon": config.taxon,
            "components": [c.uniprot_query for c in config.components],
            "type": main["proteomeType"], "modified": main["modified"],
            "entries": len(p.members), "genes": p.n_genes, "organelle_encoded": organelle_counts(config),
            "busco": main["proteomeCompletenessReport"]["buscoReport"]["score"],
            "panther_release": PANTHER_RELEASE,
            "panther_genes_renamed": p.panther_renamed, "panther_genes_unplaced": p.panther_unplaced,
            "orthologs": config.orthologs, "max_function_genes": max_genes,
        },
        "modules": results,
        "controls": controls,
    }, p, evidence, circuits)
