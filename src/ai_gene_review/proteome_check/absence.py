"""Search one proteome by sequence for every step that :mod:`.evaluate` calls ``ABSENT``.

``ABSENT`` there means that no protein of the organism is in the step's family, is an ortholog
of its exemplars in PANTHER's trees, or is annotated to its function. A diverged ortholog that
PANTHER places in another family looks the same as a gene that does not exist. This module
separates the two with a method that does not use families: phmmer of one exemplar per step
against the proteome, then phmmer of the best hit back against the exemplar's own proteome.

``RECIPROCAL``  the best hit finds the exemplar as its own best hit: a likely carrier that the
                module's selectors missed;
``ONE_WAY``     there is a hit, but it is closer to another protein of the exemplar's
                organism: a paralog, not evidence of a carrier;
``NO_HIT``      nothing at the E-value cut-off.

A ``NO_HIT`` for a short or fast-evolving protein (securin, small membrane subunits) is weak
evidence of absence; ``query_length`` is reported so that it can be read that way.

``closed_by_reciprocal_hits`` lists the failed modules that would hold if every ``RECIPROCAL``
protein counted as a carrier. Those failures are about the selectors, not the organism.
"""

from __future__ import annotations

import gzip
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from ai_gene_review.proteome_check.config import Config
from ai_gene_review.proteome_check.evaluate import Run, step_name, verdict
from ai_gene_review.proteome_check.index import download, stream_url

E_VALUE = 1e-3
#: Exemplar organisms with a back-search, in order of preference, with the proteome query.
ORGANISMS = {
    "9606": "proteome:UP000005640 AND reviewed:true",
    "559292": "proteome:UP000002311",
    "284812": "proteome:UP000002485",
    "6239": "proteome:UP000001940",
    "83333": "proteome:UP000000625",
    "160488": "proteome:UP000000556",
    "3702": "proteome:UP000006548 AND reviewed:true",
}


def fasta(dest: Path, query: str) -> Path:
    """Download one UniProt FASTA set into the cache."""
    return download(dest, stream_url(query, format="fasta", compressed="true"))


def load(path: Path, alphabet: Any) -> tuple[dict[str, Any], dict[str, str]]:
    """Return digitized sequences and descriptions keyed by bare accession."""
    import pyhmmer

    seqs: dict[str, Any] = {}
    info: dict[str, str] = {}
    text = gzip.decompress(path.read_bytes()).decode()
    # Split on line starts only: a description can contain ">" (3'->5' exonuclease).
    for record in text.removeprefix(">").split("\n>"):
        header, _, body = record.partition("\n")
        acc = header.split("|")[1]
        seqs[acc] = pyhmmer.easel.TextSequence(name=acc.encode(), sequence=body.replace("\n", "")).digitize(alphabet)
        info[acc] = header.split(" ", 1)[1]
    return seqs, info


def best_hits(queries: list, targets: list) -> dict[str, list[tuple[str, float, float]]]:
    """Top five ``(accession, E-value, query coverage)`` hits of each query."""
    import pyhmmer

    def text(x: bytes | str) -> str:
        return x.decode() if isinstance(x, bytes) else x

    out = {}
    for query, hits in zip(queries, pyhmmer.phmmer(queries, targets, E=E_VALUE, cpus=0)):
        rows = []
        for hit in hits:
            if hit.included or hit.evalue <= E_VALUE:
                ali = hit.best_domain.alignment
                rows.append((text(hit.name), hit.evalue, (ali.hmm_to - ali.hmm_from + 1) / len(query)))
        out[text(query.name)] = rows[:5]
    return out


def absent_steps(results: dict) -> dict[str, dict]:
    """Collect the ABSENT gap steps of a run, keyed by step id with the module that holds it."""
    steps: dict[str, dict] = {}
    for module in results["modules"]:
        for gap in module.get("gaps", []) if module["verdict"] == "UNSATISFIED" else []:
            for step in gap["absent"]:
                if step["tier"] != "ABSENT" or not step.get("exemplars"):
                    continue
                source = step["step"] if "#" in step["step"] else f"{module['module']}#{step['step']}"
                row = steps.setdefault(source, {"exemplars": step["exemplars"], "modules": set()})
                row["modules"].add(module["module"])
    return steps


