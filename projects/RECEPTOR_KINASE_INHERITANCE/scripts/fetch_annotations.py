"""Fetch QuickGO annotations to each descendant of GO:0004714 (exact term) in model organisms."""
import json, sys, time, urllib.request, urllib.parse
terms = [l.split(' ! ')[0] for l in open(sys.argv[1]) if l.strip()]
taxa = "9606,10090,10116,7227,6239,7955,9031"
out = []
for t in terms:
    page = 1
    while True:
        q = urllib.parse.urlencode({"goId": t, "goUsage": "exact", "taxonId": taxa, "limit": 200, "page": page})
        req = urllib.request.Request("https://www.ebi.ac.uk/QuickGO/services/annotation/search?" + q, headers={"Accept": "application/json"})
        for attempt in range(4):
            try:
                d = json.load(urllib.request.urlopen(req, timeout=60)); break
            except Exception as e:
                time.sleep(2 ** attempt)
        else:
            sys.exit(f"failed {t} page {page}")
        for r in d["results"]:
            out.append({k: r.get(k) for k in ("geneProductId", "symbol", "goId", "goEvidence", "evidenceCode", "reference", "qualifier", "taxonId", "assignedBy", "withFrom")})
        if page >= d["pageInfo"]["total"]: break
        page += 1
    print(t, sum(1 for o in out if o["goId"] == t), file=sys.stderr)
json.dump(out, open(sys.argv[2], "w"))
