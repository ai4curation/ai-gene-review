"""Fetch QuickGO change history for GO terms and print relation and definition changes."""
import json, sys, time, urllib.request, collections
terms = []
for f in sys.argv[1:]:
    terms += [l.split(' ! ')[0] for l in open(f) if l.strip()]
allh = {}
for t in terms:
    for a in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{t}/history", headers={"Accept": "application/json"}), timeout=60)); break
        except Exception: time.sleep(2 ** a)
    else:
        sys.exit(f"failed to fetch history for {t}")
    r = d["results"][0]; allh[t] = r
json.dump(allh, open("go_history.json", "w"))  # written to the working directory
cats = collections.Counter(h["category"] for r in allh.values() for h in r.get("history", []))
print("categories:", dict(cats))
for t, r in allh.items():
    hs = [h for h in r.get("history", []) if h["category"] not in ("XREF", "CONSTRAINT", "SYNONYM")]
    print(f"\n== {t} {r['name']}")
    for h in sorted(hs, key=lambda h: h["timestamp"]):
        print(f"   {h['timestamp']} {h['action']:8} {h['category']:12} {h['text'][:150]}")
