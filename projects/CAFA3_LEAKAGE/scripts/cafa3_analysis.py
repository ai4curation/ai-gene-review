"""Leakage analysis of the CAFA3 MFO no-knowledge benchmark.

Commands:

- ``sample``: reconstruct RawSci-Bench's 40-protein draw (``random.Random(20261123)
  .sample`` over the 454 targets sorted by id, as in ``rawbench.sample_records``).
  RawSci-Bench publishes only anonymous unit ids (u001-u040); the draw is
  verified by rebuilding their prompts and matching the published
  ``prompts_sha256`` in ``checks.json``.
- ``baselines``: CAFA protein-centric F-max (full mode) of lookup predictors that
  read no sequence: CAFA3's naive frequency baseline, the t0 non-experimental
  annotations, t0 experimental annotations of PANTHER-subfamily homologs, and
  current UniProt GO lines. The scorer is checked against CAFA3's published
  naive F-max (0.327).
- ``unisave``: for targets whose label appears in current UniProt comment text,
  the first entry version (UniSave) carrying it, by binary search.
- ``summary``: per-target leakage table and counts.
- ``t0-snapshot``: why release 163 shows experimental rows on "no-knowledge"
  targets: compare releases 162 and 163 row by row.

Usage::

    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_analysis.py sample
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_analysis.py baselines
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_analysis.py unisave
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_analysis.py summary
"""

from __future__ import annotations

import gzip
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import requests
import typer
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cafa3_benchmark import (  # noqa: E402
    BENCH,
    BENCH_ID,
    CACHE,
    DATA,
    GOA_163,
    GOA_T0,
    GOA_T1,
    gaf_header_date,
    ontology_path,
    cafa_obo_path,
    iter_rows,
    load_proteins,
    load_sequences,
    make_context,
)

from aigr_benchmark.sources import CAFA_EVIDENCE, Annotation, EXPERIMENTAL_EVIDENCE, Ontology, pubmed_dates, uniprot_entry  # noqa: E402

MF_ROOT = "GO:0003674"
SEED = 20261123
SAMPLE = 40
UNISAVE = "https://rest.uniprot.org/unisave"
T0 = "2017-02-13"
CC_BLOCK = re.compile(r"^CC   (.*)$", re.M)

app = typer.Typer(add_completion=False)


def propagate(onto: Ontology, terms: dict[str, float]) -> dict[str, float]:
    """Propagate scores to MF ancestors (max over descendants), dropping the root.

    >>> o = Ontology(parents={"GO:0003674": set(), "A": {"GO:0003674"}, "B": {"A"}},
    ...              namespaces={k: "molecular_function" for k in ["GO:0003674", "A", "B"]})
    >>> propagate(o, {"B": 0.5})
    {'A': 0.5, 'B': 0.5}
    """
    out: dict[str, float] = {}
    for term, score in terms.items():
        resolved = onto.resolve(term)
        if onto.aspect(resolved) != "F":
            continue
        for anc in onto.ancestors(resolved):
            if anc != MF_ROOT and onto.aspect(anc) == "F":
                out[anc] = max(out.get(anc, 0.0), score)
    return dict(sorted(out.items()))


def fmax(
    onto: Ontology, truth: dict[str, set[str]], predictions: dict[str, dict[str, float]]
) -> tuple[float, float, float]:
    """CAFA protein-centric F-max, full mode: recall averaged over every benchmark protein.

    Returns (F-max, threshold, coverage at that threshold).

    >>> o = Ontology(parents={"GO:0003674": set(), "A": {"GO:0003674"}, "B": {"A"}},
    ...              namespaces={k: "molecular_function" for k in ["GO:0003674", "A", "B"]})
    >>> fmax(o, {"p": {"B"}, "q": {"A"}}, {"p": {"B": 1.0}})
    (0.6667, 0.01, 0.5)
    """
    true = {p: set(propagate(onto, {t: 1.0 for t in terms})) for p, terms in truth.items()}
    pred = {p: propagate(onto, s) for p, s in predictions.items() if p in true}
    best = (0.0, 0.0, 0.0)
    for step in range(1, 101):
        tau = step / 100
        precisions, recalls = [], []
        for protein, terms in true.items():
            called = {t for t, s in pred.get(protein, {}).items() if s >= tau}
            hit = len(called & terms)
            if called:
                precisions.append(hit / len(called))
            recalls.append(hit / len(terms) if terms else 0.0)
        if not precisions:
            continue
        p = sum(precisions) / len(precisions)
        r = sum(recalls) / len(recalls)
        f = round(2 * p * r / (p + r), 4) if p + r else 0.0
        if f > best[0]:  # strict: ties keep the lowest threshold
            best = (f, tau, round(len(precisions) / len(true), 4))
    return best


