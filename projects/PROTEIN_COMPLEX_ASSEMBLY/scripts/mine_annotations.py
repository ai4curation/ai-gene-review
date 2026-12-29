"""Characterise how GO complex assembly terms are used in GO-DB databases.

Every number is computed from the DuckDB files passed in; nothing is hardcoded.

The central test is ontological. GO links an assembly term to the complex it
builds with ``results in assembly of`` (RO:0002588), so an annotation of gene G
to assembly term T can be compared with G's ``part_of`` annotations:

* ``OWN_COMPLEX``  G is annotated ``part_of`` the complex T builds (or a subtype
  or subcomplex of it). These are the rows CDR PC-11 asks about.
* ``NOT_MEMBER``   T names a complex and G has no membership annotation for it.
  Absence of the annotation is not proof that G is not a subunit.
* ``NO_TARGET``    T has no direct RO:0002588 axiom (GO:0065003 itself, for
  example), so the test cannot be applied from the term alone.

A ``has_output(GO:...)`` extension names the complex even when the term does not,
so those rows are tested a second time against the complex in the extension.

Usage:
    uv run python projects/PROTEIN_COMPLEX_ASSEMBLY/scripts/mine_annotations.py \
        --db-dir ~/repos/go-db/db --out-dir projects/PROTEIN_COMPLEX_ASSEMBLY/data
"""

import csv
import re
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import duckdb
import typer
import yaml

ROOT = "GO:0065003"
OLIGO = "GO:0051259"
DATABASES = {
    "goa_human": "human (reviewed UniProtKB entries only)",
    "mgi": "mouse",
    "rgd": "rat",
    "zfin": "zebrafish",
    "fb": "fly",
    "wb": "worm",
    "sgd": "budding yeast",
    "pombase": "fission yeast",
    "tair": "Arabidopsis",
}
EXPERIMENTAL = {
    "EXP", "IDA", "IPI", "IMP", "IGI", "IEP",
    "HTP", "HDA", "HMP", "HGI", "HEP",
}
# Activities that act on other proteins or cofactors during assembly.
CHAPERONE_MF = [
    "GO:0044183",  # protein folding chaperone
    "GO:0140597",  # protein carrier activity
    "GO:0140713",  # histone chaperone activity
    "GO:0016530",  # metallochaperone activity
    "GO:0140132",  # iron-sulfur cluster chaperone activity
    "GO:0051087",  # protein-folding chaperone binding
]
# Comparison terms outside the GO:0065003 branch.
COMPARISON = {
    "GO:0043254": "regulation of protein-containing complex assembly",
    "GO:0042802": "identical protein binding",
    "GO:0042803": "protein homodimerization activity",
    "GO:0046982": "protein heterodimerization activity",
}

SQL_ROWS = """
WITH scope AS (
  SELECT DISTINCT subject AS id FROM entailed_edge
  WHERE predicate = 'rdfs:subClassOf' AND object = '{root}'
),
oligo AS (
  SELECT DISTINCT subject AS id FROM entailed_edge
  WHERE predicate = 'rdfs:subClassOf' AND object = '{oligo}'
),
target AS (
  SELECT DISTINCT subject AS id, object AS complex FROM edge
  WHERE predicate = 'RO:0002588' AND object LIKE 'GO:%' AND object <> 'GO:0032991'
),
member AS (
  SELECT DISTINCT a.subject AS gene, c.object AS complex, a.evidence_type
  FROM gaf_association a JOIN isa_partof_closure c ON a.ontology_class_ref = c.subject
  WHERE a.aspect = 'C' AND NOT a.is_negation AND a.qualifiers LIKE '%part_of%'
    AND c.object IN (SELECT complex FROM target)
),
own AS (
  SELECT t.id, m.gene, bool_or(m.evidence_type IN ({exp})) AS exp_member
  FROM target t JOIN member m USING (complex) GROUP BY 1, 2
),
chap AS (
  SELECT DISTINCT a.subject AS gene FROM gaf_association a
  JOIN entailed_edge e ON e.subject = a.ontology_class_ref
  WHERE e.predicate = 'rdfs:subClassOf' AND e.object IN ({chap}) AND NOT a.is_negation
)
SELECT a.subject, a.db_object_symbol, a.db_object_type, a.qualifiers, a.is_negation, a.ontology_class_ref,
       l.label, a.supporting_references, a.evidence_type, a.with_or_from, a.assigned_by,
       coalesce(a.annotation_extensions, '') AS ext,
       a.ontology_class_ref IN (SELECT id FROM oligo) AS is_oligo,
       a.ontology_class_ref IN (SELECT id FROM target) AS has_target,
       own.gene IS NOT NULL AS own_complex, coalesce(own.exp_member, false) AS exp_member,
       a.subject IN (SELECT gene FROM chap) AS chaperone
FROM gaf_association a
JOIN scope s ON s.id = a.ontology_class_ref
LEFT JOIN (SELECT id, min(label) AS label FROM term_label GROUP BY 1) l
       ON l.id = a.ontology_class_ref
LEFT JOIN own ON own.id = a.ontology_class_ref AND own.gene = a.subject
{where}
"""


