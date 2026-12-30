"""Compare the DRP1 recruitment loop and N-terminal membrane topology in PTHR16451."""
import csv
from collections import Counter, defaultdict
from functools import reduce
from pathlib import Path

import requests
from Bio.SeqUtils.ProtParamData import kd
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR16451"
DIRECTORY = Path(__file__).resolve().parent


def records(accessions):
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=Retry(
        total=3, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504))))
    entries = {}
    for start in range(0, len(accessions), 30):
        batch = accessions[start:start + 30]
        response = session.get("https://rest.uniprot.org/uniprotkb/search", params={
            "query": " OR ".join("accession:" + accession for accession in batch),
            "format": "json", "size": 120,
            "fields": "accession,gene_names,organism_name,xref_panther,xref_interpro,ft_transmem",
        }, timeout=90)
        response.raise_for_status()
        for entry in response.json()["results"]:
            entries[entry["primaryAccession"]] = entry
    return entries


def xrefs(entry, database):
    return {ref["id"]: next((p["value"] for p in ref.get("properties", [])
                             if p["key"] == "EntryName"), "")
            for ref in entry.get("uniProtKBCrossReferences", []) if ref["database"] == database}


def table(name, fields, rows):
    with (DIRECTORY / name).open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)


def aligned_position(tree, alignment, sequences, accession, position):
    leaf = tree.find_leaf("UniProtKB:" + accession)
    seq = sequences[tree.nodes[leaf].long_id]
    mapping = embed_row(alignment[leaf], seq)
    col = column_of_position(mapping, position)
    if seq[position - 1] != "R" or col is None or not mapping[col][1]:
        raise ValueError(f"Could not map Arg{position} in {accession}")
    return col


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    msa = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    column = aligned_position(tree, msa, sequences, "Q96C03", 235)
    if column != aligned_position(tree, msa, sequences, "Q9NQG6", 243):
        raise ValueError("The two experimental human recruitment-loop sites do not align.")
    # Query the reference record before reading the homologous alignment columns.
    url = "https://rest.uniprot.org/uniprotkb/Q9NQG6.json"
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    mid51 = response.json()
    node51 = tree.find_leaf("UniProtKB:Q9NQG6")
    seq51 = sequences[tree.nodes[node51].long_id]
    if seq51 != mid51["sequence"]["value"]:
        raise ValueError("The release and current MiD51 anchors differ.")
    embedding = embed_row(msa[node51], seq51)
    sites = [(feature["location"]["start"]["value"], feature["ligand"]["name"])
             for feature in mid51["features"] if feature.get("ligand", {}).get("name") == "ADP"]
    if not sites:
        raise ValueError("The reference record has no ADP binding sites.")
    pocket = [column_of_position(embedding, pos) for pos, _ in sorted(sites)]
    if any(c is None or not embedding[c][1] for c in pocket):
        raise ValueError("An ADP contact does not map to the alignment.")
    table("binding-sites.tsv", ("source", "accession", "position", "residue", "ligand"),
          [(url, "Q9NQG6", pos, seq51[pos - 1], ligand) for pos, ligand in sorted(sites)])
    leaves = tree.leaves_below(tree.root)
    entries = records(sorted({tree.leaf(n).accession for n in leaves}))
    groups = defaultdict(list)
    members = []
    for node in leaves:
        leaf = tree.leaf(node)
        sf = tree.subfamily_of[node]
        entry = entries.get(leaf.accession, {})
        subfamilies = {acc: name for acc, name in xrefs(entry, "PANTHER").items() if ":SF" in acc}
        tm = [f"{ft['location']['start']['value']}..{ft['location']['end']['value']}"
              for ft in entry.get("features", []) if ft["type"] == "Transmembrane"]
        genes = entry.get("genes") or [{}]
        gene = genes[0].get("geneName", {}).get("value", "")
        domains = xrefs(entry, "InterPro")
        seq = sequences[tree.nodes[node].long_id]
        # Compare the best 19-residue segment wholly within the first 100 residues.
        scores = [(sum(kd[aa] for aa in window) / len(window), i + 1)
                  for i in range(min(len(seq), 100) - 18)
                  if set(window := seq[i:i + 19]) <= kd.keys()]
        peak, start = max(scores)
        aligned_residue = msa[node][column].upper()
        if aligned_residue == "-":
            aligned_residue = "gap"
        row = (leaf.accession, node, sf, leaf.organism, gene, "|".join(sorted(subfamilies)),
               subfamilies.get(sf, ""), "|".join(sorted(domains)), len(seq),
               entry.get("entryType", "not returned"), "|".join(tm), f"{start}..{start + 18}", f"{peak:.2f}", "".join(msa[node][c].upper() for c in pocket), aligned_residue)
        members.append(row)
        groups[sf].append((node, row))
    table("members.tsv", ("accession", "leaf", "release_subfamily", "organism", "gene", "current_subfamilies",
                          "subfamily_name", "interpro", "release_length", "current_record", "uniprot_tm_ranges", "N_terminal_peak_window", "mean_KD", "MiD51_ADP_contact_columns",
                          "MID49_R235_column"), sorted(members))
    clades = []
    for ptn in ("PTN001046569", "PTN002702463", "PTN001046570", "PTN008358829",
                "PTN002702464", "PTN000419863", "PTN000419862", "PTN001046581"):
        clade = tree.an_of[ptn]
        children = tree.leaves_below(clade)
        sfs = Counter(tree.subfamily_of[n] for n in children)
        clades.append((ptn, tree.nodes[clade].taxon, len(children),
                       "|".join(f"{sf}:{count}" for sf, count in sorted(sfs.items())),
                       "|".join(sorted({tree.leaf(n).organism for n in children}))))
    table("clades.tsv", ("node", "taxon", "leaves", "subfamilies", "organisms"), clades)
    summaries = []
    for sf, pairs in sorted(groups.items()):
        nodes, rows = zip(*pairs)
        ancestor = reduce(tree.mrca, nodes)
        residues = Counter(row[-1] for row in rows)
        summaries.append((sf, len(rows), tree.ptn_of[ancestor], len(tree.leaves_below(ancestor)),
                          sum(row[9] != "not returned" for row in rows),
                          sum(any(int(pos.split("..")[0]) <= 80 for pos in row[10].split("|") if pos)
                              for row in rows),
                          "|".join(f"{res}:{count}" for res, count in sorted(residues.items()))))
    table("subfamilies.tsv", ("subfamily", "leaves", "mrca", "descendants", "active_records",
                              "with_annotated_tm_start_by_80", "MID49_R235_column"), summaries)


if __name__ == "__main__":
    main()
