#!/usr/bin/env python
"""Evaluate modules against the whole *Arabidopsis thaliana* reference proteome.

Each module is compiled to its boolean circuit by :mod:`ai_gene_review.module_logic`
and evaluated with a proteome oracle built from release-pinned bulk files. A step
(:class:`~ai_gene_review.module_logic.Atom`) can be supported five ways:

``NAMED``
    the module names an Arabidopsis accession that is in the proteome;
``FAMILY``
    a protein in the proteome matches the step's own family selector (PANTHER,
    InterPro, Pfam or NCBIfam) and carries any InterPro domain the step requires;
``ORTHOLOG``
    PANTHER's gene tree places an Arabidopsis protein as an ortholog (LDO or O) of
    an exemplar the module names;
``SUBFAMILY``
    used only for an exemplar with no ortholog row: an Arabidopsis protein shares its
    PANTHER subfamily. This reaches exemplars outside PANTHER's twelve reference
    genomes and bacterial ones, whose plastid counterparts PANTHER calls xenologs;
``FUNCTION``
    GOA annotates some Arabidopsis protein to the step's molecular function or an
    ``is_a`` descendant, whether or not the module's selectors reach that protein.
    This counts only for a catalytic or transporter activity carried by at most
    ``--max-function-genes`` genes. Regulator, adaptor and binding terms do not identify
    a carrier: "cysteine-type endopeptidase inhibitor activity" would let any cystatin
    stand in for securin.

All but the last are *sequence* evidence. A step is **concordant** when a sequence
carrier is itself annotated to the step's function (a named accession counts as
concordant: the curator asserted it). The module is evaluated at rising permissiveness
and gets the first verdict that holds:

``SATISFIED``             every required step is concordant, or has sequence evidence and
                          states no function to check;
``SATISFIED_UNCONFIRMED`` needs a sequence carrier that GOA does not annotate to the
                          step's function (an annotation gap or a paralog match);
``SATISFIED_BY_FUNCTION`` needs a step reached only through GOA (the module's selectors
                          miss the Arabidopsis carrier);
``UNEVALUABLE``           fails only on steps with no usable selector (no family, no exemplar
                          PANTHER has placed, and only a generic function such as
                          "electron transfer activity");
``UNSATISFIED``           some required step has no support of any kind.

Taxon context: the engine ignores ``context.taxa`` on nested nodes, so a second,
*taxon-aware* verdict drops variants and optional-izes parts whose declared taxa all lie
outside the Arabidopsis lineage.

The scope of the run and the reading of each non-satisfied module are curated in
``scope.yaml`` and ``adjudications.yaml`` beside this script. Everything else is computed.

Usage, from the repository root (about a minute; downloads once into ``.cache/``)::

    uv run python projects/PATHWAY_SATISFIABILITY/arath_proteome/proteome_check.py
"""

from __future__ import annotations

import argparse
import csv
import gzip
import io
import json
import os
import re
import tarfile
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from functools import cached_property, partial
from multiprocessing import Pool
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional

import yaml

