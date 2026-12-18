"""Which reactions do the trusted members of TIGR01879.1 catalyse?

TIGR01879.1 (hydantoinase/carbamoylase family amidase, EC 3.5.-.-) maps to GO:0016813,
the linear-amidine hydrolase class (EC 3.5.3.-). The triage could not tell from names
alone whether the family holds only amidine hydrolases. This script scores every
reviewed UniProt entry carrying each candidate EC number against the model and reports
whether it reaches the model's trusted cutoff. Sequences come from the UniProt REST API
at run time and scores from pyhmmer; nothing is hand-entered.

    uv run python projects/ENZYME_SPECIFICITY/ncbifam-metadata/tigr01879_scan.py

Writes tigr01879_scan.yaml next to this script.
"""

from __future__ import annotations

import io
import urllib.parse
import urllib.request
from pathlib import Path

import pyhmmer
import yaml

HERE = Path(__file__).parent
MODEL = "TIGR01879.1"
HMM = Path(".cache/ncbifam/hmm") / f"{MODEL}.HMM"

# Candidate reactions, chosen from the model's own comment ("amide bonds of compounds
# containing carbamoyl groups or hydantoin rings") and the M20 ureide hydrolases, with
# unrelated-fold enzymes of similar reactions as negative controls.
ECS = {
    "3.5.1.87": "N-carbamoyl-L-amino-acid hydrolase (linear amide)",
    "3.5.3.9": "allantoate deiminase / amidohydrolase (linear amidine)",
    "3.5.1.116": "ureidoglycolate amidohydrolase (linear amide)",
    "3.5.1.6": "beta-ureidopropionase (linear amide)",
    "3.5.1.77": "N-carbamoyl-D-amino-acid hydrolase (linear amide; nitrilase fold)",
    "3.5.3.26": "(S)-ureidoglycine aminohydrolase (linear amidine; cupin fold)",
}


def reviewed_fasta(ec: str) -> bytes:
    query = f"(ec:{ec}) AND (reviewed:true)"
    url = "https://rest.uniprot.org/uniprotkb/stream?format=fasta&query=" + urllib.parse.quote(query)
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review"})
    with urllib.request.urlopen(req, timeout=300) as fh:
        return fh.read()


def main() -> None:
    with pyhmmer.plan7.HMMFile(HMM) as fh:
        hmm = fh.read()
    trusted = hmm.cutoffs.trusted[0]
    rows = []
    for ec, reaction in ECS.items():
        seqs = list(
            pyhmmer.easel.SequenceFile(
                io.BytesIO(reviewed_fasta(ec)), digital=True, alphabet=hmm.alphabet, format="fasta"
            )
        )
        scores = {}
        if seqs:
            for hit in next(pyhmmer.hmmsearch([hmm], seqs, T=0)):
                scores[str(hit.name)] = round(hit.score, 1)
        for seq in seqs:
            name = str(seq.name)
            score = scores.get(name)
            rows.append(
                {
                    "ec": ec,
                    "reaction": reaction,
                    "accession": name.split("|")[1],
                    "description": str(seq.description).split(" OS=")[0],
                    "organism": str(seq.description).split(" OS=")[1].split(" OX=")[0],
                    "score": score,
                    "above_trusted": score is not None and score >= trusted,
                }
            )
    summary = {}
    for ec, reaction in ECS.items():
        mine = [r for r in rows if r["ec"] == ec]
        summary[ec] = {
            "reaction": reaction,
            "reviewed_entries": len(mine),
            "above_trusted": sum(r["above_trusted"] for r in mine),
        }
    out = {
        "model": MODEL,
        "trusted_cutoff": trusted,
        "summary": summary,
        "proteins": rows,
    }
    (HERE / "tigr01879_scan.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=100))
    for ec, s in summary.items():
        print(f"{ec}\t{s['above_trusted']}/{s['reviewed_entries']}\t{s['reaction']}")


if __name__ == "__main__":
    main()
