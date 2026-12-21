"""Which reactions do the trusted members of TIGR01879.1 catalyse?

TIGR01879.1 (hydantoinase/carbamoylase family amidase, EC 3.5.-.-) maps to GO:0016813,
the linear-amidine hydrolase class (EC 3.5.3.-). The triage could not tell from names
alone whether the family holds only amidine hydrolases. This script scores every
reviewed UniProt entry carrying each candidate EC number against the model, with the
same scoring and the same trusted-cutoff test as the cutoff check
(``ai_gene_review.validation.enzyme_family_cutoff``: acceleration filters off, and both
the full-sequence and best-domain scores must reach the model's TC pair). Sequences come
from the UniProt REST API at run time and the model from the NCBIfam release, fetched
into ``.cache/ncbifam`` on first use; nothing is hand-entered.

    uv run python projects/ENZYME_SPECIFICITY/ncbifam-metadata/tigr01879_scan.py

Writes tigr01879_scan.yaml next to this script.
"""

from __future__ import annotations

import csv
import datetime
import io
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

from ai_gene_review.validation.enzyme_family_cutoff import (
    NCBIfam,
    _read_with_retry,
    score_families,
)

HERE = Path(__file__).parent
CACHE = Path(".cache") / "ncbifam"
MODEL = "TIGR01879.1"

# Candidate reactions, chosen from the model's own comment ("amide bonds of compounds
# containing carbamoyl groups or hydantoin rings") and the M20 ureide hydrolases, with
# enzymes of similar reactions from other folds as negative controls.
ECS = {
    "3.5.1.87": "N-carbamoyl-L-amino-acid hydrolase (linear amide)",
    "3.5.3.9": "allantoate deiminase / amidohydrolase (linear amidine)",
    "3.5.1.116": "ureidoglycolate amidohydrolase (linear amide)",
    "3.5.1.6": "beta-ureidopropionase (linear amide)",
    "3.5.1.77": "N-carbamoyl-D-amino-acid hydrolase (linear amide; nitrilase fold)",
    "3.5.3.26": "(S)-ureidoglycine aminohydrolase (linear amidine; cupin fold)",
}
UNIPROT = "https://rest.uniprot.org/uniprotkb/stream"
FIELDS = "accession,protein_name,organism_name,sequence"


def reviewed_entries(ec: str) -> list[dict[str, str]]:
    """Reviewed UniProt entries annotated with ``ec``, as TSV rows."""
    query = urllib.parse.urlencode(
        {"format": "tsv", "fields": FIELDS, "query": f"(ec:{ec}) AND (reviewed:true)"}
    )
    req = urllib.request.Request(f"{UNIPROT}?{query}", headers={"User-Agent": "ai-gene-review"})
    text = _read_with_retry(req).decode()
    return list(csv.DictReader(io.StringIO(text), delimiter="\t"))


def model_comment(db: NCBIfam) -> str:
    """The model's free-text comment in the release table."""
    with (db.cache_dir / "hmm_PGAP.tsv").open() as fh:
        header = fh.readline().lstrip("#").rstrip("\n").split("\t")
        for row in csv.DictReader(fh, fieldnames=header, delimiter="\t"):
            if row["ncbi_accession"] == MODEL:
                return row["comment"]
    raise SystemExit(f"{MODEL} is not in the release table")


def main() -> None:
    db = NCBIfam(CACHE)
    family = next(f for f in db.families if f.accession == MODEL)
    rows = []
    tc = None
    for ec, reaction in ECS.items():
        for entry in reviewed_entries(ec):
            (score,) = score_families(entry["Sequence"], entry["Entry"], [family], set(), db)
            tc = score.tc
            rows.append(
                {
                    "ec": ec,
                    "accession": entry["Entry"],
                    "protein_name": entry["Protein names"],
                    "organism": entry["Organism"],
                    "seq_score": score.seq_score,
                    "dom_score": score.dom_score,
                    "status": score.status,
                }
            )
    summary = {
        ec: {
            "reaction": reaction,
            "reviewed_entries": sum(r["ec"] == ec for r in rows),
            "above_trusted": sum(r["ec"] == ec and r["status"] == "ABOVE_TC" for r in rows),
        }
        for ec, reaction in ECS.items()
    }
    out = {
        "meta": {
            "ncbifam_release": db.release(),
            "model": MODEL,
            "family_type": family.family_type,
            "product_name": family.product_name,
            "ec_numbers": family.ec_numbers,
            "go_terms": family.go_terms,
            "model_comment": model_comment(db),
            "trusted_cutoff": {"sequence": tc[0], "domain": tc[1]} if tc else None,
            "uniprot_query": "(ec:<EC>) AND (reviewed:true)",
            "retrieved": datetime.date.today().isoformat(),
        },
        "summary": summary,
        "proteins": rows,
    }
    (HERE / "tigr01879_scan.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=100))
    for ec, s in summary.items():
        print(f"{ec}\t{s['above_trusted']}/{s['reviewed_entries']}\t{s['reaction']}")


if __name__ == "__main__":
    main()
