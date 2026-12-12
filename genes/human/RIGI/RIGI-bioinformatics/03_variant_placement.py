#!/usr/bin/env python
"""Place RIG-I variants on the protein and on experimental structures.

For every variant in variants.yaml (+ ClinVar P/LP missense, added automatically) compute:
  * wild-type residue check against the canonical UniProt O95786 sequence
  * UniProt domain / motif / binding-site features covering the position
  * membership of structure-derived functional sites (residues within CUTOFF of the nucleotide,
    Mg2+, RNA, Zn2+ in ligand-bound structures)
  * minimum heavy-atom distances to nucleotide, metal fluoride, Mg2+, RNA and to each other
    RIG-I region, in each structure of the panel
  * the autoinhibited CARD2-Hel2i interface, from duck full-length apo RIG-I (4A2W) mapped to human
    numbering through a pairwise alignment (reported with the duck residue for transparency)
  * AlphaFold pLDDT
  * conservation among vertebrate RIG-I orthologues and the residue in human MDA5 / LGP2
  * gnomAD v4 allele counts for the exact change and for any missense at the position
Outputs: results/variant_placement.tsv, results/variant_structure_distances.tsv,
         results/functional_site_residues.tsv, results/duck_apo_card2_hel2i_interface.tsv,
         results/conservation_by_position.tsv
"""
import csv, json, re, collections, sys
import yaml
from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB import NeighborSearch
from Bio.SeqUtils import seq1
from rigi_common import *

CUTOFF = 4.5
SEQ = canonical_seq()
NUC = {"ADP", "ATP", "ANP", "AGS"}
MF = {"BEF", "ALF", "AF3"}
RNA_RES = {"A", "C", "G", "U", "GTP", "GDP", "M7G", "UTP"}  # 5'-terminal GTP/GDP/M7G are part of the RNA ligand
# ligand-bound human structures (chain with the best numbering identity is chosen automatically)
LIGAND_PANEL = ["5E3H", "7JL1", "3ZD7", "4AY2", "5F9H", "7TNX", "8DVR", "8DVS", "7TO2", "6GPG", "9KU4", "4BPB"]

# Structural sub-domain boundaries. Hel1/Hel2 limits are the UniProt PROSITE helicase domains; CARDs and CTD
# are UniProt domains; "Hel2i_region" is simply the sequence between the two UniProt helicase domains,
# and "pincer_region" the sequence between the helicase C-terminal domain and the RLR CTR domain.
def regions():
    f = {(x["type"], x.get("description", "")): (x["location"]["start"]["value"], x["location"]["end"]["value"]) for x in uniprot_features() if x["type"] == "Domain"}
    c1, c2 = f[("Domain", "CARD 1")], f[("Domain", "CARD 2")]
    h1, h2, ctd = f[("Domain", "Helicase ATP-binding")], f[("Domain", "Helicase C-terminal")], f[("Domain", "RLR CTR")]
    return [("CARD1", *c1), ("CARD2", *c2), ("CARD-helicase_linker", c2[1] + 1, h1[0] - 1), ("Hel1", *h1),
            ("Hel2i_region", h1[1] + 1, h2[0] - 1), ("Hel2", *h2), ("pincer_region", h2[1] + 1, ctd[0] - 1), ("CTD", *ctd)]
REG = regions()
def region_of(pos):
    for n, s, e in REG:
        if s <= pos <= e:
            return n
    return "none"

def best_chain(model):
    best = None
    for ch in model:
        n, ok, _ = numbering_check(ch, SEQ)
        if n >= 100 and ok / n > 0.9 and (best is None or n > best[0]):
            best = (n, ch)
    return best[1] if best else None

def atoms_of(model, pred):
    return [a for ch in model for r in ch for a in r if pred(ch, r) and a.element != "H"]

def mind(res, atoms):
    if not atoms:
        return None
    return min(a - b for a in res if a.element != "H" for b in atoms)

def load_variants():
    vs = yaml.safe_load(open(HERE / "variants.yaml"))["variants"]
    seen = {v["protein"] for v in vs}
    for x in json.load(open(DATA / "clinvar_esummary.json")):
        cls = x["germline_classification"]["description"]
        if x["obj_type"] == "single nucleotide variant" and cls in ("Pathogenic", "Likely pathogenic", "Pathogenic/Likely pathogenic"):
            m = re.search(r"\(p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})\)", x["title"])
            if m and m.group(3) != "Ter":
                p = f"{seq1(m.group(1))}{m.group(2)}{seq1(m.group(3))}"
                if p not in seen:
                    seen.add(p)
                    vs.append(dict(protein=p, cdna=re.search(r":(c\.[^ ]+)", x["title"]).group(1), **{"class": "clinvar_only"},
                                   condition="; ".join(t["trait_name"] for t in x["germline_classification"]["trait_set"]), source=x["accession"]))
    return vs

