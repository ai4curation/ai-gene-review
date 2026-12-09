"""Express the CAFA3 MFO no-knowledge benchmark as an aigr benchmark and check it.

The targets are CAFA3's own final ground truth (leaf-only MFO terms of the 454
no-knowledge proteins). The baseline is the UniProt-GOA release CAFA3 used as
t0: goa_uniprot_all release 162 (generated 2017-01-16), the newest release on
the EBI FTP site on CAFA3's t0 of 2017-02-13 (release 163 was generated late
on 2017-02-13 and posted on 2017-02-14). The "current" release is the
one closest to CAFA3's t1 (release 172, November 2017). The aigr-benchmark
builder cannot draw this (one taxon per spec, GO-release GAFs only, no imported
target source: issues #7197, #7198, #7209), so this script assembles the
Benchmark with the package's own helpers and runs its ``run_checks`` over a
Context built from the archived GOA files.

Usage::

    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_benchmark.py build
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_benchmark.py measure
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_benchmark.py check

``build`` draws the items and measures them; ``measure`` recomputes the
prior-knowledge measures of the committed benchmark in place (with the
identity probes in ``benchmarks/cafa3-mfo-nk/probes/``), without redrawing.
"""

from __future__ import annotations

import gzip
import random
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterator

import requests
import typer
import yaml

from aigr_benchmark.build import (
    add_decoys,
    add_reference_dates,
    attach_review,
    benchmark_shell,
    collapse_rows,
    measure_sources,
    merge_sources,
)
from aigr_benchmark.knowledge import measure_items
from aigr_benchmark.predictions import read_prediction_set
from aigr_benchmark.checks import Context, report_markdown, run_checks
from aigr_benchmark.sources import (
    EXPERIMENTAL_EVIDENCE,
    Annotation,
    InformationContent,
    Ontology,
    by_protein,
    iter_positive,
    pubmed_dates,
    sha256,
    uniprot_records,
    panther_assignment,
    uniprot_stream,
)

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / "projects/CAFA3_LEAKAGE"
DATA = PROJECT / "data"
BENCH_ID = "cafa3-mfo-nk"
BENCH = ROOT / "benchmarks" / BENCH_ID
PROBES = BENCH / "probes"
CACHE = ROOT / ".cache/benchmark"
CAFA_CACHE = CACHE / "cafa3"
GOA_T0 = CAFA_CACHE / "goa_uniprot_all.162.filtered.gaf.gz"
#: The release generated on t0 itself; not CAFA3's snapshot (see cafa3_analysis.py t0-snapshot).
GOA_163 = CAFA_CACHE / "goa_uniprot_all.163.filtered.gaf.gz"
GOA_T1 = CAFA_CACHE / "goa_uniprot_all.172.filtered.gaf.gz"
ONTOLOGY_RELEASE = "2017-12-01"
ONTOLOGY_URL = f"https://release.geneontology.org/{ONTOLOGY_RELEASE}/ontology/go-basic.obo"
CAFA_OBO_URL = "https://raw.githubusercontent.com/ashleyzhou972/CAFA_assessment_tool/master/precrec/go_cafa3.obo"
ROOTS = frozenset({"GO:0003674", "GO:0008150", "GO:0005575"})

app = typer.Typer(add_completion=False)


def fetch(url: str, dest: Path) -> Path:
    """Download ``url`` to ``dest`` once."""
    if not dest.exists():
        response = requests.get(url, timeout=300)
        response.raise_for_status()
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(response.content)
    return dest


def ontology_path() -> Path:
    return fetch(ONTOLOGY_URL, CACHE / "go-release" / ONTOLOGY_RELEASE / "go-basic.obo")


#: SHA-256 of go_cafa3.obo as pinned in RawSci-Bench's card (source/upstream/precrec/go_cafa3.obo).
CAFA_OBO_SHA256 = "aafba59201c3bee0105d689dc5f1bf98a6ddbf386c341c3a7cf00ec2b6fdde3d"