def truth_by_protein() -> dict[str, set[str]]:
    return {
        f"UniProtKB:{p['accession']}": set(p["groundtruth_leaf_terms"])
        for p in load_proteins()
        if p["accession"]
    }


def sample_ids() -> list[str]:
    ids = sorted(p["cafa3_id"] for p in load_proteins())
    return sorted(random.Random(SEED).sample(ids, SAMPLE))


RAWSCI = DATA / "rawsci-bench"
FINAL = (
    "Answer from the information given. Do not use tools, code or the internet. "
    "Write your answer below the ANSWER: line. End your response there or follow "
    "the answer with a line containing only END.\nANSWER:"
)


def rawsci_prompts(card: dict[str, Any], sequences: list[str]) -> list[dict[str, str]]:
    """RawSci-Bench's prompts for one draw (rawbench.make_bundle for a direct, structured,
    single-observation card): a record view with the sequence and a metadata view without it."""
    rows = []
    for index, sequence in enumerate(sequences, 1):
        unit = f"u{index:03d}"
        prefix = f"Unit {unit}: {card['unit']}\nContext: {card['context']}\n\n"
        suffix = f"Question: {card['question_text']}\n{card['target']['instructions']}\n{FINAL}"
        for view in ("record", "metadata"):
            body = "\n\n".join([f"Amino acid sequence\n{sequence}", suffix]) if view == "record" else suffix
            rows.append({"task_id": card["id"], "version": card["version"], "view": view,
                         "item_id": unit, "prompt": prefix + body})
    return rows


@app.command()
def sample() -> None:
    """Reconstruct RawSci-Bench's 40-unit draw and verify it against their published hashes."""
    import hashlib
    import json

    cafa = Ontology.load(cafa_obo_path())
    proteins = load_proteins()
    missing = sorted(
        p["cafa3_id"]
        for p in proteins
        if any(cafa.resolve(t) not in cafa.names for t in p["groundtruth_leaf_terms"])
    )
    chosen = sample_ids()
    card = json.loads((RAWSCI / "card.json").read_text())
    checks = json.loads((RAWSCI / "checks.json").read_text())
    sequences = load_sequences()
    rows = rawsci_prompts(card, [sequences[i] for i in chosen])
    raw = "".join(json.dumps(r, ensure_ascii=False, allow_nan=False, sort_keys=True) + "\n" for r in rows)
    digest = hashlib.sha256(raw.encode()).hexdigest()
    tokens = round(max(len(r["prompt"]) for r in rows) / 3.5, 3)
    by_id = {p["cafa3_id"]: p for p in proteins}
    record = {
        "method": "random.Random(20261123).sample(sorted CAFA3 target ids, 40), as rawbench.sample_records; "
        "units u001-u040 in sorted id order, as rawbench.make_bundle",
        "verification": {
            "prompts_sha256_rebuilt": digest,
            "prompts_sha256_published": checks["prompts_sha256"],
            "max_estimated_tokens_rebuilt": tokens,
            "max_estimated_tokens_published": checks["max_estimated_tokens"],
            "exact_match": digest == checks["prompts_sha256"],
            "card_constraint": "Twelve cohort proteins have at least one key term missing from the released "
            "ontology, and the fixed sample contains none of them.",
            "proteins_with_term_missing_from_go_cafa3_obo": missing,
            "sample_overlap_with_those": sorted(set(chosen) & set(missing)),
        },
        "units": {f"u{i:03d}": {"cafa3_id": c, "accession": by_id[c]["accession"]} for i, c in enumerate(chosen, 1)},
    }
    (DATA / "rawsci-sample.yaml").write_text(yaml.safe_dump(record, sort_keys=False))
    typer.echo(f"prompts sha256 match: {digest == checks['prompts_sha256']}; {len(missing)} proteins with missing terms")


def uniprot_go_lines(accession: str) -> list[tuple[str, str]]:
    """(GO id, evidence code) of the current UniProt entry's MF DR GO lines."""
    out = []
    for line in uniprot_entry(accession, CACHE).splitlines():
        if line.startswith("DR   GO; ") and "; F:" in line:
            parts = [x.strip() for x in line[5:].split(";")]
            out.append((parts[1], parts[3].split(":")[0]))
    return out