from ai_gene_review.etl.panther_families import PANTHER_RELEASE, seq_base
from ai_gene_review.module_logic import (
    Atom,
    Circuit,
    compile_module_file,
    core_atoms,
    gap_report,
    is_satisfied,
    iter_atoms,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MODULES = ROOT / "modules"
CACHE = ROOT / ".cache" / "arath_proteome"
PATHWAY_MAP = ROOT / "projects" / "ARATH" / "ARATH-pathway-map.yaml"

TAXON = "3702"
MNEMONIC = "ARATH"
#: The Col-0 reference proteome that GOA and PANTHER are keyed to. UniProt lists only its
#: five nuclear chromosomes; the 194 chloroplast and mitochondrial proteins are components of
#: the newer Col-0 assembly, so the whole proteome is the first plus the organelles of the second.
UPID = "UP000006548"
ORGANELLE_UPID = "UP001984100"
#: Lineage nodes too broad to make a module plant-scoped.
BROAD_TAXA = {"131567", "2759"}

UNIPROT = "https://rest.uniprot.org"
_FIELDS = "accession,reviewed,gene_names,xref_panther,xref_interpro,xref_pfam,xref_ncbifam"


def _stream_url(query: str) -> str:
    """UniProtKB stream URL for the TSV columns this script reads."""
    return f"{UNIPROT}/uniprotkb/stream?" + urllib.parse.urlencode(
        {"query": query, "format": "tsv", "fields": _FIELDS})


SOURCES = {
    f"{UPID}.tsv": _stream_url(f"proteome:{UPID}"),
    f"{ORGANELLE_UPID}-organelles.tsv": _stream_url(
        f"proteome:{ORGANELLE_UPID} AND (organelle:chloroplast OR organelle:plastid OR organelle:mitochondrion)"),
    f"{UPID}.json": f"{UNIPROT}/proteomes/{UPID}.json",
    f"lineage_{TAXON}.json": f"{UNIPROT}/taxonomy/{TAXON}.json",
    "goa_arabidopsis.gaf.gz": "https://ftp.ebi.ac.uk/pub/databases/GO/goa/ARABIDOPSIS/goa_arabidopsis.gaf.gz",
    "go-basic.obo": "https://current.geneontology.org/ontology/go-basic.obo",
    f"RefGenomeOrthologs-{PANTHER_RELEASE}.tar.gz":
        f"https://data.pantherdb.org/ftp/ortholog/{PANTHER_RELEASE}/RefGenomeOrthologs.tar.gz",
    f"PTHR{PANTHER_RELEASE}_arabidopsis": f"{seq_base()}/PTHR{PANTHER_RELEASE}_arabidopsis",
}
#: Molecular functions specific enough for a GOA annotation alone to identify a step's carrier.
CARRIER_ROOTS = {"GO:0003824", "GO:0005215"}  # catalytic activity, transporter activity
EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}
VERDICTS = ("SATISFIED", "SATISFIED_UNCONFIRMED", "SATISFIED_BY_FUNCTION", "UNEVALUABLE", "UNSATISFIED")


# --------------------------------------------------------------------------- #
# Sources
# --------------------------------------------------------------------------- #
def _get(url: str, attempts: int = 4) -> bytes:
    """GET a URL, retrying transient network failures."""
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                return r.read()
        except (TimeoutError, OSError) as e:
            client_error = isinstance(e, urllib.error.HTTPError) and e.code < 500
            if client_error or attempt == attempts - 1:
                raise
            time.sleep(2 ** (attempt + 1))
    raise AssertionError("unreachable")


def fetch_sources(cache: Path = CACHE) -> None:
    """Download every bulk source not already cached."""
    cache.mkdir(parents=True, exist_ok=True)

    def one(item: tuple[str, str]) -> None:
        name, url = item
        dest = cache / name
        if not dest.exists():
            partial_file = dest.with_name(dest.name + ".part")
            partial_file.write_bytes(_get(url))
            partial_file.rename(dest)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, SOURCES.items()))


def parse_go(lines: Iterable[str]) -> tuple[dict[str, str], dict[str, set[str]], dict[str, set[str]], dict[str, str]]:
    """Return names, ``is_a`` parents, ``part_of`` parents and alt-id map from OBO text.

    >>> text = '''[Term]
    ... id: GO:2
    ... name: child
    ... alt_id: GO:9
    ... is_a: GO:1 ! parent
    ... relationship: part_of GO:3 ! whole'''
    >>> names, isa, part, alt = parse_go(text.splitlines())
    >>> names, isa["GO:2"], part["GO:2"], alt
    ({'GO:2': 'child'}, {'GO:1'}, {'GO:3'}, {'GO:9': 'GO:2'})
    """
    names: dict[str, str] = {}
    isa: dict[str, set[str]] = defaultdict(set)
    part: dict[str, set[str]] = defaultdict(set)
    alt: dict[str, str] = {}
    term: Optional[str] = None
    for raw in lines:
        line = raw.rstrip("\n")
        if line.startswith("["):
            term = None
        elif line.startswith("id: GO:"):
            term = line[4:].strip()
        elif term is None:
            continue
        elif line.startswith("name: "):
            names[term] = line[6:]
        elif line.startswith("alt_id: "):
            alt[line[8:].strip()] = term
        elif line.startswith("is_a: "):
            isa[term].add(line[6:].split(" ")[0])
        elif line.startswith("relationship: part_of "):
            part[term].add(line.split(" ")[2])
    return names, isa, part, alt