def cafa_obo_path() -> Path:
    """CAFA3's ontology (2016-05-31), fetched from a mutable branch, so checked against the card's hash."""
    path = fetch(CAFA_OBO_URL, CAFA_CACHE / "go_cafa3.obo")
    digest = sha256(path)
    if digest != CAFA_OBO_SHA256:
        raise ValueError(f"{path} has sha256 {digest}, not the card's {CAFA_OBO_SHA256}")
    return path


def gaf_header_date(path: Path) -> str:
    """The ``!Generated:`` (or ``!date-generated:``) line of a GAF header."""
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if not line.startswith("!"):
                break
            lowered = line.lower()
            if lowered.startswith(("!generated:", "!date-generated:", "!date:")):
                return line.split(":", 1)[1].strip()
    return "unknown"


def iter_rows(path: Path, proteins: set[str], experimental: bool) -> Iterator[Annotation]:
    """Rows on ``proteins`` (any evidence), plus every experimental row when ``experimental``."""
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.split("\t", 7)
            if f"{f[0]}:{f[1]}" in proteins or (experimental and f[6] in EXPERIMENTAL_EVIDENCE):
                yield Annotation.from_gaf_line(line)


def load_proteins() -> list[dict[str, Any]]:
    return yaml.safe_load((DATA / "cafa3-mfo-nk-proteins.yaml").read_text())["proteins"]


def load_sequences() -> dict[str, str]:
    out: dict[str, str] = {}
    current = ""
    for line in (DATA / "cafa3-mfo-nk-targets.fasta").read_text().splitlines():
        if line.startswith(">"):
            current = line[1:].split()[0]
            out[current] = ""
        else:
            out[current] += line.strip()
    return out


def panther_map(accessions: list[str]) -> tuple[dict[str, str], dict[str, str], str]:
    """Current PANTHER assignment of each target and of every reviewed member of its families, any taxon.

    Returns protein -> subfamily (or family, when UniProt gives no subfamily),
    protein -> taxon, and the UniProt release. The family queries are the ones
    the leakage analysis made; members of every subfamily are kept, so the
    homolog measure can tell a subfamily homolog from one elsewhere in the family.
    """
    rows = []
    release = "unknown"
    for start in range(0, len(accessions), 100):
        chunk = accessions[start : start + 100]
        got, release = uniprot_stream(
            " OR ".join(f"accession:{a}" for a in chunk),
            "accession,xref_panther",
            CACHE,
            f"cafa3-target-panther-{start}",
        )
        rows += got
    targets = {}
    for row in rows:
        assignment = panther_assignment(row.get("PANTHER", ""))
        if assignment:
            targets[f"UniProtKB:{row['Entry']}"] = assignment
    subfamily = dict(targets)
    taxa: dict[str, str] = {}
    for family in sorted({a.split(":")[0] for a in targets.values()}):
        members, _ = uniprot_stream(
            f"xref:panther-{family} AND reviewed:true",
            "accession,organism_id,xref_panther",
            CACHE,
            f"cafa3-family-{family}",
        )
        for row in members:
            assignment = panther_assignment(row.get("PANTHER", ""))
            if assignment and assignment.split(":")[0] == family:
                protein = f"UniProtKB:{row['Entry']}"
                subfamily.setdefault(protein, assignment)
                taxa[protein] = f"NCBITaxon:{row['Organism (ID)']}"
    return subfamily, taxa, release