@app.command()
def baselines() -> None:
    """F-max of sequence-free lookup predictors on all 454 targets and on the candidate sample."""
    cafa = Ontology.load(cafa_obo_path())
    proteins = load_proteins()
    truth = truth_by_protein()
    ctx, _ = make_context(proteins)
    by_cafa = {p["cafa3_id"]: f"UniProtKB:{p['accession']}" for p in proteins if p["accession"]}
    # CAFA3 naive: term frequency among t0 experimentally annotated MF proteins.
    counts: Counter[str] = Counter()
    n = 0
    # ctx.baseline holds only targets and homologs, so count over every t0 experimental row.
    allexp: dict[str, set[str]] = defaultdict(set)
    for a in iter_rows(GOA_T0, set(), experimental=True):
        if not a.negated and a.aspect == "F":
            allexp[a.protein].add(a.term)
    for terms in allexp.values():
        n += 1
        for t in propagate(cafa, {x: 1.0 for x in terms}):
            counts[t] += 1
    naive = {t: round(c / n, 2) for t, c in counts.items() if c / n >= 0.01}
    predictors: dict[str, dict[str, dict[str, float]]] = {
        "naive_t0_frequency": {p: dict(naive) for p in truth},
        "t0_nonexperimental_on_target": {},
        "t0_experimental_on_panther_homologs": {},
        "current_uniprot_go_nonexperimental": {},
        "current_uniprot_go_all": {},
    }
    for protein in truth:
        rows = ctx.baseline.get(protein, [])
        predictors["t0_nonexperimental_on_target"][protein] = {
            a.term: 1.0 for a in rows if not a.experimental and not a.negated and a.aspect == "F"
        }
        homolog_terms = {
            a.term
            for member in ctx.family_members(protein)
            if member.protein != protein and member.panther == ctx.panther_of(protein)
            and ":SF" in member.panther
            for a in ctx.baseline.get(member.protein, [])
            if a.experimental and not a.negated and a.aspect == "F"
        }
        predictors["t0_experimental_on_panther_homologs"][protein] = {t: 1.0 for t in homolog_terms}
        lines = uniprot_go_lines(protein.split(":")[1])
        experimental_codes = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "TAS", "IC", "HTP", "HDA", "HMP", "HGI", "HEP"}
        predictors["current_uniprot_go_nonexperimental"][protein] = {
            t: 1.0 for t, code in lines if code not in experimental_codes
        }
        predictors["current_uniprot_go_all"][protein] = {t: 1.0 for t, _ in lines}
    def union(*names: str) -> dict[str, dict[str, float]]:
        out: dict[str, dict[str, float]] = {}
        for protein in truth:
            merged: dict[str, float] = {}
            for name in names:
                for term, value in predictors[name].get(protein, {}).items():
                    merged[term] = max(merged.get(term, 0.0), value)
            out[protein] = merged
        return out

    predictors["t0_nonexperimental_plus_naive"] = union("t0_nonexperimental_on_target", "naive_t0_frequency")
    predictors["t0_nonexperimental_homologs_plus_naive"] = union(
        "t0_nonexperimental_on_target", "t0_experimental_on_panther_homologs", "naive_t0_frequency"
    )
    predictors["current_uniprot_go_all_plus_naive"] = union("current_uniprot_go_all", "naive_t0_frequency")
    chosen = {by_cafa[i] for i in sample_ids() if i in by_cafa}
    results = {}
    for name, preds in predictors.items():
        full = fmax(cafa, truth, preds)
        sub = fmax(cafa, {p: t for p, t in truth.items() if p in chosen}, preds)
        results[name] = {
            "all_454": {"fmax": full[0], "threshold": full[1], "coverage": full[2]},
            "candidate_sample_40": {"fmax": sub[0], "threshold": sub[1], "coverage": sub[2]},
        }
        typer.echo(f"{name:40s} all {full[0]:.3f} (cov {full[2]:.2f})  sample {sub[0]:.3f} (cov {sub[2]:.2f})")
    (DATA / "lookup-baselines.yaml").write_text(
        yaml.safe_dump(
            {
                "scorer": "CAFA protein-centric F-max, full mode, propagated through go_cafa3.obo "
                "(2016-05-31); thresholds 0.01-1.00",
                "naive_training_proteins": n,
                "results": results,
            },
            sort_keys=False,
        )
    )


