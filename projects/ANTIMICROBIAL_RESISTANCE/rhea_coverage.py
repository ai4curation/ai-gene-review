#!/usr/bin/env python3
"""How far Rhea and GO's rhea2go/ec2go already carry CARD-cross-referenced UniProt entries into GO.

UniProt curates Rhea reactions (and EC numbers) on many entries that carry a CARD cross-reference.
GO's ``rhea2go`` and ``ec2go`` mappings then give those entries a molecular-function term
electronically. This script asks, entry by entry:

1. Does the entry have a Rhea reaction (``NO_RHEA`` otherwise)?
2. Does every Rhea reaction map to a GO term in ``rhea2go`` (``ALL_MAPPED``), some
   (``SOME_MAPPED``), or none (``NONE_MAPPED``)?
3. What do the ARO->GO mappings (``aro2go.sssom.yaml``) propose for the entry, and does any of it go
   beyond what rhea2go/ec2go give? A proposed term counts as covered when a rhea2go/ec2go term on the
   entry is the same term or an ``is_a`` descendant of it.

It also lists every Rhea reaction found on a CARD entry that has no GO term in ``rhea2go``, with the
GO term (if any) that already carries that Rhea or EC cross-reference in GO's development file
``go-edit.obo`` but has not yet reached a released ``rhea2go``.

Rhea ids are compared by their master reaction: a Rhea reaction has four ids (master, left-to-right,
right-to-left, bidirectional). They are consecutive but the master is not always a multiple of four
(``RHEA:12665`` is a master), so ids are normalised with Rhea's ``rhea-directions.tsv``.

Subcommands:

- ``fetch``: download the UniProt snapshot (``data/uniprot_card_rhea.tsv``) and Rhea equations of
  the reactions it mentions (``data/rhea_reactions_on_card.tsv``) into the project, and GO's
  ``rhea2go``, ``ec2go``, Rhea's ``rhea-directions.tsv`` and the Rhea/EC xrefs of ``go-edit.obo``
  into ``.cache/external2go``.
- ``report``: write ``data/card_rhea_coverage.tsv`` (one row per entry),
  ``data/rhea_reactions_without_go.tsv`` and ``data/rhea_coverage_summary.yaml`` (read by
  ``annotation_gain_report.py``).

Run both with ``just rhea-coverage``.
"""

from __future__ import annotations

import csv
from html import escape
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import typer
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from annotation_gain_report import load_go_mappings, propose  # noqa: E402
from aro_release import DEFAULT_CACHE, AroOntology, Release  # noqa: E402

PROJECT_DIR = Path(__file__).resolve().parent
REPO = PROJECT_DIR.parents[1]
DATA = PROJECT_DIR / "data"
EXTERNAL2GO_CACHE = REPO / ".cache" / "external2go"

UNIPROT_FIELDS = "accession,reviewed,gene_primary,organism_name,protein_name,xref_card,rhea,ec,go_id,cc_catalytic_activity"
UNIPROT_URL = (
    "https://rest.uniprot.org/uniprotkb/search?query=%28database%3Acard%29"
    f"&fields={UNIPROT_FIELDS}&format=tsv&size=500"
)
NEXT_LINK = re.compile(r'<([^>]+)>;\s*rel="next"')
RHEA2GO_URL = "https://current.geneontology.org/ontology/external2go/rhea2go"
EC2GO_URL = "https://current.geneontology.org/ontology/external2go/ec2go"
GO_EDIT_URL = "https://raw.githubusercontent.com/geneontology/go-ontology/master/src/ontology/go-edit.obo"
RHEA_REST = "https://www.rhea-db.org/rhea/"
RHEA_DIRECTIONS_URL = "https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv"

RHEA_RE = re.compile(r"RHEA:(\d+)")
EC_RE = re.compile(r"(?<![\d.])(\d+\.(?:\d+|-)\.(?:\d+|-)\.(?:n?\d+|-))(?![\d.])")
GO_RE = re.compile(r"GO:\d{7}")
ARO_RE = re.compile(r"ARO:\d+")
EXT2GO_LINE = re.compile(r"^(\S+) > GO:(.*?) ; (GO:\d{7})\s*$")
CATALYTIC = re.compile(
    r"Reaction=(.*?); Xref=Rhea:(RHEA:\d+)[^;]*;(?: EC=([\d.n-]+);)?"
)


