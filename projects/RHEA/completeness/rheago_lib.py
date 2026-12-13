import csv, re, collections, json
def load_dirs(D):
    tomaster={}
    for r in csv.DictReader(open(f"{D}/rhea-directions.tsv"),delimiter="\t"):
        for k in ("RHEA_ID_MASTER","RHEA_ID_LR","RHEA_ID_RL","RHEA_ID_BI"): tomaster[r[k]]=r["RHEA_ID_MASTER"]
    return tomaster
def load_sp(D):
    sp=collections.defaultdict(set)
    for r in csv.DictReader(open(f"{D}/rhea2uniprot_sprot.tsv"),delimiter="\t"): sp[r["MASTER_ID"]].add(r["ID"])
    return sp
def load_rhea(D):
    eq={}
    for r in csv.DictReader(open(f"{D}/rhea_all.tsv"),delimiter="\t"):
        eq[r["Reaction identifier"].split(":")[1]]=r["Equation"]
    ec=collections.defaultdict(set)
    for r in csv.DictReader(open(f"{D}/rhea2ec.tsv"),delimiter="\t"): ec[r["MASTER_ID"]].add(r["ID"])
    return eq,ec
def parse_obo(path):
    terms={}; cur=None
    for line in open(path):
        line=line.rstrip("\n")
        if line.startswith("["):
            cur={"stanza":line,"xrefs":[],"isa":[],"obs":False,"ns":None,"def":""}; continue
        if cur is None or cur["stanza"]!="[Term]": continue
        if line.startswith("id: "): cur["id"]=line[4:]; terms[cur["id"]]=cur
        elif line.startswith("name: "): cur["name"]=line[6:]
        elif line.startswith("namespace: "): cur["ns"]=line[11:]
        elif line.startswith("def: "): cur["def"]=line[5:]
        elif line.startswith("is_obsolete: true"): cur["obs"]=True
        elif line.startswith("is_a: "): cur["isa"].append(line[6:16])
        elif line.startswith("intersection_of: GO:"): cur["isa"].append(line[17:27])
        elif line.startswith("xref: "):
            m=re.match(r"xref: (RHEA|EC):([\d.\-n]+)(?: \{source=\"([^\"]+)\"\})?",line)
            if m: cur["xrefs"].append((m.group(1),m.group(2),m.group(3)))
    return terms
def ancestors(terms):
    memo={}
    def anc(t):
        if t in memo: return memo[t]
        memo[t]=set()
        s={t}
        for p in terms.get(t,{}).get("isa",[]): s|=anc(p)
        memo[t]=s; return s
    return anc

# --- shared by subunit_consistency.py and subunit_flag_eval.py ---
# A GO CC term counts as a specific complex only if it has at most this many is_a children; generic grouping
# terms (protein-containing complex, catalytic complex, membrane protein complex, ...) have many. Terms absent
# from the ontology (obsolete ids, alt_ids) are treated as not specific.
GENERIC_CC_CHILDREN = 10
def specific_cc_test(terms):
    kids = collections.Counter(p for t in terms.values() for p in t["isa"])
    unknown = collections.Counter()
    def specific(t):
        if t not in terms or terms[t]["obs"]:
            unknown[t] += 1
            return False
        return kids[t] <= GENERIC_CC_CHILDREN
    return specific, unknown
CT_DOWNLOAD_LIMIT = 200000  # downloadLimit in fetch_data.sh's QuickGO contributes_to query
def load_contributes_to(D):
    """Rows of goa_contributes_to_mf.tsv. A QuickGO downloadSearch that hits its limit returns a truncated file
    without error, so refuse a file at the limit, and compare with the numberOfHits probe when fetch_data.sh wrote one."""
    rows = list(csv.DictReader(open(f"{D}/goa_contributes_to_mf.tsv"), delimiter="\t"))
    if len(rows) >= CT_DOWNLOAD_LIMIT:
        raise SystemExit(f"goa_contributes_to_mf.tsv has {len(rows)} rows, at the download limit: probably truncated")
    try:
        hits = int(open(f"{D}/goa_contributes_to_mf_hits.txt").read().split()[-1])
    except FileNotFoundError:
        hits = None
    if hits is not None and hits != len(rows):
        raise SystemExit(f"goa_contributes_to_mf.tsv has {len(rows)} rows but QuickGO reported {hits} hits")
    return rows, hits