def unisave_versions(accession: str) -> list[dict[str, Any]]:
    path = CACHE / "cafa3" / "unisave" / f"{accession}.json"
    if not path.exists():
        response = requests.get(f"{UNISAVE}/{accession}", params={"format": "json"}, timeout=120)
        response.raise_for_status()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(response.text)
    data = yaml.safe_load(path.read_text())
    return sorted(data["results"], key=lambda r: r["entryVersion"])


def unisave_text(accession: str, version: int) -> str:
    path = CACHE / "cafa3" / "unisave" / f"{accession}.{version}.txt"
    if not path.exists():
        for attempt in range(5):
            response = requests.get(
                f"{UNISAVE}/{accession}", params={"format": "txt", "versions": version}, timeout=120
            )
            if response.status_code in (429, 500, 502, 503):
                time.sleep(2 ** attempt)
                continue
            response.raise_for_status()
            break
        path.write_text(response.text)
        time.sleep(0.2)
    return path.read_text()


def comment_text(entry: str) -> str:
    return re.sub(r"\s+", " ", " ".join(CC_BLOCK.findall(entry))).lower()


def first_version_with(accession: str, needle: str) -> dict[str, Any] | None:
    """Earliest UniSave version whose CC text contains ``needle`` (binary search; assumes it stays)."""
    versions = unisave_versions(accession)
    lo, hi = 0, len(versions) - 1
    if needle not in comment_text(unisave_text(accession, versions[hi]["entryVersion"])):
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if needle in comment_text(unisave_text(accession, versions[mid]["entryVersion"])):
            hi = mid
        else:
            lo = mid + 1
    v = versions[lo]
    return {"entry_version": v["entryVersion"], "first_release_date": v["firstReleaseDate"]}


def iso(date_text: str) -> str:
    """UniSave date (04-Nov-2026) to ISO.

    >>> iso("04-Nov-2026")
    '2026-11-04'
    """
    return time.strftime("%Y-%m-%d", time.strptime(date_text, "%d-%b-%Y"))


@app.command()
def unisave() -> None:
    """First appearance of each target label in UniProt comment text."""
    report = yaml.safe_load((BENCH / f"{BENCH_ID}-check-report.yaml").read_text())
    benchmark = yaml.safe_load((BENCH / f"{BENCH_ID}.yaml").read_text())
    items = {i["id"]: i for i in benchmark["items"]}
    hits = [
        r
        for r in report["results"]
        if r["check"] == "uniprot_leakage" and r["status"] == "WARN"
    ]
    out = []
    for r in hits:
        item = items[r["item_id"]]
        label = next(t["term"]["label"] for t in item["target_annotations"] if t["term"]["id"] == r["term_id"])
        acc = item["protein"].split(":")[1]
        first = first_version_with(acc, label.lower())
        row = {"item_id": r["item_id"], "accession": acc, "term": r["term_id"], "label": label}
        if first:
            row |= first
            when = iso(first["first_release_date"])
            row["first_release_iso"] = when
            row["before_cafa3_t0"] = when < T0
        out.append(row)
        typer.echo(f"{acc} {label}: {row.get('first_release_iso')}")
    (DATA / "uniprot-text-first-appearance.yaml").write_text(
        yaml.safe_dump({"source": UNISAVE, "cafa3_t0": T0, "hits": out}, sort_keys=False, width=120)
    )


def statuses(report: dict[str, Any]) -> dict[tuple[str, str, str], list[dict[str, Any]]]:
    """Check results keyed by (check, item, term)."""
    out: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for r in report["results"]:
        out[(r["check"], r.get("item_id") or "", r.get("term_id") or "")].append(r)
    return out


def flagged(index: dict, check: str, item: str, term: str, status: str = "WARN") -> bool:
    return any(r["status"] == status for r in index.get((check, item, term), []))


def attribute(row: dict[str, Any]) -> str:
    """First leakage route that explains a target, in order of how early the knowledge was public.

    >>> attribute({"prior_prediction": True})
    'predicted on the protein at t0 (IEA/IBA/ISS)'
    >>> attribute({"prior_prediction": False, "homolog": False, "paper_before_t0": False,
    ...            "uniprot_go_now": True})
    'in UniProt GO lines today only'
    """
    if row.get("prior_prediction"):
        return "predicted on the protein at t0 (IEA/IBA/ISS)"
    if row.get("homolog"):
        return "experimental on a PANTHER-subfamily homolog at t0"
    if row.get("paper_before_t0"):
        return "supporting paper published before t0"
    if row.get("uniprot_go_now"):
        return "in UniProt GO lines today only"
    return "none of these"