def uniprot_reactions(catalytic_activity: str) -> dict[str, tuple[str, str]]:
    """Return Rhea id -> (equation, EC) from a UniProt CATALYTIC ACTIVITY field.

    >>> txt = "CATALYTIC ACTIVITY: Reaction=a + b = c; Xref=Rhea:RHEA:61444, ChEBI:CHEBI:1; Evidence={x};"
    >>> txt += " CATALYTIC ACTIVITY: Reaction=t = u; Xref=Rhea:RHEA:50004, ChEBI:CHEBI:2; EC=1.14.13.231;"
    >>> uniprot_reactions(txt)
    {'RHEA:61444': ('a + b = c', ''), 'RHEA:50004': ('t = u', '1.14.13.231')}
    """
    return {r: (eq, ec or "") for eq, r, ec in CATALYTIC.findall(catalytic_activity)}


def parse_rhea_directions(text: str) -> dict[str, str]:
    r"""Map every Rhea id (master and the three directional ids) to its master id.

    >>> d = parse_rhea_directions("RHEA_ID_MASTER\tRHEA_ID_LR\tRHEA_ID_RL\tRHEA_ID_BI\n12665\t12666\t12667\t12668\n")
    >>> d["RHEA:12668"], d["RHEA:12665"]
    ('RHEA:12665', 'RHEA:12665')
    """
    out: dict[str, str] = {}
    for line in text.splitlines()[1:]:
        ids = line.split("\t")
        if len(ids) == 4:
            for i in ids:
                out[f"RHEA:{i}"] = f"RHEA:{ids[0]}"
    return out


def rhea_master(rhea_id: str, directions: dict[str, str]) -> str:
    """Return the master id of a Rhea id (unknown ids are returned as they are).

    >>> rhea_master("RHEA:50005", {"RHEA:50005": "RHEA:50004"}), rhea_master("RHEA:9", {})
    ('RHEA:50004', 'RHEA:9')
    """
    return directions.get(rhea_id, rhea_id)


def parse_ecs(text: str) -> list[str]:
    """Return the distinct EC numbers in a UniProt EC field, complete or partial.

    >>> parse_ecs("2.3.1.-; 1.14.13.231; 2.7.7.n1")
    ['1.14.13.231', '2.3.1.-', '2.7.7.n1']
    """
    return sorted(set(EC_RE.findall(text)))


def is_full_ec(ec: str) -> bool:
    """True for a complete EC number (no ``-`` position).

    >>> is_full_ec("1.14.13.231"), is_full_ec("2.3.1.-")
    (True, False)
    """
    return "-" not in ec


def parse_external2go(
    text: str, directions: dict[str, str] | None = None
) -> tuple[dict[str, set[str]], dict[str, str], str]:
    """Parse a GO external2go file into (key -> GO ids, GO id -> label, header version line).

    With ``directions``, Rhea keys are normalised to their master id.

    >>> txt = "! Generated on X from the ontology 'go' with data version: 'releases/2026-07-26'\\n"
    >>> txt += "RHEA:50005 > GO:foo activity ; GO:0000001\\n"
    >>> m, labels, version = parse_external2go(txt, {"RHEA:50005": "RHEA:50004"})
    >>> m, labels["GO:0000001"], version
    ({'RHEA:50004': {'GO:0000001'}}, 'foo activity', 'releases/2026-07-26')
    """
    mapping: dict[str, set[str]] = defaultdict(set)
    labels: dict[str, str] = {}
    version = ""
    for line in text.splitlines():
        if line.startswith("!"):
            v = re.search(r"data version: '([^']+)'", line)
            if v and not version:
                version = v.group(1)
            continue
        m = EXT2GO_LINE.match(line)
        if not m:
            continue
        key, label, go_id = m.groups()
        if directions is not None:
            key = rhea_master(key, directions)
        mapping[key].add(go_id)
        labels[go_id] = label
    return dict(mapping), labels, version


def parse_go_edit_xrefs(text: str) -> list[dict]:
    """Return live GO terms in an OBO text with their RHEA and EC xrefs.

    >>> obo = "[Term]\\nid: GO:1\\nname: x activity\\nxref: EC:1.2.3.4\\nxref: RHEA:50005\\n\\n"
    >>> obo += "[Term]\\nid: GO:2\\nname: obsolete y\\nxref: RHEA:8\\nis_obsolete: true\\n"
    >>> parse_go_edit_xrefs(obo)
    [{'id': 'GO:1', 'label': 'x activity', 'rhea': ['RHEA:50005'], 'ec': ['1.2.3.4']}]
    """
    terms: list[dict] = []
    cur: dict | None = None

    def flush() -> None:
        if cur and not cur.get("obsolete") and (cur["rhea"] or cur["ec"]):
            terms.append({k: cur[k] for k in ("id", "label", "rhea", "ec")})

    for line in text.splitlines():
        if line.startswith("["):
            flush()
            cur = (
                {"id": "", "label": "", "rhea": [], "ec": [], "obsolete": False}
                if line.strip() == "[Term]"
                else None
            )
            continue
        if cur is None:
            continue
        if line.startswith("id: "):
            cur["id"] = line[4:].strip()
        elif line.startswith("name: "):
            cur["label"] = line[6:].strip()
        elif line.startswith("is_obsolete: true"):
            cur["obsolete"] = True
        elif line.startswith("xref: RHEA:"):
            cur["rhea"].append(line.split()[1])
        elif line.startswith("xref: EC:"):
            cur["ec"].append(line.split()[1][3:])
    flush()
    return terms