def clinvar_index():
    idx = collections.defaultdict(list)
    for x in json.load(open(DATA / "clinvar_esummary.json")):
        m = re.search(r"\(p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})\)", x["title"])
        if m and x["obj_type"] == "single nucleotide variant" and m.group(3) != "Ter":
            idx[f"{seq1(m.group(1))}{m.group(2)}{seq1(m.group(3))}"].append(
                f"{x['accession']}:{x['germline_classification']['description'] or 'no classification'} ({x['germline_classification']['review_status']})")
    return idx

def gnomad_index():
    g = json.load(open(DATA / "gnomad_r4_gene.json"))["data"]["gene"]
    exact, bypos = {}, collections.defaultdict(list)
    for v in g["variants"]:
        if v["transcript_id"] != g["canonical_transcript_id"] or not v.get("hgvsp"):
            continue
        m = re.match(r"p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})$", v["hgvsp"])
        if not m or v["consequence"] != "missense_variant":
            continue
        ac = sum((v[k] or {}).get("ac", 0) for k in ("exome", "genome"))
        an = max((v[k] or {}).get("an", 0) for k in ("exome", "genome"))
        p = f"{seq1(m.group(1))}{m.group(2)}{seq1(m.group(3))}"
        exact[p] = (ac, an)
        bypos[int(m.group(2))].append(f"{p}:{ac}")
    return exact, bypos, g["gnomad_constraint"], g["canonical_transcript_id"]

def aligner():
    a = PairwiseAligner()
    a.substitution_matrix = substitution_matrices.load("BLOSUM62")
    a.open_gap_score, a.extend_gap_score = -10, -0.5
    a.mode = "global"
    a.end_gap_score = 0  # free end gaps: fragments / length differences
    return a
ALN = aligner()

def map_to_human(other):
    """dict human_pos(1-based) -> (other_pos(1-based), other_aa); plus identity over aligned columns."""
    aln = ALN.align(SEQ, other)[0]
    m, ident, n = {}, 0, 0
    for (hs, he), (os_, oe) in zip(*aln.aligned):
        for i in range(he - hs):
            m[hs + i + 1] = (os_ + i + 1, other[os_ + i])
            n += 1
            ident += SEQ[hs + i] == other[os_ + i]
    return m, (ident / n if n else 0), n