def closed_by_hits(run: Run, rows: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Failed modules that hold once the reciprocal hits count as carriers, with the new verdict."""
    found = {row["step"].split("#")[-1]: row["modules"] for row in rows if row["call"] == "RECIPROCAL"}
    closed = []
    for module in run.result["modules"]:
        stem = module["module"]
        hits = {step for step, modules in found.items() if stem in modules}
        if module["verdict"] != "UNSATISFIED" or not hits:
            continue
        supports = run.supports[stem]
        then = verdict(run.circuits[stem], lambda a: "UNCONFIRMED" if step_name(a) in hits else supports[a].tier)
        if then != "UNSATISFIED":
            closed.append({"module": stem, "verdict_then": then})
    return closed


def search(run: Run, config: Config) -> dict[str, Any]:
    """Search both ways for the steps that ``run`` calls absent."""
    import pyhmmer

    alphabet = pyhmmer.easel.Alphabet.amino()
    organisms = {t: q for t, q in ORGANISMS.items() if t != config.taxon}
    wanted = [(config.organism_cache / f"{c.stem}.fasta.gz", c.uniprot_query) for c in config.components]
    wanted += [(config.cache / "reference" / f"{t}.fasta.gz", q) for t, q in organisms.items()]
    with ThreadPoolExecutor(4) as pool:
        paths = list(pool.map(lambda job: fasta(*job), wanted))
    own: dict[str, Any] = {}
    own_info: dict[str, str] = {}
    for path in paths[:len(config.components)]:
        seqs, info = load(path, alphabet)
        own.update(seqs)
        own_info.update(info)
    proteomes = {t: load(path, alphabet) for t, path in zip(organisms, paths[len(config.components):])}

    steps = absent_steps(run.result)
    chosen: dict[str, tuple[str, str]] = {}
    unsearched = []
    for source, row in sorted(steps.items()):
        pairs = [(e.split(" [")[1].rstrip("]"), e.split(" [")[0].split("-")[0]) for e in row["exemplars"]]
        usable = [(t, a) for t in organisms for x, a in pairs if x == t and a in proteomes[t][0]]
        if usable:
            chosen[source] = usable[0]
        else:
            unsearched.append(source)

    queries = {acc: proteomes[t][0][acc] for t, acc in chosen.values()}
    forward = best_hits(list(queries.values()), list(own.values()))
    back_queries: dict[str, set[str]] = defaultdict(set)
    for taxon, acc in chosen.values():
        if forward[acc]:
            back_queries[taxon].add(forward[acc][0][0])
    backward = {t: best_hits([own[a] for a in sorted(accs)], list(proteomes[t][0].values()))
                for t, accs in back_queries.items()}

    rows = []
    for source, (taxon, acc) in chosen.items():
        row = {"step": source, "modules": sorted(steps[source]["modules"]), "exemplar": f"{acc} [{taxon}]",
               "exemplar_name": proteomes[taxon][1][acc].split(" OS=")[0], "query_length": len(queries[acc])}
        if not forward[acc]:
            row["call"] = "NO_HIT"
        else:
            hit, evalue, coverage = forward[acc][0]
            back = backward[taxon][hit]
            row["call"] = "RECIPROCAL" if back and back[0][0] == acc else "ONE_WAY"
            gene = own_info[hit].partition(" GN=")[2].split(" ")[0]
            row["best_hit"] = {"accession": hit, "gene": gene, "name": own_info[hit].split(" OS=")[0],
                               "e_value": float(f"{evalue:.2g}"), "query_coverage": round(coverage, 2)}
            if back:
                row["back_hit"] = {"accession": back[0][0], "name": proteomes[taxon][1][back[0][0]].split(" OS=")[0]}
        rows.append(row)
    summary = dict(Counter(r["call"] for r in rows))
    return {"e_value": E_VALUE, "summary": summary, "closed_by_reciprocal_hits": closed_by_hits(run, rows),
            "steps": rows, "not_searched": unsearched}