@dataclass
class Entry:
    """One UniProt entry with a CARD cross-reference."""

    acc: str
    reviewed: bool
    gene: str
    organism: str
    protein: str
    aros: list[str]
    rhea: list[str]
    ecs: list[str]
    go: set[str] = field(default_factory=set)


def read_uniprot(path: Path) -> list[Entry]:
    """Parse the UniProt snapshot written by ``fetch`` (comment lines start with ``#``)."""
    entries: list[Entry] = []
    with path.open() as fh:
        rows = csv.DictReader(
            (line for line in fh if not line.startswith("#")), delimiter="\t"
        )
        for r in rows:
            entries.append(
                Entry(
                    acc=r["Entry"],
                    reviewed=r["Reviewed"] == "reviewed",
                    gene=r["Gene Names (primary)"],
                    organism=r["Organism"],
                    protein=r["Protein names"],
                    aros=ARO_RE.findall(r["CARD"]),
                    rhea=sorted({f"RHEA:{n}" for n in RHEA_RE.findall(r["Rhea ID"])}),
                    ecs=parse_ecs(r["EC number"]),
                    go=set(GO_RE.findall(r["Gene Ontology IDs"])),
                )
            )
    return entries


def rhea_status(rhea: list[str], rhea2go: dict[str, set[str]]) -> str:
    """Classify an entry by how many of its Rhea reactions have a GO term.

    >>> r2g = {"RHEA:4": {"GO:1"}}
    >>> [rhea_status(x, r2g) for x in ([], ["RHEA:4"], ["RHEA:4", "RHEA:8"], ["RHEA:8"])]
    ['NO_RHEA', 'ALL_MAPPED', 'SOME_MAPPED', 'NONE_MAPPED']
    """
    if not rhea:
        return "NO_RHEA"
    mapped = sum(1 for r in rhea if r in rhea2go)
    if mapped == len(rhea):
        return "ALL_MAPPED"
    return "SOME_MAPPED" if mapped else "NONE_MAPPED"


def uncovered(
    proposed: set[str], via_reaction: set[str], ancestors: dict[str, set[str]]
) -> set[str]:
    """Return the proposed GO terms not entailed by the rhea2go/ec2go terms of an entry.

    A proposed term is entailed when a reaction-derived term is the same term or an is_a descendant
    of it (``ancestors`` maps a GO id to its is_a ancestors, excluding itself).

    >>> anc = {"GO:child": {"GO:parent"}}
    >>> sorted(uncovered({"GO:parent", "GO:bp"}, {"GO:child"}, anc))
    ['GO:bp']
    """
    entailed = set(via_reaction)
    for g in via_reaction:
        entailed |= ancestors.get(g, set())
    return proposed - entailed


def mf_relation(
    term: str, via_reaction_mf: set[str], ancestors: dict[str, set[str]]
) -> str:
    """How an aro2go MF term not entailed by the reaction-derived MF terms relates to them.

    ``adds`` when the entry has no reaction-derived MF term; ``refines`` when the aro2go term is an
    is_a descendant of one (aro2go is more specific); ``differs`` otherwise (a disagreement to check).

    >>> anc = {"GO:aac2": {"GO:aac", "GO:at"}, "GO:aac": {"GO:at"}, "GO:mtase": set()}
    >>> [mf_relation(t, r, anc) for t, r in (("GO:aac2", set()), ("GO:aac2", {"GO:at"}), ("GO:aac", {"GO:mtase"}))]
    ['adds', 'refines', 'differs']
    """
    if not via_reaction_mf:
        return "adds"
    if ancestors.get(term, set()) & via_reaction_mf:
        return "refines"
    return "differs"


def fetch_text(url: str) -> tuple[str, dict[str, str]]:
    req = urllib.request.Request(
        url, headers={"User-Agent": "ai-gene-review-rhea-coverage"}
    )
    with urllib.request.urlopen(req, timeout=600) as resp:
        return resp.read().decode("utf-8"), dict(resp.headers)


app = typer.Typer(help=__doc__, no_args_is_help=True)


