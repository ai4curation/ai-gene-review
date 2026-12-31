#!/usr/bin/env python
"""How ARBA annotations fare on entries it learned from and entries it did not.

ARBA mines its rules from Swiss-Prot (reviewed) entries and applies them to TrEMBL
(unreviewed) ones, so a review outcome on a Swiss-Prot entry is close to a training-set
score and one on a TrEMBL entry is the nearest thing our reviews have to a held-out
score. This script splits every reviewed ARBA annotation by the status line of the
gene's cached UniProt record and writes ``TRAINING_SPLIT.md``.

Two kinds of GOA row carry an ARBA call:

* **ARBA alone** (``GO_REF:0000117``): no other electronic pipeline made the call.
* **merged** (``GO_REF:0000120`` with an ARBA rule in WITH/FROM): GOA folded the ARBA
  call together with the same term from another source. The other source is either
  *sequence- or ortholog-based* (InterPro, PANTHER, UniRule, Ensembl ortholog), or it
  only *translates a label on the UniProt record* (EC, Rhea, UniPathway, keyword,
  subcellular location). On a TrEMBL entry ARBA may have written that label itself, so
  the second kind is not independent agreement.

``gene_side_failures.py`` counts only the first kind.

Outcomes are the review actions. KEPT is ACCEPT or KEEP_AS_NON_CORE. Confidence
intervals resample genes, not rows, because rows of one gene are judged together.
Term generality (is_a/part_of descendants) is read from ``rule_redundancy.tsv``.

Usage (reads committed files only, no network)::

    uv run python projects/ARBA_REVIEW/training_split.py
"""

from __future__ import annotations

import collections
import csv
import datetime
import random
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Callable, Iterable, NamedTuple

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "TRAINING_SPLIT.md"

ARBA_REF = "GO_REF:0000117"
MERGED_REF = "GO_REF:0000120"
KEPT = {"ACCEPT", "KEEP_AS_NON_CORE"}
#: Not a judgement on the row.
UNJUDGED = {None, "", "PENDING", "NEW"}
EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}
#: WITH/FROM prefixes of sources that look at the sequence or an ortholog.
SEQUENCE_PREFIXES = ("InterPro:", "PANTHER:", "UniRule:", "HAMAP", "ensembl:", "Ensembl")
STATUSES = {"SP": "Swiss-Prot", "TR": "TrEMBL"}
#: Single-source pipelines compared with ARBA on the same proteins.
PIPELINES = {
    "GO_REF:0000002": "InterPro2GO",
    "GO_REF:0000118": "TreeGrafter",
    "GO_REF:0000104": "UniRule",
    "GO_REF:0000033": "IBA (PAINT)",
}
MIN_ORGANISM_ROWS = 50
BOOTSTRAPS = 1000


class Row(NamedTuple):
    """One judged electronic annotation."""

    gene: str
    status: str
    experimental: bool
    term: str
    reference: str
    arba_rules: tuple[str, ...]
    sequence_source: bool
    action: str

    @property
    def alone(self) -> bool:
        return self.reference == ARBA_REF

    @property
    def merged(self) -> bool:
        return self.reference == MERGED_REF and bool(self.arba_rules)


def entry_status(record: Path) -> str:
    """SP, TR or '' from the ID line of a UniProt flat file."""
    if not record.exists():
        return ""
    with record.open() as handle:
        first = handle.readline()
    return "SP" if " Reviewed;" in first else "TR" if " Unreviewed;" in first else ""


def sources(goa: Path) -> dict[tuple[str, str], set[str]]:
    """WITH/FROM ids of each (term, reference) in a GOA file."""
    found: dict[tuple[str, str], set[str]] = collections.defaultdict(set)
    if goa.exists():
        with goa.open() as handle:
            for r in csv.DictReader(handle, delimiter="\t"):
                ids = (r["WITH/FROM"] or "").replace(",", "|").split("|")
                found[r["GO TERM"], r["REFERENCE"]].update(x.strip() for x in ids if x.strip())
    return found