def closure(term: str, parents: Callable[[str], Iterable[str]]) -> set[str]:
    """Reflexive ancestors of ``term``.

    >>> sorted(closure("c", {"c": ["b"], "b": ["a"]}.get and (lambda t: {"c": ["b"], "b": ["a"]}.get(t, []))))
    ['a', 'b', 'c']
    """
    seen, stack = {term}, [term]
    while stack:
        for parent in parents(stack.pop()):
            if parent not in seen:
                seen.add(parent)
                stack.append(parent)
    return seen


#: UniProt's published accession pattern.
ACCESSION_RE = re.compile(r"[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2}")


def bare(accession: str) -> str:
    """Drop an isoform or chain suffix from an accession.

    >>> bare("P19544-1"), bare("P01019:PRO_0000032458"), bare("Q9XI05")
    ('P19544', 'P01019', 'Q9XI05')
    """
    return re.split(r"[-:]", accession, maxsplit=1)[0]


@dataclass
class Exemplar:
    """Organism and PANTHER placement of a protein a module names."""

    taxon: str
    panther: tuple[str, ...]


@dataclass
class Proteome:
    """Bulk-file indices for one proteome, keyed by bare UniProt accession."""

    members: set[str]
    locus: dict[str, str]
    symbol: dict[str, str]
    reviewed: set[str]
    organellar: set[str]
    families: dict[str, set[str]]
    domains: dict[str, set[str]]
    functions: dict[str, set[str]]
    functions_exp: dict[str, set[str]]
    processes: dict[str, set[str]]
    processes_exp: dict[str, set[str]]
    orthologs: dict[str, set[str]]
    exemplars: dict[str, Exemplar] = field(default_factory=dict)
    go_names: dict[str, str] = field(default_factory=dict)
    alt_ids: dict[str, str] = field(default_factory=dict)
    carrier_terms: set[str] = field(default_factory=set)  #: terms under :data:`CARRIER_ROOTS`

    @cached_property
    def n_genes(self) -> int:
        """Distinct loci in the proteome."""
        return len({self.locus[a] for a in self.members})

    def genes(self, accessions: Iterable[str]) -> list[str]:
        """Sorted distinct gene labels for ``accessions`` (symbol/locus)."""
        return sorted({self.label(a) for a in accessions})

    def label(self, acc: str) -> str:
        """Readable gene label for one accession."""
        symbol, locus = self.symbol.get(acc, ""), self.locus.get(acc, acc)
        return f"{symbol} ({locus})" if symbol and symbol.upper() != locus else locus


def agi_locus(gene_names: str, accession: str) -> tuple[str, str]:
    """Return ``(locus, primary symbol)`` from UniProt's gene-names column.

    >>> agi_locus("PIAL1 EMB3001 At1g08910 F7G19.21", "A0A0A7EPL0")
    ('AT1G08910', 'PIAL1')
    >>> agi_locus("rbcL AtCg00490", "O03042")
    ('ATCG00490', 'rbcL')
    >>> agi_locus("", "X1")
    ('X1', '')
    """
    names = gene_names.replace(";", " ").split()
    loci = [n.upper() for n in names if len(n) == 9 and n[:2].upper() == "AT" and n[3:4].upper() == "G"
            and n[4:].isdigit()]
    return (loci[0] if loci else accession), (names[0] if names else "")