@app.command()
def summary() -> None:
    """Per-target leakage attribution, and the tables page."""
    benchmark = yaml.safe_load((BENCH / f"{BENCH_ID}.yaml").read_text())
    report = yaml.safe_load((BENCH / f"{BENCH_ID}-check-report.yaml").read_text())
    studied = {p["cafa3_id"]: p for p in yaml.safe_load((DATA / "cafa3-mfo-nk-studied.yaml").read_text())["proteins"]}
    first_text = {
        (h["item_id"], h["term"]): h
        for h in yaml.safe_load((DATA / "uniprot-text-first-appearance.yaml").read_text())["hits"]
    }
    sample = yaml.safe_load((DATA / "rawsci-sample.yaml").read_text())["units"]
    in_sample = {u["cafa3_id"]: unit for unit, u in sample.items()}
    probes: dict[str, dict[str, Any]] = {}
    for path in sorted(DATA.glob("probe-results-*.yaml")):
        res = yaml.safe_load(path.read_text())
        model = res["models"][0]
        for row in res["identity_rows"]:
            if row["condition"] == "real":
                probes.setdefault(row["item_id"], {})[model] = row
    index = statuses(report)
    rows = []
    for item in benchmark["items"]:
        for t in item["target_annotations"]:
            term = t["term"]["id"]
            iid = item["id"]
            text = first_text.get((iid, term))
            ref_date = t.get("reference_date")
            row = {
                "item_id": iid,
                "unit": in_sample.get(iid),
                "accession": item["protein"].split(":")[1],
                "term": term,
                "label": t["term"]["label"],
                "evidence": t["evidence_code"],
                "reference": t["reference"],
                "reference_date": ref_date,
                "novel_at_t0": flagged(index, "novelty", iid, term, "PASS"),
                "prior_prediction": flagged(index, "prior_prediction", iid, term),
                "homolog": flagged(index, "homolog_leakage", iid, term),
                "paper_before_t0": bool(ref_date and ref_date < T0),
                "uniprot_go_now": flagged(index, "uniprot_leakage", iid, term, "INFO"),
                "label_in_uniprot_text_now": flagged(index, "uniprot_leakage", iid, term),
                "label_in_text_before_t0": bool(text and text.get("before_cafa3_t0")),
                "name_gives_label": flagged(index, "header_leakage", iid, term),
                "protein_binding": term == "GO:0005515",
            }
            row["route"] = attribute(row)
            rows.append(row)

    def tally(subset: list[dict[str, Any]]) -> dict[str, Any]:
        n = len(subset)
        keys = ["novel_at_t0", "prior_prediction", "homolog", "paper_before_t0", "uniprot_go_now",
                "label_in_uniprot_text_now", "label_in_text_before_t0", "name_gives_label", "protein_binding"]
        out: dict[str, Any] = {"targets": n, "proteins": len({r["item_id"] for r in subset})}
        out |= {k: sum(1 for r in subset if r[k]) for k in keys}
        out["easy_at_t0"] = sum(1 for r in subset if r["prior_prediction"] or r["homolog"])
        out["routes"] = dict(Counter(r["route"] for r in subset).most_common())
        years = Counter(r["reference_date"][:4] if r["reference_date"] else "unknown" for r in subset)
        out["reference_years"] = dict(sorted(years.items()))
        return out

    sample_rows = [r for r in rows if r["unit"]]
    summary_out = {"all_454": tally(rows), "rawsci_40": tally(sample_rows)}
    (DATA / "leakage-summary.yaml").write_text(
        yaml.safe_dump({"summary": summary_out, "targets": rows}, sort_keys=False, width=120, allow_unicode=True)
    )
    typer.echo(yaml.safe_dump(summary_out, sort_keys=False))

    models = sorted({m for v in probes.values() for m in v})
    lines = [
        "---",
        'title: "CAFA3 MFO no-knowledge: the RawSci-Bench sample"',
        "autolink_gene_symbols: false",
        "---",
        "",
        "# CAFA3 MFO no-knowledge: the RawSci-Bench sample",
        "",
        "Generated by `projects/CAFA3_LEAKAGE/scripts/cafa3_analysis.py summary`; do not edit by hand.",
        "Back to the [project page](../CAFA3_LEAKAGE.md).",
        "",
        "## The 40 proteins RawSci-Bench sampled",
        "",
        "Units are RawSci-Bench's anonymous ids, matched by rebuilding their prompts (see the project page).",
        "Papers: PubMed records NCBI links to the gene (gene2pubmed). Exp GO: current experimental GO",
        "annotations in QuickGO (EXP and descendants, TAS, IC), all aspects / MF. Recalled: the blind",
        "`function` probe named the protein (EXACT) or shared a name token (PARTIAL), from the sequence alone.",
        "CAFA3 targets are separated by semicolons (GO labels contain commas).",
        "At t0: targets already predicted on the protein (IEA/IBA/ISS) or experimental on a PANTHER-subfamily",
        "homolog in UniProt-GOA on 2017-02-13, out of the protein's CAFA3 targets.",
        "",
        "| unit | CAFA3 id | UniProtKB | organism | protein | gene | papers | exp GO (all/MF) | CAFA3 targets | at t0 | "
        + " | ".join(f"recalled ({m})" for m in models) + " |",
        "|" + "---|" * (10 + len(models)),
    ]
    items = {i["id"]: i for i in benchmark["items"]}
    for unit, u in sample.items():
        cid = u["cafa3_id"]
        st = studied.get(cid, {})
        item = items.get(cid)
        targets = "; ".join(f"{t['term']['label']}" for t in item["target_annotations"]) if item else ""
        recalled = [probes.get(cid, {}).get(m, {}).get("name_match", "") for m in models]
        mine = [r for r in rows if r["item_id"] == cid]
        easy = sum(1 for r in mine if r["prior_prediction"] or r["homolog"])
        lines.append(
            f"| {unit} | {cid} | {u['accession'] or ''} | {st.get('organism', '').split(' (')[0]} | "
            f"{st.get('protein_name', '')} | {st.get('gene') or ''} | {st.get('gene2pubmed', '')} | "
            f"{st.get('quickgo_experimental_all', '')}/{st.get('quickgo_experimental_mf', '')} | {targets} | {easy}/{len(mine)} | "
            + " | ".join(recalled) + " |"
        )
    organisms = Counter(p.get("organism", "(entry deleted from UniProtKB)").split(" (")[0] for p in studied.values())
    lines += ["", "## All 454 targets by organism", "", "| organism | proteins |", "|---|---|"]
    lines += [f"| {o} | {n} |" for o, n in organisms.most_common()]
    (DATA.parent / "tables.md").write_text("\n".join(lines) + "\n")


