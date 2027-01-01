"""Download every input the analysis needs into data/. No analysis, no conclusions.

Usage: python fetch_data.py config.yaml
"""
import json
import sys
import time
from pathlib import Path

import requests
import yaml

DATA = Path("data")
S = requests.Session()
S.headers["User-Agent"] = "gene-review-bioinformatics/0.1"


def get(url, dest, **kw):
    dest = DATA / dest
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    for attempt in range(5):
        try:
            r = S.get(url, timeout=120, **kw)
            if r.status_code not in (429, 502, 503):
                break
        except requests.ConnectionError:
            if attempt == 4:
                raise
        time.sleep(3 * (attempt + 1))
    r.raise_for_status()
    dest.write_bytes(r.content)
    time.sleep(0.4)
    return dest


def post_json(url, payload, dest):
    dest = DATA / dest
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    r = S.post(url, json=payload, timeout=180)
    r.raise_for_status()
    dest.write_bytes(r.content)
    return dest


def main(cfg_path):
    cfg = yaml.safe_load(open(cfg_path))
    DATA.mkdir(exist_ok=True)
    t = cfg["target"]
    acc = t["uniprot"]
    get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta", f"{acc}.fasta")
    get(f"https://rest.uniprot.org/uniprotkb/{acc}.json", f"{acc}.json")
    for o in cfg["orthologs"]:
        try:
            get(f"https://rest.uniprot.org/uniprotkb/{o}.fasta", f"{o}.fasta")
        except requests.HTTPError as e:
            print(f"ortholog {o} not retrievable: {e}", file=sys.stderr)
    st = cfg["structure"]
    for pdb in [st["pdb_id"], *st.get("extra_pdb_ids", [])]:
        get(f"https://files.rcsb.org/download/{pdb}.cif", f"{pdb}.cif")
        # biological assembly 1 (the dimer/tetramer the authors assign)
        get(f"https://files.rcsb.org/download/{pdb}-assembly1.cif", f"{pdb}-assembly1.cif")
        get(f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{pdb.lower()}", f"{pdb}-sifts.json")
    # AlphaFold model + AlphaMissense substitutions
    meta = S.get(f"https://alphafold.ebi.ac.uk/api/prediction/{acc}", timeout=60).json()[0]
    (DATA / f"AF-{acc}-meta.json").write_text(json.dumps(meta, indent=1))
    get(meta["pdbUrl"], f"AF-{acc}.pdb")
    if meta.get("amAnnotationsUrl"):
        get(meta["amAnnotationsUrl"], f"AF-{acc}-alphamissense.csv")
    # ClinVar: all records for the gene
    eut = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
    ids_path = DATA / f"clinvar_ids_{t['gene']}.json"
    if not ids_path.exists():
        r = S.get(f"{eut}/esearch.fcgi", params={"db": "clinvar", "term": t["clinvar_gene_term"], "retmax": 5000, "retmode": "json"}, timeout=60)
        ids_path.write_text(r.text)
        time.sleep(0.4)
    ids = json.loads(ids_path.read_text())["esearchresult"]["idlist"]
    out = DATA / f"clinvar_summaries_{t['gene']}.json"
    if not out.exists():
        recs = {}
        for i in range(0, len(ids), 200):
            for attempt in range(6):
                r = S.post(f"{eut}/esummary.fcgi", data={"db": "clinvar", "id": ",".join(ids[i:i + 200]), "retmode": "json"}, timeout=120)
                if r.status_code != 429:
                    break
                time.sleep(5 * (attempt + 1))
            r.raise_for_status()
            res = r.json()["result"]
            for u in res["uids"]:
                recs[u] = res[u]
            time.sleep(0.5)
        out.write_text(json.dumps(recs))
    # gnomAD v4: constraint + variants
    q = """query($g:String!){gene(gene_symbol:$g,reference_genome:GRCh38){
      gnomad_constraint{pLI oe_lof oe_lof_lower oe_lof_upper oe_mis oe_mis_lower oe_mis_upper mis_z lof_z exp_lof obs_lof exp_mis obs_mis}
      canonical_transcript_id mane_select_transcript{ensembl_id refseq_id}
      variants(dataset:gnomad_r4){variant_id hgvsc hgvsp consequence transcript_id lof
        exome{ac an homozygote_count} genome{ac an homozygote_count}}}}"""
    post_json("https://gnomad.broadinstitute.org/api", {"query": q, "variables": {"g": t["gene"]}}, f"gnomad_{t['gene']}.json")
    # Ensembl: MANE transcript exon structure (for NMD-rule evaluation of truncating variants)
    gn = json.loads((DATA / f"gnomad_{t['gene']}.json").read_text())["data"]["gene"]
    tx = (gn.get("mane_select_transcript") or {}).get("ensembl_id") or gn["canonical_transcript_id"]
    get(f"https://rest.ensembl.org/lookup/id/{tx}?expand=1;content-type=application/json", f"ensembl_transcript_{t['gene']}.json")
    get(f"https://rest.ensembl.org/sequence/id/{tx}?type=cds;content-type=text/plain", f"ensembl_cds_{t['gene']}.txt")
    # InterPro domain coordinates
    get(f"https://www.ebi.ac.uk/interpro/api/entry/all/protein/uniprot/{acc}?page_size=100", f"{acc}-interpro.json")
    print("fetched:", sorted(p.name for p in DATA.iterdir()))


if __name__ == "__main__":
    main(sys.argv[1])