def load_proteome(cache: Path = CACHE) -> Proteome:
    """Build every index from the cached bulk files."""
    members: set[str] = set()
    reviewed: set[str] = set()
    locus: dict[str, str] = {}
    symbol: dict[str, str] = {}
    families: dict[str, set[str]] = defaultdict(set)
    domains: dict[str, set[str]] = defaultdict(set)
    organellar: set[str] = set()
    for name in (f"{UPID}.tsv", f"{ORGANELLE_UPID}-organelles.tsv"):
        with open(cache / name) as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                acc = row["Entry"]
                members.add(acc)
                if name != f"{UPID}.tsv":
                    organellar.add(acc)
                if row["Reviewed"] == "reviewed":
                    reviewed.add(acc)
                locus[acc], symbol[acc] = agi_locus(row["Gene Names"], acc)
                for column in ("PANTHER", "InterPro", "Pfam", "NCBIfam"):
                    for xref in filter(None, row[column].split(";")):
                        families[xref].add(acc)
                domains[acc] = set(filter(None, row["InterPro"].split(";")))
    # PANTHER's own classification, which can differ from UniProt's cross-reference.
    with open(cache / f"PTHR{PANTHER_RELEASE}_arabidopsis") as fh:
        for line in fh:
            cols = line.rstrip("\n").split("\t")
            acc = cols[0].rpartition("UniProtKB=")[2]
            if len(cols) > 3 and acc in members and cols[3].startswith("PTHR"):
                families[cols[3]].add(acc)
                families[cols[3].split(":")[0]].add(acc)

    with open(cache / "go-basic.obo") as fh:
        names, isa, part, alt = parse_go(fh)
    memo: dict[tuple[str, bool], set[str]] = {}

    def ancestors(term: str, with_part_of: bool) -> set[str]:
        key = (alt.get(term, term), with_part_of)
        if key not in memo:
            memo[key] = closure(key[0], (lambda t: isa.get(t, set()) | part.get(t, set())) if with_part_of
                                else (lambda t: isa.get(t, set())))
        return memo[key]

    positive: dict[str, dict[str, dict[str, set[str]]]] = {
        "F": {"any": defaultdict(set), "exp": defaultdict(set)},
        "P": {"any": defaultdict(set), "exp": defaultdict(set)},
    }
    negated: set[tuple[str, str]] = set()
    rows: list[tuple[str, str, str, str]] = []
    with gzip.open(cache / "goa_arabidopsis.gaf.gz", "rt") as fh:
        for line in fh:
            if line.startswith("!"):
                continue
            cols = line.rstrip("\n").split("\t")
            acc, qualifier, term, evidence, aspect = cols[1], cols[3], cols[4], cols[6], cols[8]
            if aspect not in positive or acc not in members or evidence == "ND":
                continue
            if qualifier.startswith("NOT"):
                negated.add((acc, alt.get(term, term)))
            else:
                rows.append((acc, alt.get(term, term), evidence, aspect))
    for acc, term, evidence, aspect in rows:
        up = ancestors(term, aspect == "P")
        # A NOT on an ancestor excludes the descendants, so drop the row entirely.
        if any((acc, t) in negated for t in up):
            continue
        for t in up:
            positive[aspect]["any"][t].add(acc)
            if evidence in EXPERIMENTAL:
                positive[aspect]["exp"][t].add(acc)

    orthologs: dict[str, set[str]] = defaultdict(set)
    with tarfile.open(cache / f"RefGenomeOrthologs-{PANTHER_RELEASE}.tar.gz") as tar:
        handle = tar.extractfile(tar.getmembers()[0])
        assert handle is not None
        for raw in handle:
            if b"ARATH|" not in raw:
                continue
            left, right, kind = raw.decode().split("\t")[:3]
            if kind not in ("LDO", "O"):
                continue
            a, b = left.rpartition("UniProtKB=")[2], right.rpartition("UniProtKB=")[2]
            if left.startswith("ARATH|"):
                left, right, a, b = right, left, b, a
            if b in members:
                orthologs[a].add(b)
    return Proteome(members, locus, symbol, reviewed, organellar, dict(families), dict(domains),
                    dict(positive["F"]["any"]), dict(positive["F"]["exp"]),
                    dict(positive["P"]["any"]), dict(positive["P"]["exp"]),
                    dict(orthologs), go_names=names, alt_ids=alt,
                    carrier_terms={t for t in names if CARRIER_ROOTS & ancestors(t, False)})