def load_review(path: Path) -> list[Row]:
    """Judged rows of the compared pipelines in one gene review."""
    text = path.read_text()
    if not any(ref in text for ref in (ARBA_REF, MERGED_REF, *PIPELINES)):
        return []
    folder = path.parent
    status = entry_status(folder / f"{folder.name}-uniprot.txt")
    if not status:
        return []
    annotations = (yaml.load(text, Loader=yaml.CSafeLoader) or {}).get("existing_annotations") or []
    experimental = any(
        a.get("evidence_type") in EXPERIMENTAL and a["term"]["id"] != "GO:0005515" for a in annotations
    )
    with_from = sources(folder / f"{folder.name}-goa.tsv")
    rows = []
    for a in annotations:
        ref = a.get("original_reference_id")
        action = (a.get("review") or {}).get("action")
        if ref not in (ARBA_REF, MERGED_REF, *PIPELINES) or action in UNJUDGED or a.get("negated"):
            continue
        ids = with_from.get((a["term"]["id"], ref), set())
        rows.append(Row(
            gene=f"{folder.parent.name}/{folder.name}", status=status, experimental=experimental,
            term=a["term"]["id"], reference=ref,
            arba_rules=tuple(sorted(x.removeprefix("ARBA:") for x in ids if x.startswith("ARBA:"))),
            sequence_source=any(x.startswith(SEQUENCE_PREFIXES) for x in ids),
            action=str(action),
        ))
    return rows


def share(rows: list[Row], actions: Iterable[str]) -> float:
    wanted = set(actions)
    return sum(r.action in wanted for r in rows) / len(rows)


def interval(rows: list[Row], actions: Iterable[str]) -> str:
    """95% percentile interval of a share, resampling genes."""
    wanted = set(actions)
    per_gene: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    for r in rows:
        per_gene[r.gene][0] += r.action in wanted
        per_gene[r.gene][1] += 1
    totals = [per_gene[g] for g in sorted(per_gene)]
    rng = random.Random(1)
    values = []
    for _ in range(BOOTSTRAPS):
        pick = rng.choices(totals, k=len(totals))
        values.append(sum(a for a, _ in pick) / sum(b for _, b in pick))
    values.sort()
    low, high = values[int(0.025 * BOOTSTRAPS)], values[int(0.975 * BOOTSTRAPS) - 1]
    return f"{100 * low:.1f}-{100 * high:.1f}%"


COLUMNS: list[tuple[str, tuple[str, ...]]] = [
    ("kept", tuple(sorted(KEPT))),
    ("modified", ("MODIFY",)),
    ("too general", ("TOO_GENERAL",)),
    ("over-annotated", ("MARK_AS_OVER_ANNOTATED",)),
    ("removed", ("REMOVE",)),
    ("undecided", ("UNDECIDED",)),
]


def table(first: str, groups: list[tuple[str, list[Row]]]) -> list[str]:
    """Markdown table with one line per non-empty group."""
    lines = [
        f"| {first} | rows | genes | " + " | ".join(name for name, _ in COLUMNS) + " |",
        "|---|---:|---:|" + "---:|" * len(COLUMNS),
    ]
    for label, rows in groups:
        if rows:
            cells = " | ".join(f"{100 * share(rows, acts):.1f}%" for _, acts in COLUMNS)
            lines.append(f"| {label} | {len(rows):,} | {len({r.gene for r in rows}):,} | {cells} |")
    return lines


def by_status(rows: list[Row], keep: Callable[[Row], bool], suffix: str = "") -> list[tuple[str, list[Row]]]:
    return [(name + suffix, [r for r in rows if r.status == s and keep(r)]) for s, name in STATUSES.items()]


def generality() -> dict[str, str]:
    """Generality class of every term an ARBA GO rule asserts."""
    out = {}
    with (HERE / "rule_redundancy.tsv").open() as handle:
        for r in csv.DictReader(handle, delimiter="\t"):
            n = int(r["go_descendants"])
            out[r["term"]] = (
                "very general (>200 descendants)" if n > 200 else "general (21-200)" if n > 20
                else "specific (1-20)" if n else "leaf (0)"
            )
    return out


