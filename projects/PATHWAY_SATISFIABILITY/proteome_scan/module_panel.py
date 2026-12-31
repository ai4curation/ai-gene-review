"""Check chosen modules against a fixed panel of proteomes, as evidence for a module edit.

``scan.py`` asks which modules one proteome realizes. This asks the reverse: how one
module behaves across organisms that should and should not pass it. It uses the same
oracle, so the levels and statuses are those defined in the docstring of ``scan.py``.

For each module the report gives:

* ``status`` in every proteome, with the ids of the unmet gaps. With ``--before REV`` it
  also gives the status of the module as it stood at that git commit;
* ``family_only_steps``: the steps that name no GO function, so that only a family or
  domain selector (or an exact accession) can fill them. ``selector_hits`` lists the
  proteins the selector finds alone, leaving out exact accessions. A selector with no hits
  in any proteome is indistinguishable from a wrong identifier, so each one needs a
  proteome where it does find its protein.

``--go`` counts the proteins of each proteome annotated to a term or a descendant. A term
that is never zero cannot be used to tell whether a step is present.

    uv run python projects/PATHWAY_SATISFIABILITY/proteome_scan/module_panel.py \\
        tca_cycle lysine_biosynthesis methionine_biosynthesis --before 9b5366e151 \\
        --go GO:0016765 GO:0016783 GO:0051539 \\
        -o projects/PATHWAY_SATISFIABILITY/proteome_scan/module-panel.yaml
"""

from __future__ import annotations

import argparse
import datetime
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml
from scan import CACHE, Oracle, Trees, describe, go_descendants, go_release, load_proteome, scan_module

from ai_gene_review.module_logic import Atom, Circuit, compile_module, compile_module_file, gap_report, iter_atoms

MODULES = Path("modules")
#: Free-living and host-dependent bacteria, archaea, fungi, an animal and two green plants.
PANEL = (
    "UP000000625",  # Escherichia coli K-12
    "UP000000556",  # Pseudomonas putida KT2440
    "UP000001570",  # Bacillus subtilis 168
    "UP000001425",  # Synechocystis PCC 6803
    "UP000002480",  # Rickettsia prowazekii
    "UP000000431",  # Chlamydia trachomatis
    "UP000001806",  # Buchnera aphidicola
    "UP000000805",  # Methanocaldococcus jannaschii
    "UP000002311",  # Saccharomyces cerevisiae
    "UP000002485",  # Schizosaccharomyces pombe
    "UP000005640",  # Homo sapiens
    "UP000006548",  # Arabidopsis thaliana
    "UP000006906",  # Chlamydomonas reinhardtii
)


def at_commit(stem: str, revision: str) -> Circuit:
    """The module as committed at ``revision``; references resolve in the working tree."""
    shown = subprocess.run(
        ["git", "show", f"{revision}:{MODULES / stem}.yaml"], check=True, capture_output=True, text=True
    )
    return compile_module(yaml.safe_load(shown.stdout), MODULES, stem)


def verdict(circuit: Circuit, oracle: Oracle, labels: dict[str, str]) -> dict:
    """Status, and the top-level step and id of every gap."""

    def possible(atom: Atom) -> bool:
        return oracle.level(atom) is not None or not oracle.evaluable(atom)

    result = {"status": scan_module(circuit, oracle, labels, max_gaps=2, min_fraction=0.75)["status"]}
    gaps = ["/".join(dict.fromkeys((gap.path[0], gap.path[-1]))) for gap in gap_report(circuit, possible)]
    return {**result, "gaps": gaps} if gaps else result


def family_only_steps(circuit: Circuit, oracles: dict[str, Oracle]) -> dict[str, dict]:
    """What each function-less step's selectors find in each proteome, without exact accessions."""
    steps = {}
    for atom in dict.fromkeys(iter_atoms(circuit)):
        selectors = [*atom.family_ids, *atom.domain_ids]
        if atom.function_ids or not selectors:
            continue
        hits = {}
        for oracle in oracles.values():
            if found := oracle.score(atom)["selector"]:
                hits[oracle.proteome.organism] = {"count": len(found), "proteins": describe(oracle.proteome, found)}
        steps[atom.node_id] = {"selectors": selectors, "selector_hits": hits}
    return steps


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("modules", nargs="+", help="module file stems")
    parser.add_argument("--before", metavar="REV", help="also evaluate each module as of this commit")
    parser.add_argument("--go", nargs="*", default=[], help="GO terms to count in every proteome")
    parser.add_argument("--proteomes", nargs="+", default=PANEL, help="UniProt proteome ids")
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args(argv)

    children, alt, labels = go_descendants()
    with ThreadPoolExecutor(4) as pool:
        proteomes = list(pool.map(load_proteome, args.proteomes))
    trees = Trees()
    oracles = {p.upid: Oracle(p, children, alt, trees) for p in proteomes}

    modules = {}
    for stem in args.modules:
        now = compile_module_file(MODULES / f"{stem}.yaml")
        before = at_commit(stem, args.before) if args.before else None
        verdicts = {}
        for oracle in oracles.values():
            entry = {"before": verdict(before, oracle, labels)} if before else {}
            verdicts[oracle.proteome.organism] = {**entry, "now": verdict(now, oracle, labels)}
        modules[stem] = {"verdicts": verdicts, "family_only_steps": family_only_steps(now, oracles)}

    report = {
        "run_date": datetime.datetime.now(tz=datetime.UTC).date().isoformat(),
        "go_release": go_release(),
        "before": args.before,
        "proteomes": [
            {
                "proteome": p.upid,
                "organism": p.organism,
                "proteins": len(p.proteins),
                "downloaded": datetime.date.fromtimestamp((CACHE / f"{p.upid}.tsv").stat().st_mtime).isoformat(),
            }
            for p in proteomes
        ],
        "proteins_annotated": {
            f"{term} {labels.get(term, '')}".strip(): {
                o.proteome.organism: len(o.function_hits(term)) for o in oracles.values()
            }
            for term in args.go
        },
        "modules": modules,
    }
    args.output.write_text(yaml.safe_dump(report, sort_keys=False, width=200))
    for stem, module in modules.items():
        for organism, entry in module["verdicts"].items():
            print(stem, organism, *(f"{when}={v['status']}" for when, v in entry.items()), sep="\t")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