@app.command()
def fetch(
    data_dir: Path = typer.Option(DATA, help="Where the committed snapshots go"),
    cache: Path = typer.Option(
        EXTERNAL2GO_CACHE, help="Where rhea2go, ec2go and go-edit xrefs go"
    ),
) -> None:
    """Download the UniProt snapshot, Rhea equations and GO's rhea2go/ec2go/go-edit xrefs."""
    from datetime import date

    # The paginated search endpoint: the stream endpoint drops the connection on this query.
    pages: list[str] = []
    url: str | None = UNIPROT_URL
    while url:
        body, headers = fetch_text(url)
        lines = body.splitlines(keepends=True)
        pages += lines if not pages else lines[1:]
        nxt = NEXT_LINK.search(headers.get("Link", ""))
        url = nxt.group(1) if nxt else None
    text = "".join(pages)
    release = headers.get("X-UniProt-Release", "?")
    data_dir.mkdir(parents=True, exist_ok=True)
    snap = data_dir / "uniprot_card_rhea.tsv"
    snap.write_text(
        "# UniProtKB entries with a CARD cross-reference, with Rhea, EC and GO (rhea_coverage.py fetch).\n"
        f"# Source: {UNIPROT_URL}\n# UniProt release: {release}; fetched {date.today().isoformat()}\n"
        + text
    )
    entries = read_uniprot(snap)
    typer.echo(f"{len(entries)} UniProt entries -> {snap}")

    cache.mkdir(parents=True, exist_ok=True)
    body, _ = fetch_text(RHEA_DIRECTIONS_URL)
    (cache / "rhea-directions.tsv").write_text(body)
    directions = parse_rhea_directions(body)
    masters = sorted(
        {rhea_master(r, directions) for e in entries for r in e.rhea},
        key=lambda r: int(r.split(":")[1]),
    )
    rows: list[str] = []
    for i in range(0, len(masters), 10):
        q = " OR ".join(masters[i : i + 10])
        url = (
            RHEA_REST
            + "?"
            + urllib.parse.urlencode(
                {
                    "query": q,
                    "columns": "rhea-id,equation,ec",
                    "format": "tsv",
                    "limit": 100,
                }
            )
        )
        body, _ = fetch_text(url)
        rows += [ln for ln in body.splitlines()[1:] if ln.strip()]
    # Reactions UniProt cites that Rhea's public search does not return yet: use UniProt's own text.
    from_uniprot: dict[str, tuple[str, str]] = {}
    with snap.open() as fh:
        for r in csv.DictReader(
            (ln for ln in fh if not ln.startswith("#")), delimiter="\t"
        ):
            for rid, v in uniprot_reactions(r["Catalytic activity"]).items():
                from_uniprot[rhea_master(rid, directions)] = v
    found = {r.split("\t")[0] for r in rows}
    for rid in sorted(set(masters) - found):
        eq, ec = from_uniprot.get(rid, ("", ""))
        rows.append(
            f"{rid}\t{eq} [from UniProt; not in Rhea search]\t{'EC:' + ec if ec else ''}"
        )
    out = data_dir / "rhea_reactions_on_card.tsv"
    out.write_text(
        f"# Rhea reactions found on CARD entries (rhea_coverage.py fetch, {date.today().isoformat()}).\n"
        "rhea_id\tequation\tec\n"
        + "\n".join(sorted(rows, key=lambda r: int(r.split("\t")[0].split(":")[1])))
        + "\n"
    )
    typer.echo(f"{len(rows)} of {len(masters)} Rhea reactions -> {out}")

    for name, url in (("rhea2go", RHEA2GO_URL), ("ec2go", EC2GO_URL)):
        body, _ = fetch_text(url)
        (cache / name).write_text(body)
        typer.echo(f"{name}: {parse_external2go(body)[2]} -> {cache / name}")
    body, _ = fetch_text(GO_EDIT_URL)
    xrefs = parse_go_edit_xrefs(body)
    (cache / "go-edit-xrefs.yaml").write_text(
        yaml.safe_dump(
            {
                "source": GO_EDIT_URL,
                "fetched": date.today().isoformat(),
                "terms": xrefs,
            },
            sort_keys=False,
        )
    )
    typer.echo(f"go-edit.obo: {len(xrefs)} live terms with Rhea/EC xrefs")


def ancestor_index(
    go_ids: set[str], adapter_string: str
) -> tuple[dict[str, set[str]], dict[str, str], dict[str, str]]:
    """GO id -> is_a ancestors (excluding self), GO id -> namespace, GO id -> label."""
    from oaklib import get_adapter
    from oaklib.datamodels.vocabulary import IS_A

    adapter = get_adapter(adapter_string)
    anc: dict[str, set[str]] = {}
    ns: dict[str, str] = {}
    labels: dict[str, str] = {}
    for g in go_ids:
        anc[g] = set(adapter.ancestors(g, predicates=[IS_A])) - {g}
        for prop in ("oio:hasOBONamespace",):
            vals = list(adapter.entity_metadata_map(g).get(prop, []))
            ns[g] = vals[0] if vals else ""
        labels[g] = adapter.label(g) or ""
    return anc, ns, labels


