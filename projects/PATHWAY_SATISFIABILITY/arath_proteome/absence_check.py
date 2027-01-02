#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyhmmer>=0.11", "pyyaml"]
# ///
"""Search the Arabidopsis proteome for every step ``proteome_check.py`` calls ABSENT.

``ABSENT`` there means that no Arabidopsis protein is in the step's family, is an ortholog
of its exemplars in PANTHER's trees, or is annotated to its function. A diverged ortholog that
PANTHER places in another family looks the same as a gene that does not exist. This script
separates the two with a method that does not use families: phmmer of one exemplar per step
against the proteome, then phmmer of the best hit back against the exemplar's own proteome.

``RECIPROCAL``  the best Arabidopsis hit finds the exemplar as its own best hit: a likely
                carrier that the module's selectors missed;
``ONE_WAY``     there is a hit, but it is closer to another protein of the exemplar's
                organism: a paralog, not evidence of a carrier;
``NO_HIT``      nothing at the E-value cut-off.

A ``NO_HIT`` for a short or fast-evolving protein (securin, small membrane subunits) is weak
evidence of absence; ``query_length`` is reported so that it can be read that way.

Usage, from the repository root, after ``proteome_check.py`` (well under a minute)::

    uv run --script projects/PATHWAY_SATISFIABILITY/arath_proteome/absence_check.py
"""

from __future__ import annotations

import gzip
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pyhmmer
import yaml

HERE = Path(__file__).resolve().parent
CACHE = HERE.parents[2] / ".cache" / "arath_proteome"
STREAM = "https://rest.uniprot.org/uniprotkb/stream?"
E_VALUE = 1e-3
#: Exemplar organisms with a back-search, in order of preference, with the proteome query.
ORGANISMS = {
    "9606": "proteome:UP000005640 AND reviewed:true",
    "559292": "proteome:UP000002311",
    "284812": "proteome:UP000002485",
    "6239": "proteome:UP000001940",
    "83333": "proteome:UP000000625",
    "160488": "proteome:UP000000556",
}
ARATH = {"arath": "proteome:UP000006548",
         "arath_organelles": "proteome:UP001984100 AND (organelle:chloroplast OR organelle:plastid "
                             "OR organelle:mitochondrion)"}


def fasta(name: str, query: str) -> Path:
    """Download one UniProt FASTA set into the cache."""
    path = CACHE / f"{name}.fasta.gz"
    if not path.exists():
        url = STREAM + urllib.parse.urlencode({"query": query, "format": "fasta", "compressed": "true"})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(url, timeout=300) as r:
                    path.write_bytes(r.read())
                break
            except OSError:
                if attempt == 3:
                    raise
                time.sleep(2 ** (attempt + 1))
    return path


def load(path: Path, alphabet: pyhmmer.easel.Alphabet) -> tuple[dict[str, pyhmmer.easel.DigitalSequence], dict[str, str]]:
    """Return sequences and descriptions keyed by bare accession."""
    seqs, info = {}, {}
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
    """Collect the ABSENT gap steps of the plant run, keyed by step id without its module prefix."""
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


def main() -> None:
    """Run both searches and write ``absence_check.yaml``."""
    alphabet = pyhmmer.easel.Alphabet.amino()
    with ThreadPoolExecutor(4) as pool:
        paths = dict(zip([*ARATH, *ORGANISMS], pool.map(lambda kv: fasta(*kv), [*ARATH.items(), *ORGANISMS.items()])))
    arath, arath_info = {}, {}
    for name in ARATH:
        seqs, info = load(paths[name], alphabet)
        arath.update(seqs)
        arath_info.update(info)
    proteomes = {t: load(paths[t], alphabet) for t in ORGANISMS}

    steps = absent_steps(yaml.load((HERE / "results.yaml").read_text(), Loader=yaml.CSafeLoader))
    chosen: dict[str, tuple[str, str]] = {}
    unsearched = []
    for source, row in sorted(steps.items()):
        pairs = [(e.split(" [")[1].rstrip("]"), e.split(" [")[0].split("-")[0]) for e in row["exemplars"]]
        usable = [(t, a) for t in ORGANISMS for x, a in pairs if x == t and a in proteomes[t][0]]
        if usable:
            chosen[source] = usable[0]
        else:
            unsearched.append(source)

    queries = {acc: proteomes[t][0][acc] for t, acc in chosen.values()}
    forward = best_hits(list(queries.values()), list(arath.values()))
    back_queries: dict[str, set[str]] = defaultdict(set)
    for taxon, acc in chosen.values():
        if forward[acc]:
            back_queries[taxon].add(forward[acc][0][0])
    backward = {t: best_hits([arath[a] for a in sorted(accs)], list(proteomes[t][0].values()))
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
            gene = arath_info[hit].partition(" GN=")[2].split(" ")[0]
            row["best_hit"] = {"accession": hit, "gene": gene, "name": arath_info[hit].split(" OS=")[0],
                               "e_value": float(f"{evalue:.2g}"), "query_coverage": round(coverage, 2)}
            if back:
                row["back_hit"] = {"accession": back[0][0], "name": proteomes[taxon][1][back[0][0]].split(" OS=")[0]}
        rows.append(row)
    summary = dict(Counter(r["call"] for r in rows))
    (HERE / "absence_check.yaml").write_text(yaml.dump(
        {"e_value": E_VALUE, "summary": summary, "steps": rows, "not_searched": unsearched},
        Dumper=yaml.CSafeDumper, sort_keys=False, width=110))
    print(summary, "not searched:", len(unsearched))


if __name__ == "__main__":
    main()
