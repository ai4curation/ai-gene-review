"""Download the sequences and structures used by the other scripts into data/ (git-ignored)."""
import json, pathlib, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent.parent
DATA = HERE / "data"
(DATA / "cif").mkdir(parents=True, exist_ok=True)

# Named panel: prestin orthologs under review, human paralogs, distant SulP members.
PANEL = {
    "A5_human": "P58743", "A5_mouse": "Q99NH7", "A5_rat": "Q9EPH0", "A5_gerbil": "Q9JKQ2",
    "A5_dolphin": "D7PC76", "A5_chick": "A0FKN5", "A5_zfish": "Q7T2C4", "Prestin_fly": "Q9VVM6",
    "A1": "Q9H2B4", "A2": "P50443", "A3": "P40879", "A4": "O43511", "A6": "Q9BXS9",
    "A7": "Q8TE54", "A8": "Q96RN1", "A9": "Q7LBE3", "A11": "Q86WA9",
    "A4_mouse": "Q9R155", "A9_mouse": "Q8BU91",
    "SUL1_yeast": "P38359", "DauA_ecoli": "P0AFR2", "BicA_syny3": "Q55415",
}
STRUCTURES = ["7LGU", "7LGW", "7LH2", "7LH3", "7SUN", "7S8X", "7S9A", "7S9B", "7S9C", "7S9D", "7S9E", "8UC1",
              "7CH1", "6RTC", "7WK1", "7WLE", "8OPQ", "8TNX", "9IKX", "8X1R", "8X1U", "9IAS"]
CLADES = {"mammal": 40674, "sauropsid": 8457, "amphibian": 8292, "teleost": 32443, "chondrichthyes": 7777}


def get(url, timeout=60):
    return urllib.request.urlopen(url, timeout=timeout).read()


def seq(item):
    name, acc = item
    text = get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta").decode()
    return f">{name}|{acc}\n" + "".join(text.split("\n")[1:]) + "\n"


def clade(item):
    name, taxid = item
    query = f"(gene_exact:SLC26A5) AND (taxonomy_id:{taxid}) AND (length:[690 TO 800]) AND (fragment:false)"
    url = "https://rest.uniprot.org/uniprotkb/search?" + urllib.parse.urlencode(
        {"query": query, "format": "json", "size": 500, "fields": "accession,organism_name,sequence,reviewed"})
    best = {}
    for r in json.loads(get(url))["results"]:
        org = " ".join(r["organism"]["scientificName"].split()[:2])
        rank = (r["entryType"].startswith("UniProtKB reviewed"), -abs(r["sequence"]["length"] - 744))
        if org not in best or rank > best[org][0]:
            best[org] = (rank, r["primaryAccession"], r["sequence"]["value"])
    return "".join(f">{name}|{acc}|{org.replace(' ', '_')}\n{s}\n" for org, (_, acc, s) in sorted(best.items()))


def cif(pdb):
    out = DATA / "cif" / f"{pdb}.cif"
    if not out.exists():
        out.write_bytes(get(f"https://files.rcsb.org/download/{pdb}.cif"))
    return pdb, out.stat().st_size


if __name__ == "__main__":
    with ThreadPoolExecutor(8) as ex:
        (DATA / "panel.fasta").write_text("".join(ex.map(seq, PANEL.items())))
        (DATA / "orthologs.fasta").write_text("".join(ex.map(clade, CLADES.items())))
        for pdb, size in ex.map(cif, STRUCTURES):
            print(pdb, size)
    for f in ("panel", "orthologs"):
        heads = [l for l in (DATA / f"{f}.fasta").read_text().split("\n") if l.startswith(">")]
        print(f, len(heads))
        if f == "orthologs":
            for c in CLADES:
                print("  ", c, sum(h.startswith(f">{c}|") for h in heads))