@app.command()
def report(
    sssom: Path = typer.Option(PROJECT_DIR / "aro2go.sssom.yaml"),
    data_dir: Path = typer.Option(DATA),
    cache: Path = typer.Option(EXTERNAL2GO_CACHE),
    aro_cache: Path = typer.Option(
        DEFAULT_CACHE, help="Fetched CARD release (just fetch-aro)"
    ),
    go_adapter: str = typer.Option("sqlite:obo:go"),
) -> None:
    """Classify every CARD entry by Rhea/rhea2go coverage and what aro2go adds."""
    release = Release(aro_cache)
    release.require()
    onto = AroOntology.from_obo(release.obo)
    directions = parse_rhea_directions((cache / "rhea-directions.tsv").read_text())
    entries = read_uniprot(data_dir / "uniprot_card_rhea.tsv")
    for e in entries:
        e.rhea = sorted({rhea_master(r, directions) for r in e.rhea})
    snapshot_header = [
        ln[2:].strip()
        for ln in (data_dir / "uniprot_card_rhea.tsv").read_text().splitlines()[:3]
    ]
    rhea2go, r2g_labels, r2g_version = parse_external2go(
        (cache / "rhea2go").read_text(), directions
    )
    ec2go, e2g_labels, e2g_version = parse_external2go((cache / "ec2go").read_text())
    ec2go = {k[3:]: v for k, v in ec2go.items()}
    go_edit = yaml.safe_load((cache / "go-edit-xrefs.yaml").read_text())
    edit_by_rhea: dict[str, list[dict]] = defaultdict(list)
    edit_by_ec: dict[str, list[dict]] = defaultdict(list)
    for t in go_edit["terms"]:
        for r in t["rhea"]:
            edit_by_rhea[rhea_master(r, directions)].append(t)
        for ec in t["ec"]:
            edit_by_ec[ec].append(t)
    equations: dict[str, tuple[str, str]] = {}
    with (data_dir / "rhea_reactions_on_card.tsv").open() as fh:
        for r in csv.DictReader(
            (ln for ln in fh if not ln.startswith("#")), delimiter="\t"
        ):
            equations[r["rhea_id"]] = (r["equation"], r["ec"])

    mappings = load_go_mappings(sssom)
    by_subject: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for m in mappings:
        by_subject[m["subject_id"]].append(
            (m["object_id"], m.get("object_label", ""), m["predicate_id"])
        )

    per_entry = []
    all_go: set[str] = set()
    for e in entries:
        via_rhea = (
            set().union(*(rhea2go.get(r, set()) for r in e.rhea)) if e.rhea else set()
        )
        via_ec = (
            set().union(*(ec2go.get(ec, set()) for ec in e.ecs)) if e.ecs else set()
        )
        proposed = set(propose(onto, e.aros, by_subject))
        per_entry.append((e, via_rhea, via_ec, proposed))
        all_go |= via_rhea | via_ec | proposed
    anc, ns, labels = ancestor_index(all_go, go_adapter)
    labels.update(
        {k: v for k, v in r2g_labels.items() if k not in labels or not labels[k]}
    )

    cov_rows = []
    status_counts: Counter = Counter()
    status_reviewed: Counter = Counter()
    adds = Counter()
    adds_by_status: dict[str, Counter] = defaultdict(Counter)
    for e, via_rhea, via_ec, proposed in per_entry:
        status = rhea_status(e.rhea, rhea2go)
        status_counts[status] += 1
        status_reviewed[(status, e.reviewed)] += 1
        extra = uncovered(proposed, via_rhea | via_ec, anc)
        extra_mf = {g for g in extra if ns.get(g) == "molecular_function"}
        extra_bp = {g for g in extra if ns.get(g) == "biological_process"}
        reaction_mf = {
            g for g in via_rhea | via_ec if ns.get(g) == "molecular_function"
        }
        relations = {g: mf_relation(g, reaction_mf, anc) for g in extra_mf}
        for rel in set(relations.values()):
            adds[f"mf_{rel}"] += 1
        adds["any"] += bool(extra)
        adds["mf"] += bool(extra_mf)
        adds["bp"] += bool(extra_bp)
        adds_by_status[status]["entries"] += 1
        adds_by_status[status]["mf"] += bool(extra_mf)
        adds_by_status[status]["any"] += bool(extra)
        cov_rows.append(
            {
                "uniprot_acc": e.acc,
                "reviewed": "reviewed" if e.reviewed else "unreviewed",
                "gene": e.gene,
                "organism": e.organism,
                "aro_ids": " ".join(e.aros),
                "rhea_ids": " ".join(e.rhea),
                "ec": " ".join(e.ecs),
                "rhea_status": status,
                "rhea_without_go": " ".join(r for r in e.rhea if r not in rhea2go),
                "go_via_rhea2go": " ".join(sorted(via_rhea)),
                "go_via_ec2go": " ".join(sorted(via_ec)),
                "go_via_aro2go": " ".join(sorted(proposed)),
                "aro2go_adds_mf": " ".join(sorted(extra_mf)),
                "aro2go_mf_relation": " ".join(sorted(set(relations.values()))),
                "aro2go_adds_bp": " ".join(sorted(extra_bp)),
            }
        )
    with (data_dir / "card_rhea_coverage.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(
            fh, fieldnames=list(cov_rows[0]), delimiter="\t", lineterminator="\n"
        )
        w.writeheader()
        w.writerows(cov_rows)

    # Rhea reactions on CARD entries that rhea2go does not map
    gap_entries: dict[str, list[Entry]] = defaultdict(list)
    for e in entries:
        for r in e.rhea:
            if r not in rhea2go:
                gap_entries[r].append(e)
    gap_rows = []
    for r, es in sorted(
        gap_entries.items(), key=lambda kv: (-len(kv[1]), int(kv[0].split(":")[1]))
    ):
        equation, rhea_ec = equations.get(r, ("", ""))
        ecs = sorted(
            {ec.removeprefix("EC:") for ec in rhea_ec.split(";") if ec.strip()}
        )
        ec_go = sorted({g for ec in ecs for g in ec2go.get(ec, set())})
        edit = sorted({t["id"] + " " + t["label"] for t in edit_by_rhea.get(r, [])})
        edit_ec = sorted(
            {t["id"] + " " + t["label"] for ec in ecs for t in edit_by_ec.get(ec, [])}
        )
        genes = Counter(x.gene or x.acc for x in es)
        gap_rows.append(
            {
                "rhea_id": r,
                "equation": equation,
                "rhea_ec": " ".join(ecs),
                "n_entries": len(es),
                "n_reviewed": sum(x.reviewed for x in es),
                "genes": ", ".join(
                    f"{g} ({n})" if n > 1 else g for g, n in genes.most_common()
                ),
                "example_entries": " ".join(
                    sorted(x.acc for x in es if x.reviewed)[:5]
                    or sorted(x.acc for x in es)[:3]
                ),
                "go_via_ec2go": " ".join(
                    f"{g} {labels.get(g, e2g_labels.get(g, ''))}" for g in ec_go
                ),
                "go_edit_term_with_rhea_xref": "; ".join(edit),
                "go_edit_term_with_ec_xref": "; ".join(edit_ec),
            }
        )
    with (data_dir / "rhea_reactions_without_go.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(
            fh, fieldnames=list(gap_rows[0]), delimiter="\t", lineterminator="\n"
        )
        w.writeheader()
        w.writerows(gap_rows)

    no_rhea = [e for e in entries if not e.rhea]
    no_rhea_reviewed_ec = sorted(
        (e for e in no_rhea if e.reviewed and e.ecs),
        key=lambda e: (e.ecs[0], e.gene, e.acc),
    )
    with_rhea = len(entries) - status_counts["NO_RHEA"]
    summary = {
        "uniprot_snapshot": snapshot_header,
        "rhea2go_version": r2g_version,
        "ec2go_version": e2g_version,
        "go_edit_fetched": go_edit["fetched"],
        "entries": len(entries),
        "entries_reviewed": sum(e.reviewed for e in entries),
        "entries_with_rhea": with_rhea,
        "rhea_status": {
            k: status_counts[k]
            for k in ("ALL_MAPPED", "SOME_MAPPED", "NONE_MAPPED", "NO_RHEA")
        },
        "rhea_status_reviewed": {
            k: status_reviewed[(k, True)]
            for k in ("ALL_MAPPED", "SOME_MAPPED", "NONE_MAPPED", "NO_RHEA")
        },
        "no_rhea_unreviewed": status_reviewed[("NO_RHEA", False)],
        "no_rhea_with_ec": sum(bool(e.ecs) for e in no_rhea),
        "no_rhea_with_full_ec": sum(any(is_full_ec(x) for x in e.ecs) for e in no_rhea),
        "distinct_rhea_reactions": len({r for e in entries for r in e.rhea}),
        "rhea_reactions_without_go": len(gap_rows),
        "rhea_reactions_without_go_but_in_go_edit": sum(
            bool(g["go_edit_term_with_rhea_xref"]) for g in gap_rows
        ),
        "entries_where_aro2go_adds_any_term": adds["any"],
        "entries_where_aro2go_adds_mf": adds["mf"],
        "entries_where_aro2go_adds_bp": adds["bp"],
        "aro2go_mf_relation": {
            "adds (entry has no rhea2go/ec2go MF)": adds["mf_adds"],
            "refines (more specific than the rhea2go/ec2go MF)": adds["mf_refines"],
            "differs (not related by is_a to the rhea2go/ec2go MF)": adds["mf_differs"],
        },
        "aro2go_adds_mf_by_rhea_status": {
            k: dict(v) for k, v in sorted(adds_by_status.items())
        },
        "no_rhea_reviewed_with_ec": [
            {
                "acc": e.acc,
                "gene": e.gene,
                "ec": " ".join(e.ecs),
                "protein": e.protein.split(" (")[0],
                "organism": e.organism,
            }
            for e in no_rhea_reviewed_ec
        ],
    }
    (data_dir / "rhea_coverage_summary.yaml").write_text(
        yaml.safe_dump(summary, sort_keys=False, allow_unicode=True)
    )
    rs = summary["rhea_status"]
    typer.echo(
        f"{len(entries)} entries; {with_rhea} with Rhea ({rs['ALL_MAPPED']} all mapped, {rs['SOME_MAPPED']} some, "
        f"{rs['NONE_MAPPED']} none); {rs['NO_RHEA']} without Rhea ({summary['no_rhea_unreviewed']} unreviewed); "
        f"{len(gap_rows)} Rhea reactions lack a GO term; aro2go adds an MF to {adds['mf']} entries, a BP to {adds['bp']}."
    )


