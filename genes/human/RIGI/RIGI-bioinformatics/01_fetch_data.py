#!/usr/bin/env python
"""Fetch the primary data used by the RIG-I (O95786) variant/structure analysis.

Everything is downloaded from public APIs into data/ ; nothing is hardcoded.
Sources: UniProt REST (sequence, features), PDBe SIFTS (structure list),
RCSB (mmCIF), AlphaFold DB (model), NCBI E-utilities (ClinVar), gnomAD GraphQL
(v4 variants + constraint), UniProt REST (orthologue / paralogue sequences).
"""
import json, sys, time, pathlib, urllib.parse
import requests

ACC = "O95786"
GENE = "RIGI"
ENSG = "ENSG00000107201"
D = pathlib.Path(__file__).parent / "data"
D.mkdir(exist_ok=True)
S = requests.Session()
S.headers["User-Agent"] = "gene-review-bioinformatics/1.0"

def get(url, **kw):
    for i in range(5):
        r = S.get(url, timeout=120, **kw)
        if r.status_code == 200:
            return r
        time.sleep(3 * (i + 1))
    r.raise_for_status()

def uniprot():
    (D / f"{ACC}.json").write_text(get(f"https://rest.uniprot.org/uniprotkb/{ACC}.json").text)
    (D / f"{ACC}.fasta").write_text(get(f"https://rest.uniprot.org/uniprotkb/{ACC}.fasta").text)

def structures():
    j = get(f"https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/{ACC}").json()
    (D / "pdbe_best_structures.json").write_text(json.dumps(j, indent=1))
    return j[ACC]

def cif(pdb_id):
    p = D / f"{pdb_id.lower()}.cif"
    if not p.exists():
        p.write_text(get(f"https://files.rcsb.org/download/{pdb_id.upper()}.cif").text)
    return p

def alphafold():
    j = get(f"https://alphafold.ebi.ac.uk/api/prediction/{ACC}").json()
    (D / "alphafold_meta.json").write_text(json.dumps(j, indent=1))
    url = j[0]["cifUrl"]
    (D / "alphafold_model.cif").write_text(get(url).text)

def clinvar():
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    ids = []
    for term in ("RIGI[gene]", "DDX58[gene]"):
        j = get(base + "esearch.fcgi", params=dict(db="clinvar", term=term, retmax=5000, retmode="json")).json()
        ids += j["esearchresult"]["idlist"]
        time.sleep(0.5)
    ids = sorted(set(ids), key=int)
    out = []
    for i in range(0, len(ids), 200):
        j = get(base + "esummary.fcgi", params=dict(db="clinvar", id=",".join(ids[i:i+200]), retmode="json")).json()
        for k in j["result"].get("uids", []):
            out.append(j["result"][k])
        time.sleep(0.5)
    (D / "clinvar_esummary.json").write_text(json.dumps(out, indent=1))

GNOMAD_Q = """
query($g: String!) {
  gene(gene_id: $g, reference_genome: GRCh38) {
    symbol canonical_transcript_id
    gnomad_constraint { pLI oe_lof oe_lof_lower oe_lof_upper oe_mis oe_mis_lower oe_mis_upper mis_z lof_z exp_lof obs_lof exp_mis obs_mis }
    variants(dataset: gnomad_r4) {
      variant_id consequence hgvsp hgvsc transcript_id lof
      exome { ac an homozygote_count }
      genome { ac an homozygote_count }
    }
  }
}"""

def gnomad():
    r = S.post("https://gnomad.broadinstitute.org/api", json=dict(query=GNOMAD_Q, variables=dict(g=ENSG)), timeout=300)
    r.raise_for_status()
    (D / "gnomad_r4_gene.json").write_text(json.dumps(r.json(), indent=1))

def homologues():
    # RIG-I orthologues (reviewed + selected vertebrate proteomes) and human paralogues
    q = "(gene_exact:RIGI OR gene_exact:DDX58 OR gene_exact:Rigi OR gene_exact:Ddx58 OR gene_exact:rigi OR gene_exact:ddx58) AND (length:[850 TO 1000]) AND (taxonomy_id:7742)"
    url = "https://rest.uniprot.org/uniprotkb/search?format=fasta&size=500&query=" + urllib.parse.quote(q)
    (D / "rigi_orthologue_candidates.fasta").write_text(get(url).text)
    para = ["Q9BYX4", "Q96C10"]  # human IFIH1/MDA5 and DHX58/LGP2
    txt = "".join(get(f"https://rest.uniprot.org/uniprotkb/{a}.fasta").text for a in para)
    (D / "human_rlr_paralogues.fasta").write_text(txt)

if __name__ == "__main__":
    uniprot()
    best = structures()
    (D / "structure_list.tsv").write_text(
        "pdb_id\tchain\tmethod\tresolution\tunp_start\tunp_end\tcoverage\n" +
        "".join(f"{b['pdb_id']}\t{b['chain_id']}\t{b['experimental_method']}\t{b.get('resolution')}\t{b['unp_start']}\t{b['unp_end']}\t{b['coverage']}\n" for b in best))
    alphafold()
    clinvar()
    gnomad()
    homologues()
    print("structures:", len(best))
