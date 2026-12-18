"""Proteome context for M. genitalium G37 PdhD (MG271, P47513).

Queries the UniProt REST API (reference proteome UP000000807) for:
  1. every protein whose entry mentions lipoyl/lipoate/lipoamide,
     2-oxoglutarate/oxoglutarate or glycine cleavage (i.e. candidate
     lipoyl-dependent 2-oxoacid dehydrogenase / GCS components);
  2. every member of the pyridine nucleotide-disulfide oxidoreductase
     families (to list all possible E3-like flavoproteins);
  3. the genes MG268-MG276 flanking pdhD, with their ordered locus names.
Prints the UniProt release used. Results are fetched live, not hard-coded.

Usage: python proteome_context.py
"""
import json
import urllib.parse
import urllib.request

BASE = "https://rest.uniprot.org/uniprotkb/search"
FIELDS = "accession,gene_names,protein_name,cc_similarity"


def query(q):
    url = f"{BASE}?{urllib.parse.urlencode({'query': q, 'fields': FIELDS, 'format': 'json', 'size': 500})}"
    with urllib.request.urlopen(url, timeout=60) as resp:
        release = resp.headers.get("X-UniProt-Release")
        data = json.load(resp)
    rows = []
    for r in data.get("results", []):
        genes = r.get("genes", [{}])
        name = genes[0].get("geneName", {}).get("value", "") if genes else ""
        loci = [o["value"] for g in genes for o in g.get("orderedLocusNames", [])]
        pname = (
            r.get("proteinDescription", {})
            .get("recommendedName", {})
            .get("fullName", {})
            .get("value", "")
        )
        sim = ""
        for c in r.get("comments", []):
            if c.get("commentType") == "SIMILARITY":
                sim = c["texts"][0]["value"]
        rows.append((r["primaryAccession"], name, ",".join(loci), pname, sim))
    return release, sorted(rows, key=lambda x: x[2])


def main():
    prot = "proteome:UP000000807"
    queries = {
        "lipoyl / 2-oxoglutarate / glycine-cleavage proteins": (
            f'{prot} AND (lipoyl OR lipoate OR lipoamide OR "2-oxoglutarate" '
            f'OR oxoglutarate OR "glycine cleavage")'
        ),
        "pyridine nucleotide-disulfide oxidoreductase family members": (
            f'{prot} AND cc_similarity:"pyridine nucleotide-disulfide oxidoreductase"'
        ),
        "genes flanking pdhD (MG268-MG276)": (
            f"{prot} AND ("
            + " OR ".join(f"gene:MG{n}" for n in range(268, 277))
            + ")"
        ),
    }
    for label, q in queries.items():
        release, rows = query(q)
        print(f"## {label}  (UniProt release {release})")
        print(f"query: {q}")
        for row in rows:
            print("\t".join(row))
        print()


if __name__ == "__main__":
    main()