def make_context(proteins: list[dict[str, Any]]) -> tuple[Context, list[dict[str, Any]]]:
    """Baseline (t0) and current (t1) annotations, ontology, IC and PANTHER homologs."""
    targets = {f"UniProtKB:{p['accession']}" for p in proteins if p["accession"]}
    ontology = Ontology.load(ontology_path())
    baseline_rows = list(iter_rows(GOA_T0, targets, experimental=True))
    current = by_protein(iter_rows(GOA_T1, targets, experimental=False))
    subfamily, taxa, uniprot_release = panther_map(sorted(t.split(":")[1] for t in targets))
    keep = targets | set(subfamily)
    experimental = defaultdict(set)
    for a in baseline_rows:
        if a.experimental and not a.negated:
            experimental[a.protein].add(a.term)
    baseline = by_protein(a for a in baseline_rows if a.protein in keep)
    ctx = Context(
        ontology=ontology,
        baseline=baseline,
        current=current,
        ic=InformationContent.from_terms(ontology, dict(experimental)),
        subfamily=subfamily,
        near_duplicate_threshold=0.8,
        cutoff="2017-02-13",
        excluded_terms=ROOTS,
        cache=CACHE,
        taxa=taxa,
    )
    sources = [
        {
            "name": "baseline_gaf",
            "url": (GOA_T0.with_name(GOA_T0.name + ".url")).read_text().strip(),
            "release": f"UniProt-GOA 162 ({gaf_header_date(GOA_T0)})",
            "sha256": (GOA_T0.with_name(GOA_T0.name + ".source.sha256")).read_text().strip(),
            "query": "rows on the CAFA3 target taxa, plus experimental rows of every taxon "
            "(projects/CAFA3_LEAKAGE/scripts/stream_goa.sh); sha256 is of the full archived file",
        },
        {
            "name": "current_gaf",
            "url": (GOA_T1.with_name(GOA_T1.name + ".url")).read_text().strip(),
            "release": f"UniProt-GOA 172 ({gaf_header_date(GOA_T1)})",
            "sha256": (GOA_T1.with_name(GOA_T1.name + ".source.sha256")).read_text().strip(),
            "query": "as baseline_gaf; used for target evidence and references (closest release to CAFA3 t1 2017-11-15)",
        },
        {
            "name": "current_ontology",
            "url": ONTOLOGY_URL,
            "release": ONTOLOGY_RELEASE,
            "sha256": sha256(ontology_path()),
        },
        {
            "name": "panther_subfamilies",
            "url": "https://rest.uniprot.org/uniprotkb/stream",
            "release": uniprot_release,
            "query": "PANTHER subfamily of each target, and reviewed members of its families in any taxon",
        },
    ]
    for name, digest in yaml.safe_load((DATA / "cafa3-mfo-nk-sources.yaml").read_text())["members"].items():
        sources.append(
            {
                "name": f"cafa3:{name}",
                "url": "https://figshare.com/articles/dataset/Supplementary_data/8135393/3",
                "sha256": digest,
            }
        )
    return ctx, sources


def target_rows(ctx: Context, protein: str, leaf: str) -> list[Annotation]:
    """t1 experimental MF rows on the protein to the CAFA3 leaf term (or an alt id of it)."""
    resolved = ctx.ontology.resolve(leaf)
    return [
        a
        for a in iter_positive(ctx.current.get(protein, []))
        if a.experimental and a.aspect == "F" and ctx.ontology.resolve(a.term) == resolved
    ]


def cafa_only_target(ctx: Context, leaf: str) -> dict[str, Any]:
    """A target CAFA3 lists but the archived t1 file has no matching experimental row for."""
    return {
        "term": {"id": leaf, "label": ctx.ontology.label(leaf) or ""},
        "aspect": "F",
        "evidence_code": "UNKNOWN",
        "reference": "CAFA3:benchmark20171115/groundtruth/leafonly_MFO.txt",
        "source": "GOA_RELEASE",
        "notes": "In CAFA3's ground truth, but no experimental MF row to this term on this "
        "protein in UniProt-GOA 172; evidence and reference unknown.",
    }


def spec() -> dict[str, Any]:
    return yaml.safe_load((BENCH / f"{BENCH_ID}-spec.yaml").read_text())