RELEASE_162_GENERATED = "2017-01-16"
#: GO release on the eve of t0, and its per-MOD GAF for each target taxon with one.
GO_RELEASE_BEFORE_T0 = "2017-02-01"
MOD_GAFS = {"9606": "goa_human", "10090": "mgi", "10116": "rgd", "3702": "tair", "44689": "dictybase", "7227": "fb"}


def mod_keys(f: list[str]) -> set[tuple[str, str, str, str]]:
    """Match keys of a GAF row: (symbol or id, term, any reference id, evidence).

    MOD files list their own reference ids next to the PMID, so any shared id matches.

    >>> sorted(mod_keys(["MGI", "MGI:1", "Abc", "", "GO:1", "MGI:MGI:9|PMID:5", "IDA"]))[0]
    ('MGI:1', 'GO:1', 'MGI:MGI:9', 'IDA')
    """
    return {(name, f[4], ref, f[6]) for name in (f[2].lower(), f[1]) for ref in f[5].split("|")}


def mod_index() -> dict[str, set[tuple[str, str, str, str]]]:
    """Match keys of every row in the GO release's MOD files, per taxon."""
    from cafa3_benchmark import fetch

    out = {}
    for taxon, name in MOD_GAFS.items():
        url = f"https://release.geneontology.org/{GO_RELEASE_BEFORE_T0}/annotations/{name}.gaf.gz"
        path = fetch(url, CACHE / "go-release" / GO_RELEASE_BEFORE_T0 / f"{name}.gaf.gz")
        keys: set[tuple[str, str, str, str]] = set()
        with gzip.open(path, "rt") as handle:
            for line in handle:
                if not line.startswith("!"):
                    keys |= mod_keys(line.split("\t"))
        out[taxon] = keys
    return out