def load_exemplars(accessions: Iterable[str], cache: Path = CACHE) -> dict[str, Exemplar]:
    """Organism and PANTHER cross-references of the accessions modules name (cached)."""
    path = cache / "exemplars.json"
    known: dict[str, Any] = json.loads(path.read_text()) if path.exists() else {}
    wanted = sorted({b for a in accessions if ACCESSION_RE.fullmatch(b := bare(a))} - set(known))

    def batch(accs: list[str]) -> dict[str, Any]:
        query = urllib.parse.urlencode({"accessions": ",".join(accs), "format": "tsv", "size": 500,
                                        "fields": "accession,organism_id,xref_panther"})
        text = _get(f"{UNIPROT}/uniprotkb/accessions?{query}").decode()
        found = {r["Entry"]: {"taxon": r["Organism (ID)"], "panther": [x for x in r["PANTHER"].split(";") if x]}
                 for r in csv.DictReader(io.StringIO(text), delimiter="\t")}
        # An accession UniProt no longer serves is recorded, so that it is not asked for again.
        return {a: found.get(a, {"taxon": "", "panther": []}) for a in accs}

    if wanted:
        with ThreadPoolExecutor(4) as pool:
            for part in pool.map(batch, [wanted[i:i + 100] for i in range(0, len(wanted), 100)]):
                known.update(part)
        path.write_text(json.dumps(known))
    return {a: Exemplar(v["taxon"], tuple(v["panther"])) for a, v in known.items()}