def report(rows: list[Row]) -> str:
    """The markdown report."""
    alone = [r for r in rows if r.alone]
    merged = [r for r in rows if r.merged]
    rules = {rule for r in alone for rule in r.arba_rules}
    reviewed = {path.name.removesuffix("-review.yaml") for path in ROOT.glob("rules/arba/*/*-review.yaml")}
    lines = [
        "---",
        'title: "ARBA annotations on trained and untrained entries"',
        "autolink_gene_symbols: false",
        "---",
        "",
        "# ARBA annotations on trained and untrained entries",
        "",
        "Generated by `training_split.py`; do not edit by hand. ARBA learns from Swiss-Prot entries, so",
        "TrEMBL entries are the nearest thing these reviews have to a held-out test. They are not a random",
        "sample of TrEMBL, and the judgements are those of AI-written reviews. *Kept* is ACCEPT or",
        "KEEP_AS_NON_CORE.",
        "",
        f"- run: {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d}, over the committed gene reviews",
        f"- judged annotations from ARBA alone (`{ARBA_REF}`): **{len(alone):,}** in "
        f"{len({r.gene for r in alone}):,} genes, from {len(rules):,} rules; {100 * share(alone, KEPT):.0f}% kept, "
        f"{100 * share(alone, ['REMOVE']):.1f}% removed ({sum(r.action == 'REMOVE' for r in alone)})",
        f"- judged annotations where GOA merged an ARBA call with another source (`{MERGED_REF}`): "
        f"**{len(merged):,}** in {len({r.gene for r in merged}):,} genes",
        f"- rule reviews: **{len(reviewed)}**, of which {len(reviewed & rules)} are of a rule behind an ARBA-alone row",
        "",
        "## ARBA alone, by entry status",
        "",
        *table("entry", by_status(alone, lambda r: True)),
        "",
        "95% intervals, resampling genes:",
        "",
        "| entry | kept | removed | over-annotated or removed |",
        "|---|---:|---:|---:|",
    ]
    for name, sub in by_status(alone, lambda r: True):
        lines.append(f"| {name} | {interval(sub, KEPT)} | {interval(sub, ['REMOVE'])} "
                     f"| {interval(sub, ['REMOVE', 'MARK_AS_OVER_ANNOTATED'])} |")
    lines += [
        "",
        "## Is the gap an artefact?",
        "",
        "By whether the gene has any experimental GO annotation other than bare protein binding:",
        "",
        *table("entry", by_status(alone, lambda r: r.experimental, ", with experimental annotation")
               + by_status(alone, lambda r: not r.experimental, ", without")),
        "",
        "By how general the ARBA term is:",
        "",
    ]
    classes = generality()
    order = ["very general (>200 descendants)", "general (21-200)", "specific (1-20)", "leaf (0)"]
    lines += table("term and entry", [
        (f"{g}, {name}", sub) for g in order
        for name, sub in by_status(alone, lambda r, g=g: classes.get(r.term) == g)  # type: ignore[misc]
    ])
    unknown = sum(r.term not in classes for r in alone)
    lines += ["", f"{unknown} rows are left out because no rule in `rule_redundancy.tsv` asserts their term now.",
              "", f"Within an organism, where both sides have at least {MIN_ORGANISM_ROWS} rows:", ""]
    count = collections.Counter((r.gene.split("/")[0], r.status) for r in alone)
    organisms = sorted({o for o, _ in count if all(count[o, s] >= MIN_ORGANISM_ROWS for s in STATUSES)})
    lines += table("organism and entry", [
        (f"{o}, {name}", sub) for o in organisms
        for name, sub in by_status(alone, lambda r, o=o: r.gene.startswith(f"{o}/"))  # type: ignore[misc]
    ])
    lines += [
        "",
        "## Where another source made the same call",
        "",
        "*Sequence or ortholog* means InterPro, PANTHER, UniRule or an Ensembl ortholog also gave the term.",
        "*Record label only* means the other source just translates an EC number, reaction, pathway, keyword or",
        "location already on the UniProt record, which on a TrEMBL entry ARBA may itself have written.",
        "",
        *table("entry", by_status(merged, lambda r: r.sequence_source, ", sequence or ortholog")
               + by_status(merged, lambda r: not r.sequence_source, ", record label only")),
        "",
        "## Other pipelines on the same proteins",
        "",
        "Each block covers only genes that carry an ARBA-alone row. Rows several pipelines agree on are in",
        "none of these lines.",
        "",
    ]
    compared: list[tuple[str, list[Row]]] = []
    for s, name in STATUSES.items():
        genes = {r.gene for r in alone if r.status == s}
        for ref, label in {ARBA_REF: "ARBA", **PIPELINES}.items():
            compared.append((f"{name}, {label}", [r for r in rows if r.reference == ref and r.gene in genes]))
    lines += table("entry and pipeline", compared)
    return "\n".join(lines) + "\n"


def main() -> None:
    paths = sorted(ROOT.glob("genes/*/*/*-ai-review.yaml"))
    with ProcessPoolExecutor() as pool:
        rows = [row for found in pool.map(load_review, paths, chunksize=100) for row in found]
    text = report(rows)
    OUT.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
