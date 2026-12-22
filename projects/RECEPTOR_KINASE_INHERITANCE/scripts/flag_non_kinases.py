"""Flag proteins annotated to GO:0004714 or a descendant that lack a kinase catalytic domain or are described as kinase-inactive."""
import json, sys, re, collections
ann = json.load(open(sys.argv[1])); up = json.load(open(sys.argv[2]))
labels = dict(l.strip().split(' ! ') for l in open(sys.argv[3]) if l.strip())
KD = {"IPR000719", "IPR001245", "IPR020635"}
INACTIVE = re.compile(r"(lacks?|devoid of|no detectable|deficient|catalytically inactive|kinase[- ]dead|pseudokinase|inactive kinase|impaired kinase|weak kinase|kinase activity is (?:very )?(?:low|weak))", re.I)
per = collections.defaultdict(list)
for a in ann:
    acc = a["geneProductId"].split(":",1)[1].split("-")[0]
    per[acc].append(a)
rows = []
for acc, al in per.items():
    r = up.get(acc)
    if not r: continue
    ipr = {x["id"] for x in r.get("uniProtKBCrossReferences", []) if x["database"] == "InterPro"}
    kws = {k["name"] for k in r.get("keywords", [])}
    cautions = " ".join(t["value"] for c in r.get("comments", []) if c["commentType"] == "CAUTION" for t in c.get("texts", []))
    funcs = " ".join(t["value"] for c in r.get("comments", []) if c["commentType"] == "FUNCTION" for t in c.get("texts", []))
    has_kd = bool(ipr & KD)
    active_site = "IPR008266" in ipr
    inact = INACTIVE.search(cautions) or re.search(r"(lacks?|devoid of|no|without) (?:detectable |intrinsic )?(?:tyrosine[- ])?(?:protein )?kinase activity|catalytically inactive|pseudokinase|kinase-dead|kinase-deficient|impaired kinase", funcs, re.I)
    if has_kd and not inact: continue
    gene = (r.get("genes") or [{}])[0].get("geneName", {}).get("value", "?")
    terms = collections.Counter(f"{a['goId']} {labels.get(a['goId'],'')}" for a in al)
    evs = sorted({a["goEvidence"] for a in al})
    why = "NO kinase domain" if not has_kd else ("kinase domain but described inactive" + ("" if active_site else "; no Tyr-kinase active-site signature"))
    snippet = (inact.group(0) if inact else "")
    ctx = ""
    src = cautions if (inact and inact.re is INACTIVE and cautions) else funcs
    if inact:
        m = re.search(r"[^.]*" + re.escape(inact.group(0)) + r"[^.]*\.", src)
        ctx = m.group(0).strip()[:220] if m else ""
    rows.append((why, gene, acc, r["organism"]["taxonId"] if "organism" in r else "", r["entryType"].startswith("UniProtKB reviewed"), dict(terms), evs, ctx))
rows.sort(key=lambda x: (x[0], x[1]))
for why, gene, acc, tax, rev, terms, evs, ctx in rows:
    print(f"[{why}] {gene} {acc} taxon:{tax} {'SP' if rev else 'TR'} ev={','.join(evs)}")
    for t, n in terms.items(): print(f"     {t} x{n}")
    if ctx: print(f"     UniProt: {ctx}")
print(len(rows), "flagged", file=sys.stderr)