def conservation():
    recs = list(SeqIO.parse(DATA / "rigi_orthologue_candidates.fasta", "fasta"))
    per_species = {}
    for r in recs:
        m = re.search(r"OS=(.+?) OX=(\d+)", r.description)
        if not m or m.group(2) == "9606":
            continue
        mp, ident, n = map_to_human(str(r.seq))
        if ident < 0.35 or n < 0.85 * len(SEQ):
            continue  # not a full-length RIG-I orthologue (fragment or other family member)
        rev = r.id.startswith("sp|")
        key = m.group(2)
        cand = (rev, ident, r.id, m.group(1), mp)
        if key not in per_species or cand[:2] > per_species[key][:2]:
            per_species[key] = cand
    orth = list(per_species.values())
    para = {r.id.split("|")[2]: map_to_human(str(r.seq)) for r in SeqIO.parse(DATA / "human_rlr_paralogues.fasta", "fasta")}
    rows = []
    for pos in range(1, len(SEQ) + 1):
        aas = [o[4][pos][1] if pos in o[4] else "-" for o in orth]
        c = collections.Counter(aas)
        rows.append(dict(position=pos, human_aa=SEQ[pos - 1], n_orthologues=len(orth),
                         frac_identical=round(c[SEQ[pos - 1]] / len(orth), 3) if orth else "",
                         residues_seen="".join(f"{a}{k}" for a, k in c.most_common()),
                         **{f"{k}_aa": (v[0][pos][1] + str(v[0][pos][0]) if pos in v[0] else "-") for k, v in para.items()}))
    with open(RES / "conservation_by_position.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), delimiter="\t"); w.writeheader(); w.writerows(rows)
    species = sorted((o[3], o[2], round(o[1], 3)) for o in orth)
    with open(RES / "orthologues_used.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["species", "uniprot_id", "identity_to_human"]); w.writerows(species)
    return {r["position"]: r for r in rows}, len(orth)

def functional_sites():
    """Residues within CUTOFF of nucleotide / Mg / metal fluoride / RNA / Zn in each ligand-bound structure."""
    site = collections.defaultdict(lambda: collections.defaultdict(set))  # kind -> pos -> {pdb}
    perstruct = {}
    for pid in LIGAND_PANEL:
        model, _ = load(pid)
        ch = best_chain(model)
        if ch is None:
            continue
        prot_atoms = [a for r in ch for a in r if r.id[0] == " " and a.element != "H"]
        ns = NeighborSearch(prot_atoms)
        lig = {
            "nucleotide": atoms_of(model, lambda c, r: r.get_resname() in NUC),
            "metal_fluoride": atoms_of(model, lambda c, r: r.get_resname() in MF),
            "Mg": atoms_of(model, lambda c, r: r.get_resname() == "MG"),
            "Zn": atoms_of(model, lambda c, r: r.get_resname() == "ZN"),
            "RNA": atoms_of(model, lambda c, r: r.get_resname() in RNA_RES and c.id != ch.id or (r.get_resname() in {"GTP", "GDP", "M7G", "UTP"})),
        }
        # keep only ligands near the chosen chain (multi-copy asymmetric units)
        for k, ats in lig.items():
            near = [a for a in ats if ns.search(a.coord, 8.0)]
            lig[k] = near
            for a in near:
                for b in ns.search(a.coord, CUTOFF):
                    site[k][b.get_parent().id[1]].add(pid)
        perstruct[pid] = (ch, lig)
    rows = []
    for k in site:
        for pos in sorted(site[k]):
            rows.append(dict(site=k, position=pos, aa=SEQ[pos - 1], region=region_of(pos), n_structures=len(site[k][pos]), structures=",".join(sorted(site[k][pos]))))
    with open(RES / "functional_site_residues.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), delimiter="\t"); w.writeheader(); w.writerows(rows)
    return site, perstruct

def duck_interface():
    """CARD2-Hel2i (and any CARD-helicase) contacts in duck full-length apo RIG-I, 4A2W, in human numbering."""
    model, _ = load("4A2W")
    out = []
    for ch in model:
        res = polymer_residues(ch)
        nums = sorted(res)
        dseq = "".join(res[n][0] for n in nums)
        mp, ident, n = map_to_human(dseq)          # human pos -> (index into dseq, aa)
        idx2h = {v[0]: h for h, v in mp.items()}
        d2h = {nums[i - 1]: idx2h[i] for i in idx2h}   # duck author number -> human number
        atoms = [a for nn in nums for a in res[nn][1] if a.element != "H"]
        ns = NeighborSearch(atoms)
        pairs = set()
        for a, b in ns.search_all(CUTOFF):
            ra, rb = a.get_parent(), b.get_parent()
            da, db = ra.id[1], rb.id[1]
            if da not in d2h or db not in d2h:
                continue
            ha, hb = d2h[da], d2h[db]
            if region_of(ha).startswith("CARD") != region_of(hb).startswith("CARD"):
                if region_of(hb).startswith("CARD"):
                    ha, hb, ra, rb = hb, ha, rb, ra
                pairs.add((ch.id, ha, SEQ[ha - 1], f"{seq1(ra.get_resname())}{ra.id[1]}", region_of(ha), hb, SEQ[hb - 1], f"{seq1(rb.get_resname())}{rb.id[1]}", region_of(hb)))
        out += sorted(pairs)
        ident_s = f"{ident:.3f}"
    with open(RES / "duck_apo_card2_hel2i_interface.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["chain_4A2W", "human_CARD_pos", "human_aa", "duck_residue", "region", "human_partner_pos", "human_partner_aa", "duck_partner_residue", "partner_region"])
        w.writerows(out)
    return out, ident_s

def alphafold_plddt():
    model, _ = load("AF", DATA / "alphafold_model.cif")
    ch = next(iter(model))
    return {r.id[1]: r["CA"].get_bfactor() for r in ch if "CA" in r}, ch

def main():
    vs = load_variants()
    cons, n_orth = conservation()
    site, perstruct = functional_sites()
    duck, duck_ident = duck_interface()
    plddt, afch = alphafold_plddt()
    gx, gpos, constraint, tx = gnomad_index()
    cv = clinvar_index()
    feats = uniprot_features()
    place, dist = [], []
    for v in vs:
        m = re.match(r"([A-Z])(\d+)([A-Z])$", v["protein"])
        wt, pos, mt = m.group(1), int(m.group(2)), m.group(3)
        ok = SEQ[pos - 1] == wt
        fts = [f"{f['type']}:{f.get('description') or f.get('ligand', {}).get('name', '')}[{f['location']['start']['value']}-{f['location']['end']['value']}]"
               for f in feats if f["type"] in ("Motif", "Binding site", "Modified residue", "Cross-link", "Mutagenesis", "Natural variant")
               and f["location"]["start"]["value"] <= pos <= f["location"]["end"]["value"]]
        sites = [f"{k}({len(site[k][pos])}/{len(perstruct)} structures)" for k in site if pos in site[k]]
        duck_c = sorted({f"{p[5]}{''}{p[6]}" if p[1] == pos else f"{p[1]}{p[2]}" for p in duck if pos in (p[1], p[5])})
        c = cons[pos]
        ac, an = gx.get(v["protein"], (0, None))
        place.append(dict(variant=v["protein"], cdna=v.get("cdna") or "", variant_class=v["class"], condition=v["condition"], source=v["source"],
                          wt_matches_O95786=ok, canonical_aa=SEQ[pos - 1], region=region_of(pos), uniprot_features="; ".join(fts),
                          structure_site_membership="; ".join(sites) or "none within %.1f A" % CUTOFF,
                          duck_apo_CARD_helicase_interface_partners=",".join(duck_c),
                          alphafold_pLDDT=round(plddt.get(pos, float("nan")), 1),
                          orthologue_identity=f"{c['frac_identical']} (n={n_orth}; {c['residues_seen']})",
                          MDA5_aligned=c.get("IFIH1_HUMAN_aa", ""), LGP2_aligned=c.get("DHX58_HUMAN_aa", ""),
                          gnomAD_v4_exact_AC=ac, gnomAD_v4_AN=an or "", gnomAD_other_missense_at_position=",".join(x for x in gpos.get(pos, []) if not x.startswith(v["protein"] + ":")),
                          clinvar="; ".join(cv.get(v["protein"], [])) or "not in ClinVar"))
        for pid, (ch, lig) in perstruct.items():
            res = polymer_residues(ch)
            if pos not in res:
                dist.append(dict(variant=v["protein"], pdb=pid, chain=ch.id, residue_in_structure="not modelled"))
                continue
            a1, r = res[pos]
            row = dict(variant=v["protein"], pdb=pid, chain=ch.id, residue_in_structure=f"{a1}{pos}")
            for k, ats in lig.items():
                d = mind(r, ats)
                row[f"min_dist_{k}_A"] = "" if d is None else round(float(d), 2)
            # contacts with residues of other regions of the same chain
            ns = NeighborSearch([a for rr in ch for a in rr if rr.id[0] == " " and a.element != "H"])
            partners = set()
            for a in r:
                for b in ns.search(a.coord, CUTOFF):
                    q = b.get_parent().id[1]
                    if abs(q - pos) > 4:
                        partners.add((q, f"{seq1(b.get_parent().get_resname())}{q}[{region_of(q)}]"))
            row["contacts_gt4_residues_away"] = ",".join(p[1] for p in sorted(partners))
            dist.append(row)
    with open(RES / "variant_placement.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, list(place[0]), delimiter="\t"); w.writeheader(); w.writerows(place)
    cols = ["variant", "pdb", "chain", "residue_in_structure", "min_dist_nucleotide_A", "min_dist_metal_fluoride_A", "min_dist_Mg_A", "min_dist_RNA_A", "min_dist_Zn_A", "contacts_gt4_residues_away"]
    with open(RES / "variant_structure_distances.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, cols, delimiter="\t"); w.writeheader(); w.writerows(dist)
    summ = dict(canonical_transcript=tx, gnomad_constraint=constraint, n_orthologue_species=n_orth, duck_4A2W_identity_to_human=duck_ident,
                regions=[dict(name=n, start=s, end=e) for n, s, e in REG], n_variants=len(vs))
    (RES / "summary.json").write_text(json.dumps(summ, indent=1))
    print(json.dumps(summ)[:600])

if __name__ == "__main__":
    main()
