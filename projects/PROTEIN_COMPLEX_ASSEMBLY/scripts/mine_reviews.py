"""Tabulate how AI Gene Reviews decided on GO complex assembly rows.

Reads every ``genes/*/*/*-ai-review.yaml`` that mentions an in-scope term and
the sibling ``*-goa.tsv`` (for complex membership). The term set, labels and the
assembly-term-to-complex links come from a GO-DB DuckDB file, so this uses the
same definition of ``OWN_COMPLEX`` as ``mine_annotations.py``.

Usage:
    uv run python projects/PROTEIN_COMPLEX_ASSEMBLY/scripts/mine_reviews.py \
        --db ~/repos/go-db/db/pombase.ddb
"""

import csv
import re
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

import duckdb
import typer
import yaml

ROOT, OLIGO = "GO:0065003", "GO:0051259"
EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}
GO_ID = re.compile(r"GO:\d{7}")


def load_ontology(db: Path) -> tuple[dict[str, str], set[str], dict[str, set[str]]]:
    """Return in-scope term labels, oligomerization terms and member terms per assembly term."""
    con = duckdb.connect(str(db.expanduser()), read_only=True)
    sub = "SELECT DISTINCT subject FROM entailed_edge WHERE predicate='rdfs:subClassOf' AND object=?"
    labels = dict(con.execute(
        f"SELECT id, min(label) FROM term_label WHERE id IN ({sub}) GROUP BY 1", [ROOT]
    ).fetchall())
    oligo = {r[0] for r in con.execute(sub, [OLIGO]).fetchall()}
    members: dict[str, set[str]] = defaultdict(set)
    for term, member in con.execute(
        "SELECT DISTINCT e.subject, c.subject FROM edge e JOIN isa_partof_closure c "
        "ON c.object = e.object WHERE e.predicate='RO:0002588' "
        "AND e.object LIKE 'GO:%' AND e.object <> 'GO:0032991'"
    ).fetchall():
        if term in labels:
            members[term].add(member)
    return labels, oligo, dict(members)


def member_terms(goa: Path) -> set[str]:
    """GO ids the gene is annotated ``part_of`` in its GOA file."""
    if not goa.exists():
        return set()
    with goa.open() as fh:
        return {
            r["GO TERM"] for r in csv.DictReader(fh, delimiter="\t")
            if r["QUALIFIER"] == "part_of"
        }


def scan(path: Path, scope: frozenset[str]) -> list[dict]:
    """In-scope annotation rows of one review file."""
    text = path.read_text()
    if scope.isdisjoint(GO_ID.findall(text)):
        return []
    doc = yaml.load(text, Loader=yaml.CSafeLoader)
    goa = path.with_name(path.name.replace("-ai-review.yaml", "-goa.tsv"))
    parts = member_terms(goa)
    core = {
        t["id"] for cf in doc.get("core_functions") or []
        for t in cf.get("directly_involved_in") or []
    }
    out = []
    for ann in doc.get("existing_annotations") or []:
        review = ann.get("review") or {}
        replacements = [t["id"] for t in review.get("proposed_replacement_terms") or []]
        base = {
            "organism": path.parts[-3], "gene": path.parts[-2],
            "evidence": ann.get("evidence_type") or "", "action": review.get("action") or "",
            "reference": ann.get("original_reference_id") or "",
            "negated": bool(ann.get("negated")), "replacements": ";".join(replacements),
        }
        term = ann["term"]["id"]
        if term in scope:
            out.append(base | {
                "kind": "row", "term": term, "parts": parts, "in_core": term in core,
                "extensions": bool(ann.get("extensions") or ann.get("annotation_extensions")),
            })
        else:
            out += [
                base | {"kind": "replacement", "term": r, "from_term": term, "parts": parts}
                for r in replacements if r in scope
            ]
    return out