def evidence_group(code: str) -> str:
    """Bucket an evidence code.

    >>> [evidence_group(c) for c in ("IMP", "IBA", "IEA", "ISO", "TAS")]
    ['experimental', 'IBA', 'IEA', 'sequence/ortholog', 'author/curator statement']
    """
    if code in EXPERIMENTAL:
        return "experimental"
    if code in ("IBA", "IEA"):
        return code
    if code in ("ISS", "ISO", "ISA", "ISM", "RCA", "IGC"):
        return "sequence/ortholog"
    return "author/curator statement"


def is_protein(row: dict) -> bool:
    """False for RNA genes and for complexes annotated as entities.

    RNA rows are mostly Rfam mappings (GO_REF:0000115) on spliceosomal snRNA
    copies; they would swamp the counts of protein subunits.

    >>> [is_protein({"db_object_type": t}) for t in ("protein", "snRNA", "protein_complex")]
    [True, False, False]
    """
    kind = row["db_object_type"] or ""
    return "RNA" not in kind and "complex" not in kind


def role(row: dict) -> str:
    """Relation of the gene to the complex its assembly term builds."""
    if not row["has_target"]:
        return "NO_TARGET"
    return "OWN_COMPLEX" if row["own_complex"] else "NOT_MEMBER"


def extension_relations(ext: str) -> list[tuple[str, str]]:
    """Split a GAF extension into (relation, filler prefix) pairs.

    >>> extension_relations("has_output(GO:0005697),has_input(UniProtKB:P1)|part_of(GO:1)")
    [('has_output', 'GO'), ('has_input', 'UniProtKB'), ('part_of', 'GO')]
    """
    return re.findall(r"(\w+)\(([A-Za-z_.]+):", ext)


def output_complexes(ext: str) -> list[str]:
    """GO ids named by ``has_output`` in a GAF extension.

    >>> output_complexes("has_output(GO:0000124)|occurs_in(CL:1),has_output(SGD:S1)")
    ['GO:0000124']
    """
    return re.findall(r"has_output\((GO:\d{7})\)", ext)


def quote_list(items) -> str:
    return ", ".join(f"'{i}'" for i in items)


