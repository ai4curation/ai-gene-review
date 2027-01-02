"""Download one organism's bulk files and index its proteome."""

from __future__ import annotations

import csv
import gzip
import io
import json
import re
import tarfile
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from functools import cached_property
from functools import partial
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional

from ai_gene_review import uniprot_http
from ai_gene_review.etl.panther_families import PANTHER_RELEASE, fetch_sequence_classification
from ai_gene_review.proteome_check.config import Config

UNIPROT = "https://rest.uniprot.org"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch"
GO_OBO = "https://current.geneontology.org/ontology/go-basic.obo"
ORTHOLOG_BASE = "https://data.pantherdb.org/ftp/ortholog"
FIELDS = "accession,reviewed,gene_names,xref_panther,xref_interpro,xref_pfam,xref_ncbifam"
USER_AGENT = "ai-gene-review/proteome-check"
QUICKGO_LIMIT = 2_000_000
#: Molecular functions specific enough for a GOA annotation alone to identify a step's carrier.
CARRIER_ROOTS = {"GO:0003824", "GO:0005215"}  # catalytic activity, transporter activity
EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}


# --------------------------------------------------------------------------- #
# Sources
# --------------------------------------------------------------------------- #
def stream_url(query: str, **params: str) -> str:
    """UniProtKB stream URL for ``query``."""
    return f"{UNIPROT}/uniprotkb/stream?" + urllib.parse.urlencode({"query": query, **params})


def download(dest: Path, url: str, accept: Optional[str] = None) -> Path:
    """Save ``url`` at ``dest`` unless it is already there. An interrupted download leaves no file."""
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        headers = {"User-Agent": USER_AGENT} | ({"Accept": accept} if accept else {})
        body, _ = uniprot_http.urlopen_read(urllib.request.Request(url, headers=headers), timeout=600)
        part = dest.with_name(dest.name + ".part")
        part.write_bytes(body)
        part.rename(dest)
    return dest


def gaf_path(config: Config) -> Path:
    """Where the organism's annotations are cached."""
    return config.organism_cache / ("goa.gaf.gz" if config.gaf_url else "quickgo.gaf")


def fetch_annotations(config: Config) -> Path:
    """The organism's GOA file, or every QuickGO annotation of its taxon."""
    if config.gaf_url:
        return download(gaf_path(config), config.gaf_url)
    query = urllib.parse.urlencode({"taxonId": config.taxon, "downloadLimit": QUICKGO_LIMIT})
    return download(gaf_path(config), f"{QUICKGO}?{query}", accept="text/gaf")


def ortholog_path(config: Config) -> Path:
    """Where the organism's rows of the PANTHER ortholog archive are cached."""
    return config.organism_cache / f"{config.orthologs}-{PANTHER_RELEASE}.tsv.gz"


def ortholog_pairs(lines: Iterable[bytes], code: str) -> Iterator[tuple[str, str]]:
    """``(other accession, accession)`` for every ortholog row of organism ``code``.

    >>> rows = [b"HUMAN|HGNC=1|UniProtKB=P1\\tARATH|TAIR=x|UniProtKB=Q1\\tLDO\\tEukaryota\\tPTHR1\\n",
    ...         b"ARATH|TAIR=x|UniProtKB=Q1\\tYEAST|SGD=y|UniProtKB=P2\\tO\\tEukaryota\\tPTHR1\\n",
    ...         b"HUMAN|HGNC=1|UniProtKB=P1\\tYEAST|SGD=y|UniProtKB=P2\\tLDO\\tOpisthokonts\\tPTHR1\\n",
    ...         b"ARATH|TAIR=x|UniProtKB=Q1\\tECOLI|Gene=z|UniProtKB=P3\\tX\\t\\tPTHR1\\n"]
    >>> list(ortholog_pairs(rows, "ARATH"))
    [('P1', 'Q1'), ('P2', 'Q1')]
    """
    tag = f"{code}|"
    token = tag.encode()
    for raw in lines:
        if token not in raw:
            continue
        left, right, kind = raw.decode().split("\t")[:3]
        if kind not in ("LDO", "O"):
            continue
        if left.startswith(tag):
            left, right = right, left
        if right.startswith(tag):
            yield left.rpartition("UniProtKB=")[2], right.rpartition("UniProtKB=")[2]