STATUS_STYLE = (  # (status, legend label, colour); categorical slots 1-4, fixed order
    ("ALL_MAPPED", "every Rhea reaction maps to GO", "#2a78d6"),
    ("SOME_MAPPED", "some reactions map", "#eb6834"),
    ("NONE_MAPPED", "Rhea, but no GO term", "#1baf7a"),
    ("NO_RHEA", "no Rhea reaction", "#eda100"),
)


def share(k: int, n: int) -> str:
    """A percentage label that never rounds a non-zero count to 0%.

    >>> share(14, 4182), share(741, 4182), share(0, 10)
    ('<1%', '18%', '0%')
    """
    if 0 < 100 * k / n < 0.5:
        return "<1%"
    return f"{100 * k / n:.0f}%"


def render_status_svg(summary: dict) -> str:
    """A 100% bar of the CARD entries by Rhea status, with a legend that carries every count.

    >>> svg = render_status_svg({"entries": 10, "rhea_status": {"ALL_MAPPED": 7, "SOME_MAPPED": 0,
    ...     "NONE_MAPPED": 1, "NO_RHEA": 2}, "uniprot_snapshot": ["", "", "UniProt release: X"],
    ...     "rhea2go_version": "releases/Y"})
    >>> svg.count("<rect"), "7 (70%)" in svg
    (7, True)
    """
    width, bar_x, bar_w, bar_y, bar_h = 960, 40, 880, 70, 56
    n = summary["entries"]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="330" viewBox="0 0 {width} 330" '
        'font-family="Source Sans 3, Helvetica Neue, Arial, sans-serif">',
        f"<title>Rhea coverage of the {n:,} UniProt entries with a CARD cross-reference</title>",
        f'<text x="{bar_x}" y="40" font-size="22" fill="#15201e">UniProt entries with a CARD cross-reference '
        f"(n = {n:,}), by Rhea status</text>",
    ]
    x = bar_x
    for status, _, colour in STATUS_STYLE:
        k = summary["rhea_status"][status]
        if not k:
            continue
        w = bar_w * k / n
        parts.append(
            f'<rect x="{x:.1f}" y="{bar_y}" width="{max(w - 2, 1):.1f}" height="{bar_h}" rx="4" fill="{colour}">'
            f"<title>{status}: {k:,}</title></rect>"
        )
        x += w
    y = bar_y + bar_h + 44
    for status, label, colour in STATUS_STYLE:
        k = summary["rhea_status"][status]
        parts.append(
            f'<rect x="{bar_x}" y="{y - 14}" width="16" height="16" rx="3" fill="{colour}"/>'
        )
        parts.append(
            f'<text x="{bar_x + 26}" y="{y}" font-size="20" fill="#15201e">{label}: '
            f'<tspan font-weight="600">{k:,} ({escape(share(k, n))})</tspan></text>'
        )
        y += 30
    parts.append(
        f'<text x="{bar_x}" y="{y + 8}" font-size="15" fill="#56655f">{summary["uniprot_snapshot"][2]}; '
        f"GO rhea2go {summary['rhea2go_version']}. Generated by rhea_coverage.py figure.</text>"
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def render_candidates_svg(rows: list[dict], n_total: int, top: int = 12) -> str:
    """Bars of the new MF candidates per GO term, split by whether rhea2go/ec2go already give the term.

    ``rows`` are ``data/candidate_new_annotations.tsv`` rows; biological-process candidates
    (``GO:0046677``) are left out, as only aro2go can give them.

    >>> rows = [{"go_id": "GO:1", "go_label": "x", "covered_by_rhea2go_ec2go": "True"},
    ...         {"go_id": "GO:1", "go_label": "x", "covered_by_rhea2go_ec2go": "False"}]
    >>> svg = render_candidates_svg(rows, 2)
    >>> "GO:1 x" in svg, svg.count("<rect") >= 2
    (True, True)
    """
    counts: dict[str, list[int]] = {}
    labels: dict[str, str] = {}
    for r in rows:
        if r["go_id"] == "GO:0046677":
            continue
        c = counts.setdefault(r["go_id"], [0, 0])
        c[0 if r["covered_by_rhea2go_ec2go"] == "True" else 1] += 1
        labels[r["go_id"]] = r["go_label"]
    ranked = sorted(counts, key=lambda g: (-sum(counts[g]), g))[:top]
    width, label_w, bar_w, row_h = 1140, 520, 400, 34
    top_y = 96
    height = top_y + row_h * len(ranked) + 40
    vmax = max(sum(counts[g]) for g in ranked)
    colours = (
        ("#2a78d6", "already given by the entry's own Rhea/EC via rhea2go/ec2go"),
        ("#eb6834", "only aro2go gives it"),
    )
    mf_total = sum(sum(v) for v in counts.values())
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        'font-family="Source Sans 3, Helvetica Neue, Arial, sans-serif">',
        "<title>New molecular-function candidates by GO term</title>",
        f'<text x="20" y="34" font-size="22" fill="#15201e">{mf_total:,} new molecular-function candidates by GO term '
        f"(of {n_total:,} candidates; the rest are response to antibiotic)</text>",
    ]
    lx = 20
    for colour, label in colours:
        parts.append(
            f'<rect x="{lx}" y="52" width="16" height="16" rx="3" fill="{colour}"/>'
        )
        parts.append(
            f'<text x="{lx + 24}" y="66" font-size="17" fill="#15201e">{label}</text>'
        )
        lx += 24 + 9 * len(label) + 30
    for i, g in enumerate(ranked):
        y = top_y + i * row_h
        covered, only = counts[g]
        name = f"{g} {labels[g]}"
        if len(name) > 62:
            name = name[:60] + "…"
        parts.append(
            f'<text x="{label_w - 10}" y="{y + 21}" font-size="16" text-anchor="end" fill="#15201e">{name}</text>'
        )
        x = label_w
        for k, (colour, _) in zip((covered, only), colours):
            if k:
                w = bar_w * k / vmax
                parts.append(
                    f'<rect x="{x:.1f}" y="{y + 6}" width="{max(w - 2, 1):.1f}" height="{row_h - 12}" rx="4" '
                    f'fill="{colour}"><title>{g}: {k}</title></rect>'
                )
                x += w
        parts.append(
            f'<text x="{x + 8:.1f}" y="{y + 21}" font-size="16" fill="#15201e">{covered + only:,}'
            + (
                f' <tspan fill="#56655f">({covered:,} via Rhea)</tspan>'
                if covered
                else ""
            )
            + "</text>"
        )
    parts.append(
        f'<text x="20" y="{height - 12}" font-size="14" fill="#56655f">From data/candidate_new_annotations.tsv '
        "(just annotation-gain). Generated by rhea_coverage.py figure.</text>"
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


@app.command()
def figure(
    data_dir: Path = typer.Option(DATA),
    out: Path = typer.Option(PROJECT_DIR / "slides" / "rhea-coverage.svg"),
) -> None:
    """Draw the slide figures: the Rhea-status bar and the candidates-by-term bars (run after annotation-gain)."""
    summary = yaml.safe_load((data_dir / "rhea_coverage_summary.yaml").read_text())
    out.write_text(render_status_svg(summary))
    typer.echo(f"-> {out}")
    with (data_dir / "candidate_new_annotations.tsv").open() as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    cand_out = out.parent / "candidates-by-term.svg"
    cand_out.write_text(render_candidates_svg(rows, len(rows)))
    typer.echo(f"-> {cand_out}")


if __name__ == "__main__":
    app()