def mod_control(index: dict[str, set], n: int = 200) -> dict[str, dict[str, float | int]]:
    """Positive control: share of release-163 CAFA-code rows dated before 2017 that the matcher finds.

    Reported per taxon and assigning source (MOD files carry neither UniProt's nor
    every group's rows), so a negative can be read against the control for its own
    source. A stratum with no rows reports n=0 and no rate.
    """
    rows: dict[tuple[str, str], list[list[str]]] = defaultdict(list)
    with gzip.open(GOA_163, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.split("\t")
            taxon = f[12].split("|")[0].removeprefix("taxon:")
            if taxon in index and f[6] in CAFA_EVIDENCE and f[13] < "20170101":
                rows[(taxon, f[14])].append(f)
    rng = random.Random(SEED)
    out: dict[str, dict[str, float | int]] = {}
    for (taxon, source), found_rows in sorted(rows.items()):
        picked = rng.sample(found_rows, min(n, len(found_rows)))
        hits = sum(bool(mod_keys(f) & index[taxon]) for f in picked)
        out[f"{MOD_GAFS[taxon]}/{source}"] = {"n": len(picked), "found": round(hits / len(picked), 3) if picked else None}
    return out


def ftp_listing(url: str) -> str:
    """Last-Modified header of an archived file, captured at run time."""
    response = requests.head(url, timeout=60)
    response.raise_for_status()
    return response.headers.get("Last-Modified", "unknown")


@app.command("t0-snapshot")
def t0_snapshot(baseline: Path = GOA_T0) -> None:
    """Experimental rows on the 454 targets in release 163 (generated on t0) vs 162 (public on t0).

    Rows are those aigr-benchmark counts as experimental. A row with an evidence
    code CAFA3 did not count (EXP, IDA, IPI, IMP, IGI, IEP, TAS, IC) is its own
    cause. Each CAFA3-code row absent from 162 is split by its GAF date: stamped
    before 162 was generated (curated earlier, reached UniProt-GOA late) or after.
    The other candidate causes are counted too: NOT rows, TAS/IC rows and bare
    protein-binding IPI rows.
    """
    onto = Ontology.load(ontology_path())
    proteins = load_proteins()
    acc = {f"UniProtKB:{p['accession']}": p for p in proteins}
    sample = {u["cafa3_id"]: unit for unit, u in yaml.safe_load((DATA / "rawsci-sample.yaml").read_text())["units"].items()}

    def experimental(path: Path) -> list[Any]:
        return [a for a in iter_rows(path, set(acc), experimental=False) if a.evidence in EXPERIMENTAL_EVIDENCE]

    key = lambda a: (a.protein, a.term, a.reference, a.evidence, a.qualifier, a.negated, a.assigned_by)  # noqa: E731
    in162 = {key(a) for a in experimental(baseline)}
    in172 = {key(a) for a in experimental(GOA_T1)}
    mods = mod_index()
    raw163: dict[tuple, list[str]] = {}
    with gzip.open(GOA_163, "rt") as handle:
        for line in handle:
            f = line.rstrip("\n").split("\t")
            if not line.startswith("!") and f"{f[0]}:{f[1]}" in acc:
                raw163[key(Annotation.from_gaf_line(line))] = f
    rows163 = experimental(GOA_163)
    dates = pubmed_dates([a.reference.split(":", 1)[1] for a in rows163 if a.reference.startswith("PMID:")], CACHE)
    gaf_iso = lambda d: f"{d[:4]}-{d[4:6]}-{d[6:]}"  # noqa: E731
    out_rows = []
    for a in rows163:
        stamped = gaf_iso(a.date)
        out_rows.append(
            {
                "cafa3_id": acc[a.protein]["cafa3_id"],
                "protein": a.protein,
                "term": a.term,
                "aspect": a.aspect,
                "evidence": a.evidence,
                "reference": a.reference,
                "reference_date": dates.get(a.reference.split(":", 1)[1]) if a.reference.startswith("PMID:") else None,
                "assigned_by": a.assigned_by,
                "gaf_date": stamped,
                "negated": a.negated,
                "in_release_162": key(a) in in162,
                "in_release_172": key(a) in in172,
                "in_go_release_mod_file": (
                    bool(mod_keys(raw163[key(a)]) & mods[acc[a.protein]["taxon"]])
                    if acc[a.protein]["taxon"] in mods
                    else None
                ),
                "cause": (
                    f"not a CAFA3 evidence code ({a.evidence}); counted by aigr-benchmark"
                    if a.evidence not in CAFA_EVIDENCE
                    else "in release 162"
                    if key(a) in in162
                    else "first in 163; GAF date before release 162 was generated (late arrival)"
                    if stamped < RELEASE_162_GENERATED
                    else "first in 163; curated after release 162 was generated"
                ),
            }
        )
    targets = []
    for protein, p in acc.items():
        mine = [r for r in out_rows if r["protein"] == protein and not r["negated"]]
        for leaf in p["groundtruth_leaf_terms"]:
            hits = [r for r in mine if leaf in onto.ancestors(onto.resolve(r["term"]))]
            if hits:
                targets.append({"cafa3_id": p["cafa3_id"], "term": leaf, "causes": sorted({r["cause"] for r in hits})})

    def tally(rows: list[dict[str, Any]], tgts: list[dict[str, Any]], cause: str) -> dict[str, int]:
        r = [x for x in rows if x["cause"] == cause]
        t = [x for x in tgts if cause in x["causes"]]
        return {"rows": len(r), "proteins_with_rows": len({x["cafa3_id"] for x in r}),
                "targets_implied": len(t), "proteins_with_targets": len({x["cafa3_id"] for x in t})}

    causes = sorted({r["cause"] for r in out_rows})
    breakdown = {c: tally(out_rows, targets, c) for c in causes}
    other = {
        "NOT rows": sum(r["negated"] for r in out_rows),
        "TAS or IC rows": sum(r["evidence"] in ("TAS", "IC") for r in out_rows),
        "IPI rows to GO:0005515 protein binding": sum(r["evidence"] == "IPI" and r["term"] == "GO:0005515" for r in out_rows),
        "rows by source": dict(Counter(r["assigned_by"] for r in out_rows).most_common()),
        "rows by aspect": dict(Counter(r["aspect"] for r in out_rows).most_common()),
        "rows whose paper was published before t0": sum(bool(r["reference_date"] and r["reference_date"] < T0) for r in out_rows),
        "rows whose paper was published before release 162": sum(
            bool(r["reference_date"] and r["reference_date"] < RELEASE_162_GENERATED) for r in out_rows
        ),
    }
    cafa_rows = [r for r in out_rows if r["evidence"] in CAFA_EVIDENCE and not r["in_release_162"]]
    other["CAFA-code rows first in 163 that are unchanged in 172 (t1)"] = sum(r["in_release_172"] for r in cafa_rows)
    in_mod = [r for r in cafa_rows if r["in_go_release_mod_file"]]
    other["CAFA-code rows absent from 162 but in a GO 2017-02-01 MOD file"] = {
        "rows": len(in_mod),
        "proteins": sorted({r["cafa3_id"] for r in in_mod}),
        "targets_implied": sum(1 for t in targets if any(
            r["cafa3_id"] == t["cafa3_id"] and t["term"] in onto.ancestors(onto.resolve(r["term"])) for r in in_mod)),
        "sources": dict(Counter(r["assigned_by"] for r in in_mod)),
        "matcher_positive_control": mod_control(mods),
    }
    affected = sorted({r["cafa3_id"] for r in out_rows})
    record = {
        "go_release_mod_files": {"release": GO_RELEASE_BEFORE_T0, "files": sorted(MOD_GAFS.values())},
        "releases": {
            "162": {
                "path": str(baseline.name),
                "generated": gaf_header_date(baseline),
                "ftp_last_modified": ftp_listing(GOA_T0.with_name(GOA_T0.name + ".url").read_text().strip()),
            },
            "163": {
                "path": str(GOA_163.name),
                "generated": gaf_header_date(GOA_163),
                "ftp_last_modified": ftp_listing(GOA_163.with_name(GOA_163.name + ".url").read_text().strip()),
            },
            "172": {"path": str(GOA_T1.name), "generated": gaf_header_date(GOA_T1)},
        },
        "experimental_rows_on_targets": {"release_162": len(in162), "release_163": len(rows163)},
        "breakdown_by_cause": breakdown,
        "other_candidate_causes": other,
        "proteins_with_any_163_experimental_row": [
            {"cafa3_id": c, "accession": next(r["protein"] for r in out_rows if r["cafa3_id"] == c).split(":")[1],
             "rawsci_unit": sample.get(c), "rows": sum(r["cafa3_id"] == c for r in out_rows),
             "targets_implied": sum(t["cafa3_id"] == c for t in targets),
             "aspects": "".join(sorted({r["aspect"] for r in out_rows if r["cafa3_id"] == c}))}
            for c in affected
        ],
        "targets": targets,
        "rows": out_rows,
    }
    (DATA / "cafa3-t0-snapshot.yaml").write_text(yaml.safe_dump(record, sort_keys=False, width=120))
    typer.echo(yaml.safe_dump({k: record[k] for k in ("experimental_rows_on_targets", "breakdown_by_cause", "other_candidate_causes")}, sort_keys=False))
    typer.echo(f"{len(affected)} proteins; {len(targets)} targets; RawSci units: {sorted(u for c in affected if (u := sample.get(c)))}")


if __name__ == "__main__":
    app()