@app.command()
def build() -> None:
    """Write benchmarks/cafa3-mfo-nk/cafa3-mfo-nk.yaml from the CAFA3 ground truth."""
    s = spec()
    proteins = load_proteins()
    sequences = load_sequences()
    ctx, sources = make_context(proteins)
    records = uniprot_records((p["accession"] for p in proteins if p["accession"]), CACHE)
    all_refs = sorted(
        {
            a.reference
            for p in proteins
            if p["accession"]
            for leaf in p["groundtruth_leaf_terms"]
            for a in target_rows(ctx, f"UniProtKB:{p['accession']}", leaf)
        }
    )
    dates = pubmed_dates([r.split(":", 1)[1] for r in all_refs if r.startswith("PMID:")], CACHE)
    rng = random.Random(s["seed"])
    items = []
    unmapped = []
    for p in proteins:
        if not p["accession"]:
            unmapped.append(p["cafa3_id"])
            continue
        protein = f"UniProtKB:{p['accession']}"
        targets = []
        for leaf in p["groundtruth_leaf_terms"]:
            rows = target_rows(ctx, protein, leaf)
            if rows:
                found = collapse_rows(ctx, rows, dates)
                assert len(found) == 1, (protein, leaf, found)
                found[0]["term"] = {"id": leaf, "label": ctx.ontology.label(leaf) or ""}
                targets.append(found[0])
            else:
                targets.append(cafa_only_target(ctx, leaf))
        record = records.get(p["accession"], {})
        sequence = sequences[p["cafa3_id"]]
        item: dict[str, Any] = {
            "id": p["cafa3_id"],
            "protein": protein,
            "gene_symbol": record.get("Gene Names (primary)", ""),
            "protein_name": record.get("Protein names", "").split(" (")[0],
            "entry_name": record.get("Entry Name", ""),
            "taxon": f"NCBITaxon:{p['taxon']}",
            "sequence": sequence,
            "split": "TEST",
            "target_annotations": targets,
            "notes": f"CAFA3 {p['cafa3_id']} ({p['cafa3_source_id']}); {p['mapping']}. "
            "The sequence is CAFA3's target sequence, as the models were shown it.",
        }
        if record.get("Sequence") == sequence:
            item["sequence_version"] = int(record["Sequence version"])
        item = {k: v for k, v in item.items() if v not in ("", None)}
        attach_review(ROOT / "genes", item)
        items.append(item)
    add_reference_dates(items, CACHE)
    measure_items(ctx, s, items, probes=probes())
    add_decoys(ctx, s, items, rng)
    benchmark = benchmark_shell(s, merge_sources(sources, measure_sources(ctx)), items)
    BENCH.mkdir(parents=True, exist_ok=True)
    (BENCH / f"{BENCH_ID}.yaml").write_text(
        yaml.safe_dump(benchmark, sort_keys=False, width=100, allow_unicode=True)
    )
    n_targets = sum(len(i["target_annotations"]) for i in items)
    cafa_only = sum(1 for i in items for t in i["target_annotations"] if t["evidence_code"] == "UNKNOWN")
    typer.echo(
        f"{len(items)} items, {n_targets} targets ({cafa_only} without a matching t1 row); "
        f"unmapped CAFA3 ids: {unmapped}"
    )


def probes() -> list[dict]:
    """ExposureProbe records committed beside the benchmark."""
    return [
        p
        for path in sorted(PROBES.glob("*.jsonl"))
        for p in read_prediction_set(path, key="probes")["probes"]
    ]


@app.command()
def measure() -> None:
    """Recompute the prior-knowledge measures of the committed benchmark in place, without redrawing."""
    path = BENCH / f"{BENCH_ID}.yaml"
    benchmark = yaml.safe_load(path.read_text())
    ctx, _ = make_context(load_proteins())
    measure_items(ctx, benchmark["spec"], benchmark["items"], probes=probes())
    benchmark["sources"] = merge_sources(benchmark["sources"], measure_sources(ctx))
    path.write_text(yaml.safe_dump(benchmark, sort_keys=False, width=100, allow_unicode=True))
    typer.echo(f"measured {sum(len(i['target_annotations']) for i in benchmark['items'])} targets")


@app.command()
def check() -> None:
    """Run the aigr-benchmark checks; write the check report (YAML and Markdown)."""
    benchmark = yaml.safe_load((BENCH / f"{BENCH_ID}.yaml").read_text())
    proteins = load_proteins()
    ctx, _ = make_context(proteins)
    report = run_checks(benchmark, ctx, genes_dir=ROOT / "genes", uniprot=True)
    (BENCH / f"{BENCH_ID}-check-report.yaml").write_text(
        yaml.safe_dump(report, sort_keys=False, width=100, allow_unicode=True)
    )
    (BENCH / f"{BENCH_ID}-check-report.md").write_text(report_markdown(report))
    for row in report["summary"]:
        typer.echo(
            f"{row['check']:20s} pass {row['passed']:5d} info {row['info']:5d} "
            f"warn {row['warned']:5d} fail {row['failed']:5d}"
        )


if __name__ == "__main__":
    app()
