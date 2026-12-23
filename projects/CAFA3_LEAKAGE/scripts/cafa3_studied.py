"""How well studied is each CAFA3 MFO no-knowledge protein today?

For each mapped target writes one record to ``data/cafa3-mfo-nk-studied.yaml``:
current UniProt names and status, PubMed ids cited by the UniProt entry, the
number of PubMed records NCBI links to the gene (gene2pubmed, through
E-utilities elink), and current experimental GO annotation counts from QuickGO
(all aspects and molecular function; evidence EXP and descendants, TAS, IC).

Usage::

    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_studied.py
"""

from __future__ import annotations

import re
import time
from datetime import date
from pathlib import Path

import requests
import typer
import yaml

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "projects/CAFA3_LEAKAGE/data"
CACHE = ROOT / ".cache/benchmark/cafa3/studied"
UNIPROT = "https://rest.uniprot.org/uniprotkb/stream"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
ELINK = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi"
#: ECO:0000269 experimental evidence (EXP, IDA, IPI, IMP, IGI, IEP, HTP...), TAS, IC.
EXPERIMENTAL_ECO = "ECO:0000269,ECO:0000304,ECO:0000305"
FIELDS = "accession,id,reviewed,protein_name,gene_primary,organism_name,organism_id,xref_geneid,lit_pubmed_id,annotation_score"

app = typer.Typer(add_completion=False)


def cached_get(url: str, params: dict, name: str) -> str:
    """GET with a file cache keyed by ``name``."""
    path = CACHE / name
    if not path.exists():
        for attempt in range(5):
            response = requests.get(url, params=params, timeout=120)
            if response.status_code in (429, 500, 502, 503):
                time.sleep(2 ** attempt)
                continue
            response.raise_for_status()
            break
        else:
            response.raise_for_status()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(response.text)
        time.sleep(0.35)
    return path.read_text()


def quickgo_hits(accession: str, aspect: str | None) -> int:
    params = {
        "geneProductId": accession,
        "evidenceCode": EXPERIMENTAL_ECO,
        "evidenceCodeUsage": "descendants",
        "limit": 1,
    }
    if aspect:
        params["aspect"] = aspect
    text = cached_get(QUICKGO, params, f"quickgo-{accession}-{aspect or 'all'}.json")
    match = re.search(r'"numberOfHits":(\d+)', text)
    assert match, text[:200]
    return int(match.group(1))


def gene2pubmed(gene_ids: list[str]) -> dict[str, int]:
    """Number of PubMed records NCBI links to each Gene id."""
    counts: dict[str, int] = {}
    for start in range(0, len(gene_ids), 40):
        chunk = gene_ids[start : start + 40]
        # A list value makes requests repeat id=, one per gene, as elink needs for per-id linksets.
        params = {"dbfrom": "gene", "db": "pubmed", "linkname": "gene_pubmed", "retmode": "json", "id": chunk}
        text = cached_get(ELINK, params, f"elink-{start}-{chunk[0]}.json")
        data = yaml.safe_load(text)
        for linkset in data["linksets"]:
            gid = str(linkset["ids"][0])
            links = [
                link
                for db in linkset.get("linksetdbs", [])
                if db["linkname"] == "gene_pubmed"
                for link in db["links"]
            ]
            counts[gid] = len(links)
    return counts


@app.command()
def main() -> None:
    proteins = yaml.safe_load((DATA / "cafa3-mfo-nk-proteins.yaml").read_text())["proteins"]
    accessions = [p["accession"] for p in proteins if p["accession"]]
    rows: dict[str, dict[str, str]] = {}
    release = "unknown"
    for start in range(0, len(accessions), 100):
        chunk = accessions[start : start + 100]
        response = requests.get(
            UNIPROT,
            params={"query": " OR ".join(f"accession:{a}" for a in chunk), "fields": FIELDS, "format": "tsv"},
            timeout=300,
        )
        response.raise_for_status()
        release = response.headers.get("X-UniProt-Release", release)
        lines = response.text.splitlines()
        header = lines[0].split("\t")
        for line in lines[1:]:
            row = dict(zip(header, line.split("\t")))
            rows[row["Entry"]] = row
    gene_ids = sorted({g for r in rows.values() for g in r.get("GeneID", "").split(";") if g})
    pubmed = gene2pubmed(gene_ids)
    out = []
    for p in proteins:
        acc = p["accession"]
        if not acc:
            continue
        if acc not in rows:
            out.append({"cafa3_id": p["cafa3_id"], "accession": acc, "deleted_from_uniprotkb": True,
                        "protein_name": p["cafa3_source_id"],
                        "quickgo_experimental_all": quickgo_hits(acc, None),
                        "quickgo_experimental_mf": quickgo_hits(acc, "molecular_function")})
            continue
        row = rows[acc]
        genes = [g for g in row.get("GeneID", "").split(";") if g]
        out.append(
            {
                "cafa3_id": p["cafa3_id"],
                "accession": acc,
                "entry_name": row["Entry Name"],
                "reviewed": row["Reviewed"] == "reviewed",
                "protein_name": row["Protein names"].split(" (")[0],
                "gene": row["Gene Names (primary)"],
                "organism": row["Organism"],
                "taxon": row["Organism (ID)"],
                "uniprot_annotation_score": float(row["Annotation"]) if row.get("Annotation") else None,
                "uniprot_cited_pmids": len([x for x in row.get("PubMed ID", "").split(";") if x.strip()]),
                "ncbi_gene_ids": genes,
                "gene2pubmed": max((pubmed.get(g, 0) for g in genes), default=None),
                "quickgo_experimental_all": quickgo_hits(acc, None),
                "quickgo_experimental_mf": quickgo_hits(acc, "molecular_function"),
            }
        )
    (DATA / "cafa3-mfo-nk-studied.yaml").write_text(
        yaml.safe_dump(
            {
                "retrieved": date.today().isoformat(),
                "uniprot_release": release,
                "sources": {
                    "uniprot": UNIPROT,
                    "quickgo": f"{QUICKGO} (evidenceCode {EXPERIMENTAL_ECO}, descendants)",
                    "gene2pubmed": f"{ELINK} (linkname gene_pubmed)",
                },
                "proteins": out,
            },
            sort_keys=False,
            width=120,
        )
    )
    typer.echo(f"{len(out)} proteins written (UniProt {release})")


if __name__ == "__main__":
    app()