def mine(args: tuple[str, str]) -> tuple[str, list[dict], dict]:
    """Return in-scope rows and comparison counts for one database."""
    name, db_dir = args
    con = duckdb.connect(str(Path(db_dir) / f"{name}.ddb"), read_only=True)
    con.execute("SET threads TO 2")
    # goa_human also holds unreviewed entries that repeat each gene.
    where = "WHERE a.subject IN (SELECT subject FROM swissprot)" if name == "goa_human" else ""
    cur = con.execute(
        SQL_ROWS.format(
            root=ROOT, oligo=OLIGO, exp=quote_list(sorted(EXPERIMENTAL)),
            chap=quote_list(CHAPERONE_MF), where=where,
        )
    )
    cols = [d[0] for d in cur.description]
    rows = [dict(zip(cols, r)) | {"database": name} for r in cur.fetchall()]
    # Second test: is the gene part_of the complex its has_output extension names?
    for r in rows:
        outputs = output_complexes(r["ext"])
        r["output_member"] = bool(outputs) and con.execute(
            "SELECT count(*) FROM gaf_association a JOIN isa_partof_closure c "
            "ON a.ontology_class_ref = c.subject WHERE a.subject = ? "
            "AND a.qualifiers LIKE '%part_of%' "
            f"AND NOT a.is_negation AND a.aspect = 'C' AND c.object IN ({quote_list(outputs)})",
            [r["subject"]],
        ).fetchone()[0] > 0
    meta = {
        "annotation_date_max": str(
            con.execute("SELECT max(annotation_date) FROM gaf_association").fetchone()[0]
        )[:10]
    }
    for term in COMPARISON:
        n = con.execute(
            "SELECT count(*), count(DISTINCT a.subject) FROM gaf_association a "
            "WHERE a.ontology_class_ref IN (SELECT subject FROM entailed_edge "
            "WHERE predicate='rdfs:subClassOf' AND object = ?)"
            + (" AND a.subject IN (SELECT subject FROM swissprot)" if where else ""),
            [term],
        ).fetchone()
        meta[term] = {"rows": n[0], "genes": n[1]}
    return name, rows, meta


def crosstab(rows: list[dict], a, b) -> dict:
    out: dict = defaultdict(Counter)
    for r in rows:
        out[a(r)][b(r)] += 1
    return {k: dict(sorted(v.items())) for k, v in sorted(out.items())}


def summarise(rows: list[dict]) -> dict:
    """Summarise in-scope rows; oligomerization terms are counted apart."""
    everything = rows
    rows = [r for r in rows if is_protein(r)]
    positive = [r for r in rows if not r["is_negation"]]
    core = [r for r in positive if not r["is_oligo"]]
    exp = [r for r in core if evidence_group(r["evidence_type"]) == "experimental"]
    own_exp = [r for r in exp if role(r) == "OWN_COMPLEX"]
    imp = {"IMP", "HMP", "IGI", "HGI"}
    ext = [r for r in core if r["ext"]]
    out = [r for r in core if output_complexes(r["ext"])]
    iba = [r for r in core if r["evidence_type"] == "IBA"]
    nodes: dict = defaultdict(set)
    for r in iba:
        for node in re.findall(r"PANTHER:PTN\d+", r["with_or_from"] or ""):
            nodes[(node, r["ontology_class_ref"])].add(role(r))
    return {
        "rna_or_complex_entity_rows_excluded": len(everything) - len(rows),
        "rows": len(rows),
        "negated_rows": len(rows) - len(positive),
        "oligomerization_branch": {
            "rows": len(positive) - len(core),
            "by_evidence": dict(
                Counter(evidence_group(r["evidence_type"]) for r in positive if r["is_oligo"])
            ),
        },
        "assembly_rows": len(core),
        "assembly_genes": len({(r["database"], r["subject"]) for r in core}),
        "root_term_rows": sum(r["ontology_class_ref"] == ROOT for r in core),
        "by_evidence_code": dict(Counter(r["evidence_type"] for r in core).most_common()),
        "role_by_evidence_group": crosstab(
            core, role, lambda r: evidence_group(r["evidence_type"])
        ),
        "experimental_role_by_code": crosstab(exp, role, lambda r: r["evidence_type"]),
        "own_complex_experimental": {
            "rows": len(own_exp),
            "genes": len({(r["database"], r["subject"]) for r in own_exp}),
            "mutant_or_genetic_rows": sum(r["evidence_type"] in imp for r in own_exp),
            "with_experimental_membership": sum(r["exp_member"] for r in own_exp),
        },
        "chaperone_mf_by_role_genes": {
            k: {
                "genes": len({(r["database"], r["subject"]) for r in core if role(r) == k}),
                "with_chaperone_mf": len(
                    {(r["database"], r["subject"]) for r in core
                     if role(r) == k and r["chaperone"]}
                ),
            }
            for k in ("OWN_COMPLEX", "NOT_MEMBER", "NO_TARGET")
        },
        "iba": {
            "node_term_pairs": len(nodes),
            "node_term_pairs_reaching_own_complex": sum(
                "OWN_COMPLEX" in v for v in nodes.values()
            ),
        },
        "iea_own_complex_by_reference": dict(Counter(
            r["supporting_references"] for r in core
            if r["evidence_type"] == "IEA" and role(r) == "OWN_COMPLEX"
        ).most_common(8)),
        "chaperone_mediated_assembly_GO_0051131": {
            "rows": sum(r["ontology_class_ref"] == "GO:0051131" for r in core),
            "genes": len({(r["database"], r["subject"]) for r in core
                          if r["ontology_class_ref"] == "GO:0051131"}),
        },
        "has_output_complex": {
            "rows": len(out),
            "rows_where_gene_is_member_of_that_complex": sum(r["output_member"] for r in out),
        },
        "extensions": {
            "rows_with_any": len(ext),
            "experimental_rows": len(exp),
            "experimental_rows_with_any": sum(bool(r["ext"]) for r in exp),
            "relation_and_filler": {
                f"{rel}({pfx})": n
                for (rel, pfx), n in Counter(
                    p for r in ext for p in extension_relations(r["ext"])
                ).most_common(15)
            },
        },
    }


