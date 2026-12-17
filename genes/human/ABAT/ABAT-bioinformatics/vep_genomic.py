"""Annotate coordinate-only literature variants on every transcript of the target gene, in GRCh37 and GRCh38.

Usage: python vep_genomic.py config.yaml genomic_variants.yaml
Writes results/genomic_variant_vep.tsv. Reports the reference base found at the position in each assembly.
"""
import csv
import sys
import time
from pathlib import Path

import requests
import yaml

cfg = yaml.safe_load(open(sys.argv[1]))
variants = yaml.safe_load(open(sys.argv[2]))
gene = cfg["target"]["gene"]
out = Path(cfg.get("output_dir", "results"))
out.mkdir(exist_ok=True)
S = requests.Session()
hosts = {"GRCh37": "https://grch37.rest.ensembl.org", "GRCh38": "https://rest.ensembl.org"}


def get(url):
    for i in range(5):
        try:
            r = S.get(url, headers={"Content-Type": "application/json"}, timeout=90)
            if r.status_code == 200:
                return r.json()
            if r.status_code == 400:
                return {"error": r.text[:200]}
        except requests.ConnectionError:
            pass
        time.sleep(3 * (i + 1))
    return {"error": "no response"}


with open(out / "genomic_variant_vep.tsv", "w") as fh:
    w = csv.writer(fh, delimiter="\t")
    w.writerow(["label", "pmid", "assembly", "position", "reference_base_in_assembly", "stated_ref", "alt", "transcript", "is_mane_or_canonical",
                "biotype", "consequence", "hgvsc", "hgvsp"])
    for v in variants:
        for asm, host in hosts.items():
            seq = get(f"{host}/sequence/region/human/{v['chrom']}:{v['pos']}..{v['pos']}:1?content-type=application/json")
            refbase = seq.get("seq", "?")
            vep = get(f"{host}/vep/human/region/{v['chrom']}:{v['pos']}-{v['pos']}:1/{v['alt']}?content-type=application/json&hgvs=1&canonical=1&mane=1")
            if isinstance(vep, dict):
                w.writerow([v["label"], v["pmid"], asm, f"{v['chrom']}:{v['pos']}", refbase, v["ref"], v["alt"], "", "", "", vep.get("error", ""), "", ""])
                continue
            tcs = [t for t in vep[0].get("transcript_consequences", []) if t.get("gene_symbol") == gene]
            if not tcs:
                w.writerow([v["label"], v["pmid"], asm, f"{v['chrom']}:{v['pos']}", refbase, v["ref"], v["alt"], "", "", "", f"no {gene} transcript at this position ({vep[0].get('most_severe_consequence')})", "", ""])
            for t in tcs:
                flag = "MANE_Select" if t.get("mane_select") else ("canonical" if t.get("canonical") else "")
                w.writerow([v["label"], v["pmid"], asm, f"{v['chrom']}:{v['pos']}", refbase, v["ref"], v["alt"], t["transcript_id"], flag, t.get("biotype", ""),
                            ",".join(t.get("consequence_terms", [])), t.get("hgvsc", ""), t.get("hgvsp", "")])
            time.sleep(0.5)