# --------------------------------------------------------------------------- #
# Step oracle
# --------------------------------------------------------------------------- #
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
    stale_named: tuple[str, ...] = ()            #: Arabidopsis accessions absent from the proteome
    parent_family: frozenset[str] = frozenset()  #: carriers of the PTHR family when its subfamily has none
    concordant: frozenset[str] = frozenset()     #: sequence carriers annotated to the function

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

    ``blind`` ignores Arabidopsis accessions the module names, so only its family,
    foreign-exemplar and function selectors count.
    """
    uniprots = tuple(dict.fromkeys(bare(a) for a in atom.uniprots))
    named = frozenset(a for a in uniprots if a in p.members)
    stale = tuple(a for a in uniprots
                  if a not in p.members and a in p.exemplars and p.exemplars[a].taxon == TAXON)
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
        if acc in p.members or exemplar is None or exemplar.taxon == TAXON:
            continue
        if acc in p.orthologs:
            ortholog |= p.orthologs[acc]
        else:
            subfamily |= {a for s in exemplar.panther if ":" in s for a in p.families.get(s, ())}
    ortholog, subfamily = with_domains(ortholog), with_domains(subfamily)

    functions = [p.alt_ids.get(f, f) for f in atom.function_ids]
    carriers = {a for f in functions for a in p.functions.get(f, ())}
    carriers_exp = {a for f in functions for a in p.functions_exp.get(f, ())}
    specific = {a for f in functions if f in p.carrier_terms for a in p.functions.get(f, ())}
    informative = len({p.locus[a] for a in specific}) <= max_genes
    # Absence means something only where a selector could have found a carrier: a family or domain,
    # an exemplar PANTHER has placed, a named Arabidopsis protein, or a carrier-identifying function.
    placed = any(a in p.exemplars and (p.exemplars[a].panther or p.exemplars[a].taxon == TAXON) for a in uniprots)
    testable_function = informative and any(f in p.carrier_terms for f in functions)
    if blind:
        named = frozenset()
    return Support(
        named=named, family=frozenset(family), ortholog=frozenset(ortholog), subfamily=frozenset(subfamily),
        function=frozenset(specific) if informative else frozenset(),
        function_exp=frozenset(carriers_exp), function_genes=len({p.locus[a] for a in carriers}),
        states_function=bool(functions),
        evaluable=bool(ids or required or placed or testable_function),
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


def load_modules(lineage: set[str], jobs: int) -> list[Module]:
    """Compile every module, plus the taxon-aware circuit where pruning changes it."""
    paths = sorted(MODULES.glob("*.yaml"))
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
                    os.symlink(path, target)
            for module, circuit in zip(affected, pool.map(partial(_compile_in, Path(tmp)),
                                                          [m.stem for m in affected])):
                module.pruned = circuit
    return modules


def scope_of(module: Module, lineage: set[str], mapped: set[str], named: bool, extra: dict[str, str]) -> str:
    """Why a module is in the plant run, or which control group it falls in."""
    taxa = set(module.taxa)
    if taxa & (lineage - BROAD_TAXA):
        return "PLANT_SCOPED"
    if taxa & BROAD_TAXA:
        return "EUKARYOTE_SCOPED"
    if module.stem in extra:
        return extra[module.stem]
    if not taxa and (named or module.stem in mapped):
        return "UNSCOPED_PLANT_EVIDENCE"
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
                step["function"] = [f"{f} {p.go_names.get(p.alt_ids.get(f, f), 'OBSOLETE_OR_UNKNOWN')}"
                                    for f in atom.function_ids]
                step["arath_genes_with_function"] = s.function_genes
            if atom.family_ids:
                step["family"] = list(atom.family_ids)
            if atom.uniprots:
                step["exemplars"] = [f"{a} [{p.exemplars[bare(a)].taxon if bare(a) in p.exemplars else '?'}]"
                                     for a in atom.uniprots]
            if s.stale_named:
                step["arath_accessions_not_in_proteome"] = list(s.stale_named)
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
        term = p.alt_ids.get(concept, concept)
        any_ |= p.processes.get(term, set())
        exp |= p.processes_exp.get(term, set())
    return {"concepts": module.concepts, "genes_any": len(p.genes(any_)), "genes_experimental": len(p.genes(exp))}


#: Adjudicated causes that a change to the module would settle, not a change to the plant.
FIXABLE = {"PLANT_ROUTE_NOT_MODELLED", "STEP_NOT_UNIVERSAL", "CARRIER_MISSED"}


def load_adjudications(path: Path = HERE / "adjudications.yaml") -> dict[str, dict]:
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


def table(result: dict[str, Any]) -> str:
    """Markdown table with one row per module of the plant run."""
    lines = ["# Verdict for every module in the plant run", "",
             "Generated by `proteome_check.py`. [README](README.md) defines the columns.", "",
             "| Module | Scope | Verdict | Without named proteins | Cause | If the module were fixed |",
             "|---|---|---|---|---|---|"]
    order = {v: i for i, v in enumerate(reversed(VERDICTS))}
    for r in sorted(result["modules"], key=lambda r: (order[r["verdict"]], r["module"])):
        blind = r["blind_verdict"] if r["blind_verdict"] != r["verdict"] else "same"
        lines.append(f"| [{r['module']}](../../../modules/{r['module']}.yaml) | {r['group']} | {r['verdict']} | {blind} "
                     f"| {r.get('cause', '')} | {r.get('verdict_if_fixed', '')} |")
    return "\n".join(lines) + "\n"


def run(jobs: int, max_genes: int) -> dict[str, Any]:
    """Evaluate every module and return the full result document."""
    fetch_sources()
    lineage_doc = json.loads((CACHE / f"lineage_{TAXON}.json").read_text())
    lineage = {str(x["taxonId"]) for x in lineage_doc["lineage"]} | {TAXON}
    with ThreadPoolExecutor(1) as pool, Pool(1) as worker:
        pending = pool.submit(worker.apply, load_proteome)
        modules = load_modules(lineage, max(1, jobs - 1))
        p = pending.result()
    p.exemplars = load_exemplars(a for m in modules for atom in iter_atoms(m.circuit) for a in atom.uniprots)

    scope_doc = yaml.safe_load((HERE / "scope.yaml").read_text())
    extra = {row["module"]: row["group"] for row in scope_doc["modules"]}
    unknown = set(extra) - {m.stem for m in modules}
    if unknown:
        raise ValueError(f"scope.yaml names unknown modules: {sorted(unknown)}")
    pathways: dict[str, list[str]] = defaultdict(list)
    for row in yaml.safe_load(PATHWAY_MAP.read_text())["pathways"]:
        for stem in row.get("modules") or []:
            pathways[stem].append(row["name"])

    readings = load_adjudications()
    memo: dict[tuple[Atom, bool], Support] = {}

    def supports(circuit: Circuit, blind: bool = False) -> dict[Atom, Support]:
        for atom in iter_atoms(circuit):
            if (atom, blind) not in memo:
                memo[atom, blind] = support(atom, p, max_genes, blind)
        return {atom: memo[atom, blind] for atom in iter_atoms(circuit)}

    results, controls = [], []
    for m in modules:
        sup = supports(m.circuit)
        named = any(s.named for s in sup.values())
        group = scope_of(m, lineage, set(pathways), named, extra)
        call = verdict(m.circuit, lambda a: sup[a].tier)
        record: dict[str, Any] = {"module": m.stem, "title": m.title, "group": group, "taxa": m.taxa,
                                  "verdict": call}
        if group == "CONTROL":
            controls.append({**record, "steps": len(sup)})
            continue
        required = required_atoms(m.circuit)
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
        record["required_steps"] = len(required)
        record["named_steps"] = sum(bool(s.named) for s in sup.values())
        record["step_tiers"] = dict(sorted(Counter(s.tier for s in sup.values()).items()))
        record["arath_pathways"] = pathways.get(m.stem, [])
        record["process_support"] = process_support(m, p)
        stale = sorted({a for s in sup.values() for a in s.stale_named})
        if stale:
            record["arath_accessions_not_in_proteome"] = stale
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

    proteome_doc = json.loads((CACHE / f"{UPID}.json").read_text())
    return {
        "proteome": {
            "id": UPID, "taxon": TAXON, "type": proteome_doc["proteomeType"], "modified": proteome_doc["modified"],
            "organelle_source": ORGANELLE_UPID, "entries": len(p.members), "genes": p.n_genes,
            "organelle_encoded": len(p.organellar),
            "busco": proteome_doc["proteomeCompletenessReport"]["buscoReport"]["score"],
            "panther_release": PANTHER_RELEASE, "max_function_genes": max_genes,
        },
        "modules": results,
        "controls": controls,
    }


def main() -> None:
    """Run the check and write ``results.yaml`` and ``module-table.md``."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1))
    parser.add_argument("--max-function-genes", type=int, default=100)
    parser.add_argument("-o", "--output", type=Path, default=HERE / "results.yaml")
    args = parser.parse_args()
    result = run(args.jobs, args.max_function_genes)
    args.output.write_text(yaml.dump(result, Dumper=yaml.CSafeDumper, sort_keys=False, width=110,
                                     allow_unicode=True))
    args.output.with_name("module-table.md").write_text(table(result))
    unread = [r["module"] for r in result["modules"]
              if r["verdict"] in ("UNSATISFIED", "UNEVALUABLE") and "cause" not in r]
    if unread:
        print("no adjudication for:", *unread)
    for group, rows in (("plant", result["modules"]), ("control", result["controls"])):
        print(group, len(rows), dict(Counter(r["verdict"] for r in rows)))


if __name__ == "__main__":
    main()