def main(
    db_dir: Path = typer.Option(Path("~/repos/go-db/db")),
    out_dir: Path = typer.Option(Path("projects/PROTEIN_COMPLEX_ASSEMBLY/data")),
) -> None:
    """Mine all databases and write a YAML summary and the own-complex row table."""
    with ProcessPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(mine, [(n, str(db_dir.expanduser())) for n in DATABASES]))
    rows = [r for _, rs, _ in results for r in rs]
    core = [r for r in rows if is_protein(r) and not r["is_negation"] and not r["is_oligo"]]
    top = Counter(
        (r["ontology_class_ref"], r["label"]) for r in core
        if role(r) == "OWN_COMPLEX" and evidence_group(r["evidence_type"]) == "experimental"
    )
    summary = {
        "scope": {"root": ROOT, "oligomerization_branch": OLIGO},
        "databases": {
            n: {"organism": DATABASES[n], "annotation_date_max": m["annotation_date_max"]}
            for n, _, m in results
        },
        "all": summarise(rows),
        "per_database": {n: summarise(rs) for n, rs, _ in results},
        "top_own_complex_experimental_terms": [
            {"id": t, "label": lab, "rows": n} for (t, lab), n in top.most_common(20)
        ],
        "comparison_terms": {
            t: {"label": lab, **{n: m[t] for n, _, m in results}}
            for t, lab in COMPARISON.items()
        },
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "annotation_usage.yaml").write_text(
        yaml.safe_dump(summary, sort_keys=False, allow_unicode=True)
    )
    keep = [
        r for r in core
        if role(r) == "OWN_COMPLEX" and evidence_group(r["evidence_type"]) == "experimental"
    ]
    fields = ["database", "subject", "db_object_symbol", "ontology_class_ref", "label",
              "evidence_type", "supporting_references", "assigned_by", "exp_member",
              "chaperone", "ext"]
    tables = [
        ("own_complex_experimental.tsv", keep, fields),
        ("has_output_rows.tsv", [r for r in core if output_complexes(r["ext"])],
         ["database", "subject", "db_object_symbol", "ontology_class_ref", "label",
          "evidence_type", "supporting_references", "assigned_by", "ext", "output_member"]),
    ]
    for filename, records, columns in tables:
        with (out_dir / filename).open("w", newline="") as fh:
            writer = csv.DictWriter(fh, columns, delimiter="\t", extrasaction="ignore",
                                    lineterminator="\n")
            writer.writeheader()
            writer.writerows(sorted(records, key=lambda row: [str(row[key]) for key in columns]))
    typer.echo(yaml.safe_dump({k: summary[k] for k in ("all", "databases")}, sort_keys=False))


if __name__ == "__main__":
    typer.run(main)
