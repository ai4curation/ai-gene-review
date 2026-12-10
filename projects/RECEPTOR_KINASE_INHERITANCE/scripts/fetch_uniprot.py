"""Fetch UniProt domain/keyword/caution data for the annotated accessions."""
import json, sys, time, urllib.request, urllib.parse
ann = json.load(open(sys.argv[1]))
accs = sorted({a["geneProductId"].split(":",1)[1].split("-")[0] for a in ann if a["geneProductId"].startswith("UniProtKB:")})
print(len(accs), "accessions", file=sys.stderr)
fields = "accession,id,gene_primary,organism_id,protein_name,xref_interpro,keyword,cc_caution,cc_function,reviewed"
res = {}
for i in range(0, len(accs), 100):
    q = urllib.parse.urlencode({"accessions": ",".join(accs[i:i+100]), "fields": fields, "format": "json", "size": 100})
    for attempt in range(4):
        try:
            d = json.load(urllib.request.urlopen("https://rest.uniprot.org/uniprotkb/accessions?" + q, timeout=120)); break
        except Exception as e:
            time.sleep(2 ** attempt)
    else: sys.exit("uniprot failed")
    for r in d["results"]:
        res[r["primaryAccession"]] = r
json.dump(res, open(sys.argv[2], "w"))
print(len(res), "records", file=sys.stderr)