def fetch_orthologs(config: Config) -> Path:
    """Stream the PANTHER ortholog archive once and keep this organism's pairs.

    ``AllOrthologs`` is about 1 GB compressed, so the archive itself is never stored.
    """
    dest = ortholog_path(config)
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        url = f"{ORTHOLOG_BASE}/{PANTHER_RELEASE}/{config.orthologs}.tar.gz"
        part = dest.with_name(dest.name + ".part")
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=600) as response:
            write_ortholog_pairs(response, config.code, part)
        part.rename(dest)
    return dest


def write_ortholog_pairs(archive: Any, code: str, dest: Path) -> None:
    """Filter a gzipped ortholog tar stream to ``dest``."""
    with tarfile.open(fileobj=archive, mode="r|gz") as tar, gzip.open(dest, "wt", compresslevel=3) as out:
        for member in tar:
            handle = tar.extractfile(member)
            if handle is not None:
                out.writelines(f"{other}\t{own}\n" for other, own in ortholog_pairs(handle, code))


def organelle_counts(config: Config) -> dict[str, int]:
    """Proteins encoded by each organelle the configuration expects, counted in UniProt and cached."""
    path = config.organism_cache / "organelles.json"
    if not path.exists():
        whole = " OR ".join(f"({c.uniprot_query})" for c in config.components)
        counts = {}
        for organelle in config.expected_organelles:
            query = urllib.parse.urlencode({"query": f"({whole}) AND organelle:{organelle}", "size": 1, "format": "list"})
            _, headers = uniprot_http.urlopen_read(f"{UNIPROT}/uniprotkb/search?{query}")
            counts[organelle] = int(headers["X-Total-Results"])
        path.write_text(json.dumps(counts))
    return json.loads(path.read_text())


def fetch_sources(config: Config) -> None:
    """Download every bulk source not already cached."""
    own = config.organism_cache
    jobs: list[Callable[[], Any]] = [
        lambda: download(config.cache / "go-basic.obo", GO_OBO),
        lambda: download(own / "lineage.json", f"{UNIPROT}/taxonomy/{config.taxon}.json"),
        lambda: fetch_annotations(config),
        lambda: fetch_orthologs(config),
        lambda: organelle_counts(config),
    ]
    for c in config.components:
        table = stream_url(c.uniprot_query, format="tsv", fields=FIELDS)
        jobs.append(partial(download, own / f"{c.stem}.tsv", table))
        jobs.append(partial(download, own / f"{c.proteome}.json", f"{UNIPROT}/proteomes/{c.proteome}.json"))
    if config.panther_slug:
        jobs.append(lambda: fetch_sequence_classification(config.panther_slug or "", own))
    own.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        for job in [pool.submit(j) for j in jobs]:
            job.result()


# --------------------------------------------------------------------------- #
# Gene Ontology
# --------------------------------------------------------------------------- #
@dataclass
class GoGraph:
    """Names, parents and merged ids of the Gene Ontology."""

    names: dict[str, str]
    isa: dict[str, set[str]]
    part: dict[str, set[str]]
    alt: dict[str, str]
    _memo: dict[tuple[str, bool], frozenset[str]] = field(default_factory=dict)

    def primary(self, term: str) -> str:
        """The current id of a merged term."""
        return self.alt.get(term, term)

    def ancestors(self, term: str, with_part_of: bool = False) -> frozenset[str]:
        """Reflexive ``is_a`` (optionally also ``part_of``) ancestors of ``term``."""
        key = (self.primary(term), with_part_of)
        if key not in self._memo:
            self._memo[key] = frozenset(closure(key[0], lambda t: self.isa.get(t, set()) | (
                self.part.get(t, set()) if with_part_of else set())))
        return self._memo[key]