def main(
    db: Path = typer.Option(Path("~/repos/go-db/db/pombase.ddb")),
    genes_dir: Path = typer.Option(Path("genes")),
    out_dir: Path = typer.Option(Path("projects/PROTEIN_COMPLEX_ASSEMBLY/data")),
) -> None:
    """Write ``review_decisions.yaml`` and ``review_rows.tsv``."""
    labels, oligo, members = load_ontology(db)
    paths = sorted(genes_dir.glob("*/*/*-ai-review.yaml"))
    with ProcessPoolExecutor(max_workers=6) as pool:
        found = [r for rs in pool.map(partial(scan, scope=frozenset(labels)), paths, chunksize=100)
                 for r in rs]

    def role(r: dict) -> str:
        if r["term"] in oligo:
            return "OLIGOMERIZATION"
        if r["term"] not in members:
            return "NO_TARGET"
        return "OWN_COMPLEX" if r["parts"] & members[r["term"]] else "NOT_MEMBER"

    for r in found:
        r["role"], r["label"] = role(r), labels[r["term"]]
    rows = [r for r in found if r["kind"] == "row" and not r["negated"]]
    judged = [r for r in rows if r["action"] not in ("", "PENDING")]

    def tab(items: list[dict], key) -> dict:
        t: dict = defaultdict(Counter)
        for r in items:
            t[key(r)][r["action"]] += 1
        return {k: dict(c.most_common()) for k, c in sorted(t.items())}

    exp = [r for r in judged if r["evidence"] in EXPERIMENTAL]
    # Same term, same evidence code, same role, but reviews chose opposite sides.
    keep, drop = {"ACCEPT", "KEEP_AS_NON_CORE", "NEW"}, {"REMOVE", "MARK_AS_OVER_ANNOTATED"}
    split: dict = defaultdict(lambda: {"kept": set(), "rejected": set()})
    for r in exp:
        if r["role"] == "OWN_COMPLEX":
            side = "kept" if r["action"] in keep else "rejected" if r["action"] in drop else None
            if side:
                split[(r["term"], r["label"])][side].add(f"{r['organism']}/{r['gene']}")
    summary = {
        "review_files_scanned": len(paths),
        "reviews_with_in_scope_rows": len({(r["organism"], r["gene"]) for r in rows}),
        "in_scope_rows": len(rows), "judged_rows": len(judged),
        "actions_by_role": tab(judged, lambda r: r["role"]),
        "experimental_actions_by_role": tab(exp, lambda r: r["role"]),
        "imp_igi_actions_by_role": tab(
            [r for r in judged if r["evidence"] in ("IMP", "IGI")], lambda r: r["role"]),
        "iba_actions_by_role": tab(
            [r for r in judged if r["evidence"] == "IBA"], lambda r: r["role"]),
        "new_rows": dict(Counter(r["role"] for r in judged if r["action"] == "NEW")),
        "core_function_use": dict(Counter(r["role"] for r in judged if r["in_core"])),
        "modify_replacements": dict(Counter(
            x for r in judged if r["action"] == "MODIFY"
            for x in r["replacements"].split(";") if x).most_common(20)),
        "terms_modified_to_assembly": dict(Counter(
            f"{r['from_term']} -> {r['term']}" for r in found if r["kind"] == "replacement"
        ).most_common(20)),
        "own_complex_terms_decided_both_ways": [
            {"id": t, "label": lab, "kept": sorted(v["kept"]), "rejected": sorted(v["rejected"])}
            for (t, lab), v in sorted(split.items()) if v["kept"] and v["rejected"]
        ],
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "review_decisions.yaml").write_text(
        yaml.safe_dump(summary, sort_keys=False, allow_unicode=True))
    fields = ["organism", "gene", "term", "label", "evidence", "reference", "role", "action",
              "in_core", "replacements"]
    with (out_dir / "review_rows.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fields, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(judged, key=lambda r: [str(r[f]) for f in fields]))
    typer.echo(yaml.safe_dump(summary, sort_keys=False, allow_unicode=True))


if __name__ == "__main__":
    typer.run(main)
