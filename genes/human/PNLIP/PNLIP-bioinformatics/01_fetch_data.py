#!/usr/bin/env python3
"""Download the raw inputs for the PNLIP structural / variant analysis into data/.

Nothing here is interpreted; 02_analyze.py does that. Re-running skips files that exist
(pass --force to refetch). Sources: UniProt, RCSB PDB, AlphaFold DB (model + AlphaMissense),
NCBI (RefSeq CDS, ClinVar), gnomAD GraphQL API.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

DATA = Path(__file__).parent / "data"
FORCE = "--force" in sys.argv
UA = {"User-Agent": "pnlip-bioinformatics-script"}

ACC = "P16233"
ORTHOLOGS = ["P27657", "Q6P8U6", "O88354", "P00591", "P29183", "Q64425", "P50903", "Q02157"]
PARALOGS = ["P54315", "P54317", "Q17RR3", "P06858", "P11150", "Q9Y5X9"]
PDBS = ["1LPB", "1LPA", "1N8S", "1GPL"]


def get(url: str, data: bytes | None = None, headers: dict | None = None, tries: int = 4) -> bytes:
    h = dict(UA)
    h.update(headers or {})
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=h)
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  retry {i + 1} for {url[:90]}: {e}", file=sys.stderr)
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"failed: {url}")


def save(name: str, fetch) -> None:
    p = DATA / name
    if p.exists() and not FORCE:
        return
    print("fetching", name)
    p.write_bytes(fetch())


def main() -> None:
    DATA.mkdir(exist_ok=True)
    save(f"{ACC}.json", lambda: get(f"https://rest.uniprot.org/uniprotkb/{ACC}.json"))
    for a in [ACC, *ORTHOLOGS, *PARALOGS]:
        save(f"{a}.fasta", lambda a=a: get(f"https://rest.uniprot.org/uniprotkb/{a}.fasta"))
    for pdb in PDBS:
        save(f"{pdb}.pdb", lambda pdb=pdb: get(f"https://files.rcsb.org/download/{pdb}.pdb"))
    save("alphafold_api.json", lambda: get(f"https://alphafold.ebi.ac.uk/api/prediction/{ACC}"))
    af = json.loads((DATA / "alphafold_api.json").read_text())[0]
    save("AF-model.pdb", lambda: get(af["pdbUrl"]))
    if af.get("amAnnotationsUrl"):
        save("alphamissense.csv", lambda: get(af["amAnnotationsUrl"]))
    # RefSeq mRNA (MANE Select) as GenBank flat file, for the cDNA -> protein numbering check
    save(
        "NM_000936.gb",
        lambda: get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_000936.4&rettype=gb&retmode=text"
        ),
    )
    # ClinVar: all records for the gene
    def clinvar() -> bytes:
        term = urllib.parse.quote("PNLIP[gene]")
        ids = json.loads(
            get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmode=json&retmax=2000&term={term}")
        )["esearchresult"]["idlist"]
        out = {}
        for i in range(0, len(ids), 150):
            time.sleep(1)
            chunk = ",".join(ids[i : i + 150])
            res = json.loads(
                get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json", data=f"id={chunk}".encode())
            )["result"]
            for k in res.get("uids", []):
                out[k] = res[k]
        return json.dumps(out).encode()

    save("clinvar.json", clinvar)

    # gnomAD v4: constraint + all exome/genome variants in the gene
    def gnomad() -> bytes:
        q = """
        { gene(gene_symbol: "PNLIP", reference_genome: GRCh38) {
            gene_id canonical_transcript_id
            gnomad_constraint { pLI oe_lof oe_lof_lower oe_lof_upper oe_mis oe_mis_lower oe_mis_upper mis_z lof_z exp_lof obs_lof exp_mis obs_mis }
            variants(dataset: gnomad_r4) {
              variant_id consequence hgvsc hgvsp lof transcript_id
              exome { ac an homozygote_count }
              genome { ac an homozygote_count }
            } } }"""
        return get(
            "https://gnomad.broadinstitute.org/api",
            data=json.dumps({"query": q}).encode(),
            headers={"Content-Type": "application/json"},
        )

    save("gnomad.json", gnomad)
    print("done; files in", DATA)


if __name__ == "__main__":
    main()
