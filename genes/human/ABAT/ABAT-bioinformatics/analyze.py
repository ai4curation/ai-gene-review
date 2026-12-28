"""Place variants on the protein: sequence check, features, structure metrics, conservation.

Usage: python analyze.py config.yaml
Reads data/ (from fetch_data.py) and writes results/. Prints nothing that is a conclusion.
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import yaml
from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB import MMCIFParser, NeighborSearch, PDBParser, ShrakeRupley
from Bio.SeqUtils import seq1

DATA, OUT = Path("data"), Path("results")
AA3 = {"Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q", "Glu": "E", "Gly": "G", "His": "H", "Ile": "I",
       "Leu": "L", "Lys": "K", "Met": "M", "Phe": "F", "Pro": "P", "Ser": "S", "Thr": "T", "Trp": "W", "Tyr": "Y", "Val": "V", "Ter": "*"}
MAXASA = {"A": 129, "R": 274, "N": 195, "D": 193, "C": 167, "Q": 225, "E": 223, "G": 104, "H": 224, "I": 197, "L": 201, "K": 236,
          "M": 224, "F": 240, "P": 159, "S": 155, "T": 172, "W": 285, "Y": 263, "V": 174}  # Tien et al. 2013 theoretical


def aligner():
    a = PairwiseAligner()
    a.substitution_matrix = substitution_matrices.load("BLOSUM62")
    a.open_gap_score, a.extend_gap_score, a.mode = -10, -0.5, "global"
    a.end_gap_score = 0  # free end gaps
    return a


def pos_map(a_seq, b_seq):
    """1-based map position-in-a -> position-in-b (aligned columns only), plus identity over aligned columns."""
    aln = aligner().align(a_seq, b_seq)[0]
    m, ident, n = {}, 0, 0
    for (a0, a1), (b0, b1) in zip(*aln.aligned):
        for i, j in zip(range(a0, a1), range(b0, b1)):
            m[i + 1] = j + 1
            n += 1
            ident += a_seq[i] == b_seq[j]
    return m, ident / n if n else 0.0, n


def read_fasta(acc):
    return str(next(SeqIO.parse(DATA / f"{acc}.fasta", "fasta")).seq)


def structure_metrics(cfg, human, pig):
    st = cfg["structure"]
    s = MMCIFParser(QUIET=True).get_structure("x", DATA / f"{st['pdb_id']}-assembly1.cif")
    model = s[0]
    prot_chains = [c for c in model if sum(1 for r in c if r.id[0] == " ") > 50]
    cof = [r for c in model for r in c if r.get_resname() in st["cofactor_resnames"]]
    clus = [r for c in model for r in c if r.get_resname() in st["cluster_resnames"]]
    ref = prot_chains[0]
    # partner = protein chain with most atoms within 4 A of ref chain
    ns_all = NeighborSearch([a for c in prot_chains for r in c if r.id[0] == " " for a in r])
    contact = Counter()
    for r in ref:
        if r.id[0] != " ":
            continue
        for a in r:
            for b in ns_all.search(a.coord, 4.0):
                ch = b.get_parent().get_parent().id
                if ch != ref.id:
                    contact[ch] += 1
    partner = model[contact.most_common(1)[0][0]]
    # chain residue -> pig UniProt numbering by alignment of observed sequence to the UniProt sequence
    res = [r for r in ref if r.id[0] == " "]
    obs = "".join(seq1(r.get_resname()) for r in res)
    o2p, ident_obs, _ = pos_map(obs, pig)
    p2h, ident_ph, n_ph = pos_map(pig, human)
    # SASA: monomer alone vs in dimer
    sr = ShrakeRupley()
    import copy
    mono = copy.deepcopy(ref)
    for r in list(mono):
        if r.id[0] != " ":
            mono.detach_child(r.id)
    sr.compute(mono, level="R")
    dimer_atoms_struct = copy.deepcopy(model)
    for c in list(dimer_atoms_struct):
        if c.id not in (ref.id, partner.id):
            dimer_atoms_struct.detach_child(c.id)
        else:
            for r in list(c):
                if r.id[0] != " ":
                    c.detach_child(r.id)
    sr.compute(dimer_atoms_struct, level="R")
    cof_atoms = [a for r in cof for a in r]
    clus_atoms = [a for r in clus for a in r]
    partner_atoms = [a for r in partner if r.id[0] == " " for a in r]
    ns_partner = NeighborSearch(partner_atoms)
    ns_ref = NeighborSearch([a for r in res for a in r])
    author2human = {}
    rows = {}
    for k, r in enumerate(res, start=1):
        pp = o2p.get(k)
        hp = p2h.get(pp) if pp else None
        if not hp:
            continue
        author2human[r.id[1]] = hp
    for k, r in enumerate(res, start=1):
        pp = o2p.get(k)
        hp = p2h.get(pp) if pp else None
        if not hp:
            continue
        coords = np.array([a.coord for a in r])

        def mind(atoms):
            if not atoms:
                return None
            d = np.linalg.norm(coords[:, None, :] - np.array([a.coord for a in atoms])[None, :, :], axis=2)
            return round(float(d.min()), 2)
        aa = seq1(r.get_resname())
        sasa_m = mono[r.id].sasa
        sasa_d = dimer_atoms_struct[ref.id][r.id].sasa
        near = set()
        for a in r:
            for b in ns_ref.search(a.coord, 4.0):
                rr = b.get_parent()
                if rr is not r and abs(rr.id[1] - r.id[1]) > 1:
                    near.add(f"{seq1(rr.get_resname())}{author2human.get(rr.id[1], '?')}")
            for b in ns_partner.search(a.coord, 4.0):
                rr = b.get_parent()
                near.add(f"{seq1(rr.get_resname())}{'?'}'".replace("?'", f"{rr.id[1]}(pdb)'"))
        rows[hp] = dict(pdb_author_resnum=r.id[1], pig_uniprot_pos=pp, pdb_aa=aa,
                        dist_PLP=mind(cof_atoms), dist_FeS=mind(clus_atoms), dist_partner_chain=mind(partner_atoms),
                        rsa_monomer=round(sasa_m / MAXASA.get(aa, 200), 2), rsa_dimer=round(sasa_d / MAXASA.get(aa, 200), 2),
                        neighbours_4A=";".join(sorted(near)))
    meta = dict(pdb=st["pdb_id"], ref_chain=ref.id, partner_chain=partner.id, n_protein_chains=len(prot_chains),
                n_cofactor=len(cof), n_cluster=len(clus), observed_vs_pig_uniprot_identity=round(ident_obs, 4),
                pig_vs_human_identity=round(ident_ph, 4), aligned_columns=n_ph,
                author_minus_uniprot_offsets=dict(Counter(r.id[1] - o2p[k] for k, r in enumerate(res, start=1) if k in o2p)))
    # cluster ligands: residues (either chain) within 3 A of the Fe-S cluster
    lig = []
    for c in (ref, partner):
        for r in c:
            if r.id[0] != " ":
                continue
            d = min((np.linalg.norm(a.coord - b.coord) for a in r for b in clus_atoms), default=99)
            if d < 3.0:
                lig.append(f"{c.id}:{seq1(r.get_resname())}{r.id[1]}(pdb)={author2human.get(r.id[1])}(human) {d:.2f}A")
    meta["cluster_ligand_residues"] = sorted(set(lig))
    # which subunit supplies each PLP contact, relative to the subunit whose lysine forms the Schiff base
    plp_site = {}
    for plp in cof:
        dl = {c.id: min((float(np.linalg.norm(a.coord - b.coord)), r.id[1]) for r in c if r.id[0] == " " and r.get_resname() == "LYS" for a in r for b in plp) for c in (ref, partner)}
        owner = min(dl, key=lambda k: dl[k][0])
        if owner != ref.id:
            continue
        for c in (ref, partner):
            near = []
            for r in c:
                if r.id[0] != " ":
                    continue
                d = min(float(np.linalg.norm(a.coord - b.coord)) for a in r for b in plp)
                if d < 4.0:
                    near.append(f"{seq1(r.get_resname())}{author2human.get(r.id[1], '?')}:{d:.2f}")
            plp_site["same_subunit_as_schiff_base_lysine" if c.id == owner else "partner_subunit"] = near
        plp_site["schiff_base_lysine_human_pos"] = author2human.get(dl[owner][1])
    meta["plp_contacts_within_4A_by_subunit"] = plp_site
    return rows, meta, author2human


def ligand_contacts(cfg, author2human):
    """Residues within 4 A of bound inhibitor/substrate-analogue heteroatoms in the extra structures."""
    st = cfg["structure"]
    skip = set(st["cofactor_resnames"]) | set(st["cluster_resnames"]) | {"HOH", "SO4", "GOL", "ACT", "EDO", "CL", "NA"}
    out = defaultdict(set)
    for pdb in st.get("extra_pdb_ids", []):
        s = MMCIFParser(QUIET=True).get_structure(pdb, DATA / f"{pdb}-assembly1.cif")
        atoms = [a for c in s[0] for r in c if r.id[0] == " " for a in r]
        ns = NeighborSearch(atoms)
        for c in s[0]:
            for r in c:
                if r.id[0] == " " or r.get_resname() in skip:
                    continue
                for a in r:
                    for b in ns.search(a.coord, 4.0):
                        rr = b.get_parent()
                        hp = author2human.get(rr.id[1])
                        if hp:
                            out[hp].add(f"{pdb}:{r.get_resname()}")
    return {k: ";".join(sorted(v)) for k, v in out.items()}


def uniprot_features(acc):
    j = json.loads((DATA / f"{acc}.json").read_text())
    feats = defaultdict(list)
    for f in j["features"]:
        s, e = f["location"]["start"]["value"], f["location"]["end"]["value"]
        if f["type"] in ("Natural variant", "Sequence conflict"):
            continue
        desc = f.get("description") or (f.get("ligand", {}) or {}).get("name", "")
        for p in range(s, e + 1) if f["type"] in ("Transit peptide", "Binding site", "Modified residue", "Disulfide bond", "Active site", "Mutagenesis") else []:
            feats[p].append(f"{f['type']}:{desc}".strip(":"))
    return feats


def interpro_domains(acc):
    j = json.loads((DATA / f"{acc}-interpro.json").read_text())
    out = []
    for r in j.get("results", []):
        md = r["metadata"]
        for pr in r["proteins"]:
            for loc in pr["entry_protein_locations"]:
                for fr in loc["fragments"]:
                    out.append((md["source_database"], md["accession"], md["name"], fr["start"], fr["end"]))
    return sorted(set(out))


def nmd_model(gene):
    tx = json.loads((DATA / f"ensembl_transcript_{gene}.json").read_text())
    cds = (DATA / f"ensembl_cds_{gene}.txt").read_text().strip()
    strand = tx["strand"]
    tr = tx["Translation"]
    exons = sorted(tx["Exon"], key=lambda e: e["start"], reverse=(strand == -1))
    lens, pos = [], 0
    for e in exons:
        s, en = max(e["start"], tr["start"]), min(e["end"], tr["end"])
        if s <= en:
            lens.append(en - s + 1)
    junctions = list(np.cumsum(lens)[:-1])  # CDS coordinate of last base before each junction
    return dict(transcript=tx["id"], cds=cds, cds_len=len(cds), n_coding_exons=len(lens), coding_exon_lengths=lens,
                last_junction_cds_pos=int(junctions[-1]) if junctions else None, junctions=[int(x) for x in junctions])


def exon_of(cdspos, nm):
    for i, j in enumerate(nm["junctions"] + [nm["cds_len"]], start=1):
        if cdspos <= j:
            return i


def truncation(hgvsc, nm):
    """Return (ptc_codon, new_tail_len, note) for nonsense / simple frameshift HGVS c. strings on the MANE CDS."""
    cds = nm["cds"]
    c = hgvsc.split(":")[-1]
    m = re.fullmatch(r"c\.(\d+)([ACGT])>([ACGT])", c)
    mut = None
    if m:
        p, ref, alt = int(m[1]), m[2], m[3]
        if cds[p - 1] != ref:
            return None, None, f"REF_MISMATCH cds[{p}]={cds[p-1]}"
        mut = cds[:p - 1] + alt + cds[p:]
    m = re.fullmatch(r"c\.(\d+)(?:_(\d+))?del[ACGT]*", c)
    if m:
        a, b = int(m[1]), int(m[2] or m[1])
        mut = cds[:a - 1] + cds[b:]
    m = re.fullmatch(r"c\.(\d+)(?:_(\d+))?dup[ACGT]*", c)
    if m:
        a, b = int(m[1]), int(m[2] or m[1])
        mut = cds[:b] + cds[a - 1:b] + cds[b:]
    m = re.fullmatch(r"c\.(\d+)_(\d+)ins([ACGT]+)", c)
    if m:
        mut = cds[:int(m[1])] + m[3] + cds[int(m[1]):]
    m = re.fullmatch(r"c\.(\d+)(?:_(\d+))?delins([ACGT]+)", c)
    if m:
        a, b = int(m[1]), int(m[2] or m[1])
        mut = cds[:a - 1] + m[3] + cds[b:]
    if mut is None:
        return None, None, "not_modelled"
    from Bio.Seq import Seq
    prot = str(Seq(mut[: len(mut) // 3 * 3]).translate())
    stop = prot.find("*")
    if stop == -1:
        return None, None, "no_stop_in_cds(read-through into 3'UTR)"
    ptc_codon = stop + 1
    if ptc_codon * 3 >= len(mut) - 2 and len(mut) == len(cds):
        return None, None, "no_premature_stop"
    ptc_cds = ptc_codon * 3
    lj = nm["last_junction_cds_pos"]
    # shift between mutant and reference coordinates is small; classify on the mutant coordinate
    rule = "NMD_predicted" if ptc_cds < lj - 50 else "NMD_escape_predicted(last exon or <=50 nt upstream of last junction)"
    return ptc_codon, len(cds) // 3 - 1, rule


def parse_p(hgvsp):
    m = re.search(r"p\.\(?([A-Z][a-z]{2})(\d+)(fs|[A-Z][a-z]{2}|=|\*)", hgvsp or "")
    if not m:
        return None
    return AA3.get(m[1]), int(m[2]), AA3.get(m[3], m[3])


def main(cfg_path):
    global OUT
    cfg = yaml.safe_load(open(cfg_path))
    OUT = Path(cfg.get("output_dir", "results"))
    OUT.mkdir(exist_ok=True)
    acc = cfg["target"]["uniprot"]
    human = read_fasta(acc)
    pig = read_fasta(cfg["structure"]["pdb_uniprot"])
    srows, smeta, a2h = structure_metrics(cfg, human, pig)
    lig = ligand_contacts(cfg, a2h)
    feats = uniprot_features(acc)
    doms = interpro_domains(acc)
    # AlphaFold pLDDT
    plddt = {}
    for r in PDBParser(QUIET=True).get_structure("af", DATA / f"AF-{acc}.pdb")[0].get_residues():
        plddt[r.id[1]] = round(float(next(iter(r)).bfactor), 1)
    am = {}
    amp = DATA / f"AF-{acc}-alphamissense.csv"
    if amp.exists():
        for row in csv.DictReader(open(amp)):
            am[row["protein_variant"]] = (float(row["am_pathogenicity"]), row["am_class"])
    # conservation by pairwise projection
    cons, ortho_meta = defaultdict(dict), {}
    for o, label in cfg["orthologs"].items():
        p = DATA / f"{o}.fasta"
        if not p.exists():
            ortho_meta[o] = dict(label=label, status="not_retrieved")
            continue
        oseq = read_fasta(o)
        m, ident, n = pos_map(human, oseq)
        ortho_meta[o] = dict(label=label, identity_to_target=round(ident, 3), aligned_columns=n, length=len(oseq))
        for hp, op in m.items():
            cons[hp][o] = oseq[op - 1]
    with open(OUT / "residue_table.tsv", "w") as fh:
        w = csv.writer(fh, delimiter="\t")
        orth = [o for o in cfg["orthologs"] if ortho_meta[o].get("status") != "not_retrieved"]
        w.writerow(["pos", "aa", "uniprot_features", "domains", "plddt", "pdb_author_resnum", "pig_uniprot_pos", "pdb_aa", "dist_PLP", "dist_FeS",
                    "dist_partner_chain", "rsa_monomer", "rsa_dimer", "inhibitor_contacts", "n_orthologs_identical", "n_orthologs_aligned",
                    "mean_alphamissense", *orth, "neighbours_4A"])
        for i, aa in enumerate(human, start=1):
            s = srows.get(i, {})
            col = [cons[i].get(o, "-") for o in orth]
            ams = [v[0] for k, v in am.items() if k[1:-1] == str(i)]
            d = ";".join(sorted({f"{a}:{n}" for db, a, n, st_, en in doms if st_ <= i <= en and db in ("pfam", "cathgene3d", "ncbifam", "panther")}))
            w.writerow([i, aa, "|".join(feats.get(i, [])), d, plddt.get(i, ""), s.get("pdb_author_resnum", ""), s.get("pig_uniprot_pos", ""),
                        s.get("pdb_aa", ""), s.get("dist_PLP", ""), s.get("dist_FeS", ""), s.get("dist_partner_chain", ""), s.get("rsa_monomer", ""),
                        s.get("rsa_dimer", ""), lig.get(i, ""), sum(c == aa for c in col), sum(c != "-" for c in col),
                        round(float(np.mean(ams)), 3) if ams else "", *col, s.get("neighbours_4A", "")])
    nm = nmd_model(cfg["target"]["gene"])
    # ---- variants ----
    variants = []
    litf = Path(cfg.get("literature_variants_file", ""))
    if litf.is_file():
        for v in yaml.safe_load(litf.read_text()) or []:
            variants.append(dict(source="literature", hgvsc=v.get("hgvsc", ""), hgvsp=v.get("hgvsp", ""), classification="reported in patients",
                                 extra=";".join(str(x) for x in v.get("pmids", []))))
    for uid, r in json.loads((DATA / f"clinvar_summaries_{cfg['target']['gene']}.json").read_text()).items():
        vs = (r.get("variation_set") or [{}])[0]
        m = re.search(r"\(p\.[^)]+\)", r["title"])
        variants.append(dict(source="clinvar", hgvsc=vs.get("cdna_change", ""), hgvsp=m[0].strip("()") if m else "",
                             classification=r["germline_classification"]["description"],
                             extra=f"VCV{int(r['accession'][3:]) if r.get('accession','').startswith('VCV') else uid};{r['germline_classification']['review_status']};{','.join(r.get('molecular_consequence_list', []))};{r.get('obj_type','')}"))
    g = json.loads((DATA / f"gnomad_{cfg['target']['gene']}.json").read_text())["data"]["gene"]
    mane = g["mane_select_transcript"]["ensembl_id"]
    for v in g["variants"]:
        if v["transcript_id"] != mane or not v.get("hgvsp") and v["consequence"] not in ("splice_donor_variant", "splice_acceptor_variant"):
            continue
        ac = sum((v[k] or {}).get("ac", 0) for k in ("exome", "genome"))
        an = max(((v[k] or {}).get("an", 0) for k in ("exome", "genome")), default=0)
        hom = sum((v[k] or {}).get("homozygote_count", 0) for k in ("exome", "genome"))
        if v["consequence"] == "synonymous_variant":
            continue
        variants.append(dict(source="gnomad_v4", hgvsc=v["hgvsc"], hgvsp=v.get("hgvsp") or "", classification=v["consequence"],
                             extra=f"{v['variant_id']};AC={ac};AN_max={an};hom={hom};lof={v.get('lof')}"))
    with open(OUT / "variant_table.tsv", "w") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["source", "hgvsc", "hgvsp", "classification", "extra", "pos", "ref_in_canonical_seq", "ref_matches", "alt", "uniprot_features", "domains",
                    "plddt", "pig_pdb_author_resnum", "dist_PLP", "dist_FeS", "dist_partner_chain", "rsa_monomer", "rsa_dimer", "inhibitor_contacts",
                    "n_orthologs_identical", "bacterial_homolog_aa", "paralog_outgroup_aa", "alphamissense", "am_class", "coding_exon", "ptc_codon", "nmd_rule", "neighbours_4A"])
        for v in variants:
            pp = parse_p(v["hgvsp"])
            row = [v["source"], v["hgvsc"], v["hgvsp"], v["classification"], v["extra"]]
            cm = re.search(r"c\.(\d+)", v["hgvsc"] or "")
            ex = exon_of(int(cm[1]), nm) if cm and int(cm[1]) <= nm["cds_len"] else ""
            ptc, _, rule = (None, None, "")
            if re.search(r"Ter|fs|\*", v["hgvsp"] or "") or (v["hgvsc"] and re.search(r"del|dup|ins", v["hgvsc"]) and "+" not in v["hgvsc"] and "-" not in v["hgvsc"]):
                ptc, _, rule = truncation(v["hgvsc"], nm)
            if pp and pp[0]:
                ref, pos, alt = pp
                s = srows.get(pos, {})
                col = {o: cons[pos].get(o, "-") for o in cfg["orthologs"]}
                okref = pos <= len(human) and human[pos - 1] == ref
                a = am.get(f"{ref}{pos}{alt}", ("", ""))
                d = ";".join(sorted({f"{a_}:{n}" for db, a_, n, st_, en in doms if st_ <= pos <= en and db in ("pfam", "cathgene3d")}))
                row += [pos, human[pos - 1] if pos <= len(human) else "", okref, alt, "|".join(feats.get(pos, [])), d, plddt.get(pos, ""),
                        s.get("pdb_author_resnum", ""), s.get("dist_PLP", ""), s.get("dist_FeS", ""), s.get("dist_partner_chain", ""),
                        s.get("rsa_monomer", ""), s.get("rsa_dimer", ""), lig.get(pos, ""),
                        sum(c == human[pos - 1] for c in col.values()) if pos <= len(human) else "", col.get(cfg.get("bacterial_homolog", ""), ""), col.get(cfg.get("paralog_outgroup", ""), ""),
                        a[0], a[1], ex, ptc or "", rule, s.get("neighbours_4A", "")]
            else:
                row += [""] * 19 + [ex, ptc or "", rule, ""]
            w.writerow(row)
    summary = dict(target=acc, target_length=len(human), structure=smeta, orthologs=ortho_meta,
                   interpro_domains=[dict(db=a, acc=b, name=c, start=d, end=e) for a, b, c, d, e in doms],
                   gnomad_constraint=g["gnomad_constraint"], mane=g["mane_select_transcript"],
                   nmd_model={k: v for k, v in nm.items() if k != "cds"},
                   cds_translation_matches_uniprot=None, alphafold_mean_plddt=round(float(np.mean(list(plddt.values()))), 1),
                   variant_counts=dict(Counter((v["source"], v["classification"]) and f"{v['source']}|{v['classification']}" for v in variants)))
    # population LoF burden and class comparison (descriptive statistics only)
    def _num(pat, text):
        m_ = re.search(pat, text)
        return int(m_[1]) if m_ else 0
    lof = [v for v in variants if v["source"] == "gnomad_v4" and "lof=HC" in v["extra"]]
    ac_sum = sum(_num(r"AC=(\d+)", v["extra"]) for v in lof)
    an_max = max((_num(r"AN_max=(\d+)", v["extra"]) for v in lof), default=0)
    q = ac_sum / an_max if an_max else None
    summary["gnomad_high_confidence_lof"] = dict(n_variants=len(lof), allele_count_sum=ac_sum, an_max=an_max, cumulative_allele_frequency=q,
                                                 carrier_frequency_1_in=round(1 / (2 * q)) if q else None,
                                                 expected_biallelic_lof_births_1_in=round(1 / q ** 2) if q else None,
                                                 homozygotes=sum(_num(r"hom=(\d+)", v["extra"]) for v in lof))
    def _cls(pred):
        pos = sorted({parse_p(v["hgvsp"])[1] for v in variants if pred(v) and parse_p(v["hgvsp"]) and parse_p(v["hgvsp"])[2] not in ("fs", "*", "=", None)
                      and parse_p(v["hgvsp"])[1] <= len(human) and human[parse_p(v["hgvsp"])[1] - 1] == parse_p(v["hgvsp"])[0]})
        vals = [srows[p] for p in pos if p in srows]
        def med(k):
            x = [r[k] for r in vals if r.get(k) is not None]
            return round(float(np.median(x)), 2) if x else None
        return dict(n_positions=len(pos), positions=pos, median_dist_PLP=med("dist_PLP"), median_dist_partner_chain=med("dist_partner_chain"),
                    median_rsa_monomer=med("rsa_monomer"), n_buried_rsa_lt_0_1=int(sum(r["rsa_monomer"] < 0.1 for r in vals)),
                    n_within_8A_of_PLP_or_partner=int(sum((r["dist_PLP"] or 99) < 8 or (r["dist_partner_chain"] or 99) < 4 for r in vals)))
    gv = Path("genomic_variants.yaml")
    if gv.is_file():
        hits = []
        for v in yaml.safe_load(gv.read_text()) or []:
            if not v.get("pos_grch38"):
                continue
            vid = f"{v['chrom']}-{v['pos_grch38']}-{v['ref']}-{v['alt']}"
            for x in g["variants"]:
                if x["variant_id"] == vid:
                    hits.append(dict(label=v["label"], variant_id=vid, gnomad_transcript=x["transcript_id"], hgvsc=x["hgvsc"], hgvsp=x["hgvsp"],
                                     allele_count=sum((x[k] or {}).get("ac", 0) for k in ("exome", "genome")),
                                     homozygotes=sum((x[k] or {}).get("homozygote_count", 0) for k in ("exome", "genome"))))
        summary["gnomad_at_coordinate_only_variants"] = hits
    summary["missense_class_comparison"] = dict(
        patient_or_clinvar_PLP=_cls(lambda v: v["source"] == "literature" or (v["source"] == "clinvar" and "athogenic" in v["classification"] and "Conflicting" not in v["classification"] and "missense" in v["extra"])),
        gnomad_homozygous=_cls(lambda v: v["source"] == "gnomad_v4" and v["classification"] == "missense_variant" and _num(r"hom=(\d+)", v["extra"]) > 0),
        gnomad_all_missense=_cls(lambda v: v["source"] == "gnomad_v4" and v["classification"] == "missense_variant"))
    from Bio.Seq import Seq
    summary["cds_translation_matches_uniprot"] = str(Seq(nm["cds"]).translate()).rstrip("*") == human
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1, default=str))


if __name__ == "__main__":
    main(sys.argv[1])