def parse_go(lines: Iterable[str]) -> GoGraph:
    """Read the parts of an OBO file this check uses.

    >>> text = '''[Term]
    ... id: GO:2
    ... name: child
    ... alt_id: GO:9
    ... is_a: GO:1 ! parent
    ... relationship: part_of GO:3 ! whole'''
    >>> go = parse_go(text.splitlines())
    >>> go.names, sorted(go.ancestors("GO:9")), sorted(go.ancestors("GO:2", with_part_of=True))
    ({'GO:2': 'child'}, ['GO:1', 'GO:2'], ['GO:1', 'GO:2', 'GO:3'])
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
    return GoGraph(names, dict(isa), dict(part), alt)


def closure(term: str, parents: Callable[[str], Iterable[str]]) -> set[str]:
    """Reflexive ancestors of ``term``.

    >>> up = {"c": ["b"], "b": ["a"]}
    >>> sorted(closure("c", lambda t: up.get(t, [])))
    ['a', 'b', 'c']
    """
    seen, stack = {term}, [term]
    while stack:
        for parent in parents(stack.pop()):
            if parent not in seen:
                seen.add(parent)
                stack.append(parent)
    return seen


# --------------------------------------------------------------------------- #
# Proteome
# --------------------------------------------------------------------------- #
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

    taxon: str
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
    go: GoGraph
    panther_renamed: int = 0   #: PANTHER genes found again under a new accession
    panther_unplaced: int = 0  #: PANTHER genes with no current entry
    exemplars: dict[str, Exemplar] = field(default_factory=dict)

    @cached_property
    def n_genes(self) -> int:
        """Distinct genes in the proteome."""
        return len({self.locus[a] for a in self.members})

    @cached_property
    def carrier_terms(self) -> set[str]:
        """Terms under :data:`CARRIER_ROOTS`."""
        return {t for t in self.go.names if CARRIER_ROOTS & self.go.ancestors(t)}

    def genes(self, accessions: Iterable[str]) -> list[str]:
        """Sorted distinct gene labels for ``accessions`` (symbol/locus)."""
        return sorted({self.label(a) for a in accessions})

    def label(self, acc: str) -> str:
        """Readable gene label for one accession."""
        symbol, locus = self.symbol.get(acc, ""), self.locus.get(acc, acc)
        return f"{symbol} ({locus})" if symbol and symbol.upper() != locus.upper() else locus


def read_annotations(path: Path, members: set[str], go: GoGraph) -> dict[str, dict[str, dict[str, set[str]]]]:
    """Positive function (``F``) and process (``P``) annotations of ``members``, with ancestors.

    A ``NOT`` on a term also excludes the protein from that term's descendants.
    """
    positive: dict[str, dict[str, dict[str, set[str]]]] = {
        aspect: {"any": defaultdict(set), "exp": defaultdict(set)} for aspect in "FP"}
    negated: set[tuple[str, str]] = set()
    rows: list[tuple[str, str, str, str]] = []
    opener: Callable[..., Any] = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as fh:
        for line in fh:
            if line.startswith("!"):
                continue
            cols = line.rstrip("\n").split("\t")
            acc, qualifier, term, evidence, aspect = cols[1], cols[3], cols[4], cols[6], cols[8]
            if aspect not in positive or acc not in members or evidence == "ND":
                continue
            if qualifier.startswith("NOT"):
                negated.add((acc, go.primary(term)))
            else:
                rows.append((acc, go.primary(term), evidence, aspect))
    for acc, term, evidence, aspect in rows:
        up = go.ancestors(term, aspect == "P")
        if any((acc, t) in negated for t in up):
            continue
        for t in up:
            positive[aspect]["any"][t].add(acc)
            if evidence in EXPERIMENTAL:
                positive[aspect]["exp"][t].add(acc)
    return positive


class GeneNames:
    """Finds the current entries of a gene that PANTHER knows by a retired accession.

    PANTHER keeps the accessions of its release for years while UniProt merges and
    replaces entries, so a tenth of a proteome can lose its families and orthologs.
    The gene id finds the current entries; any other name does so only when a single
    gene carries it.

    >>> names = GeneNames(Config(Path("."), "ARATH", "3702", "", (), locus_pattern=r"AT[A-Z0-9]G\\d{5}"))
    >>> names.add("A1", "RID2 At5g57280"); names.add("A2", "At5g57280"); names.add("B1", "DUP At1g00010")
    >>> names.add("C1", "DUP At1g00020")
    >>> sorted(names.find("At5g57280")), sorted(names.find("rid2")), names.find("DUP"), names.find("")
    (['A1', 'A2'], ['A1', 'A2'], set(), set())
    """

    def __init__(self, config: Config) -> None:
        self.config = config
        self.entries: dict[str, set[str]] = defaultdict(set)
        self.genes: dict[str, set[str]] = defaultdict(set)

    def add(self, accession: str, gene_names: str) -> None:
        """Register one proteome entry."""
        gene, _ = self.config.locus(gene_names, accession)
        self.entries[gene].add(accession)
        for name in gene_names.replace(";", " ").split():
            self.genes[name.upper()].add(gene)

    def find(self, gene_names: str) -> set[str]:
        """Entries of the one gene these names identify, or none."""
        gene, _ = self.config.locus(gene_names, "")
        if gene in self.entries:
            return self.entries[gene]
        for name in gene_names.split():
            if len(found := self.genes.get(name.upper(), set())) == 1:
                return self.entries[next(iter(found))]
        return set()


def load_proteome(config: Config) -> Proteome:
    """Build every index from the cached bulk files."""
    members: set[str] = set()
    reviewed: set[str] = set()
    organellar: set[str] = set()
    locus: dict[str, str] = {}
    symbol: dict[str, str] = {}
    families: dict[str, set[str]] = defaultdict(set)
    domains: dict[str, set[str]] = defaultdict(set)
    names = GeneNames(config)
    for component in config.components:
        with open(config.organism_cache / f"{component.stem}.tsv") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                acc = row["Entry"]
                members.add(acc)
                if component.organellar:
                    organellar.add(acc)
                if row["Reviewed"] == "reviewed":
                    reviewed.add(acc)
                locus[acc], symbol[acc] = config.locus(row["Gene Names"], acc)
                names.add(acc, row["Gene Names"])
                for column in ("PANTHER", "InterPro", "Pfam", "NCBIfam"):
                    for xref in filter(None, row[column].split(";")):
                        families[xref].add(acc)
                domains[acc] = set(filter(None, row["InterPro"].split(";")))
    renamed: dict[str, set[str]] = {}
    unplaced: set[str] = set()
    if config.panther_slug:
        # PANTHER's own classification, which can differ from UniProt's cross-reference.
        with open(config.organism_cache / f"PTHR{PANTHER_RELEASE}_{config.panther_slug}") as fh:
            for line in fh:
                cols = line.rstrip("\n").split("\t")
                if len(cols) < 4 or not cols[3].startswith("PTHR"):
                    continue
                acc = cols[0].rpartition("UniProtKB=")[2]
                current = {acc}
                if acc not in members:
                    current = names.find(f"{cols[2]} {cols[0].split('|')[1].partition('=')[2]}")
                    if not current:
                        unplaced.add(acc)
                        continue
                    renamed[acc] = current
                families[cols[3]] |= current
                families[cols[3].split(":")[0]] |= current
    with open(config.cache / "go-basic.obo") as fh:
        go = parse_go(fh)
    positive = read_annotations(gaf_path(config), members, go)
    orthologs: dict[str, set[str]] = defaultdict(set)
    with gzip.open(ortholog_path(config), "rt") as fh:
        for line in fh:
            other, own = line.rstrip("\n").split("\t")
            orthologs[other] |= {own} if own in members else renamed.get(own, set())
    return Proteome(config.taxon, members, locus, symbol, reviewed, organellar, dict(families), dict(domains),
                    dict(positive["F"]["any"]), dict(positive["F"]["exp"]),
                    dict(positive["P"]["any"]), dict(positive["P"]["exp"]),
                    {a: b for a, b in orthologs.items() if b}, go, len(renamed), len(unplaced))


def load_exemplars(accessions: Iterable[str], config: Config) -> dict[str, Exemplar]:
    """Organism and PANTHER cross-references of the accessions modules name (cached for all organisms)."""
    path = config.cache / "exemplars.json"
    known: dict[str, Any] = json.loads(path.read_text()) if path.exists() else {}
    wanted = sorted({b for a in accessions if ACCESSION_RE.fullmatch(b := bare(a))} - set(known))

    def batch(accs: list[str]) -> dict[str, Any]:
        query = urllib.parse.urlencode({"accessions": ",".join(accs), "format": "tsv", "size": 500,
                                        "fields": "accession,organism_id,xref_panther"})
        body, _ = uniprot_http.urlopen_read(f"{UNIPROT}/uniprotkb/accessions?{query}")
        found = {r["Entry"]: {"taxon": r["Organism (ID)"], "panther": [x for x in r["PANTHER"].split(";") if x]}
                 for r in csv.DictReader(io.StringIO(body.decode()), delimiter="\t")}
        # An accession UniProt no longer serves is recorded, so that it is not asked for again.
        return {a: found.get(a, {"taxon": "", "panther": []}) for a in accs}

    if wanted:
        with ThreadPoolExecutor(4) as pool:
            for part in pool.map(batch, [wanted[i:i + 100] for i in range(0, len(wanted), 100)]):
                known.update(part)
        path.write_text(json.dumps(known))
    return {a: Exemplar(v["taxon"], tuple(v["panther"])) for a, v in known.items()}
