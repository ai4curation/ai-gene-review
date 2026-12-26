"""Compare the PANTHER 19.0 alignment with human bS1m and check three InterPro signatures."""
from collections import Counter
import requests
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    family = "PTHR13447"
    release = PantherRelease()
    tree = release.tree(family)
    leaves = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
    msa = release.alignment(family)
    sequences = {k.split("UniProtKB=")[-1]: seq for k, seq in release.sequences(family).items()}
    human = msa[leaves["Q9Y2Q9"]]
    col = column_of_position(embed_row(human, sequences["Q9Y2Q9"]), 119)
    counts = Counter(msa[n][col] for n in leaves.values())
    print(f"PANTHER 19.0: human Q9Y2Q9 Lys119 is at column {col+1}; "
          f"lysine {counts['K']}, proline {counts['P']} among {len(leaves)} sequences.")
    for acc in ("P82928", "A7RQ96", "A0A8J1KWC5", "A0A8J1L0V3"):
        row = msa[leaves[acc]]
        shared = [(a,b) for a,b in zip(human,row) if a.isalpha() and b.isalpha()]
        ids = sum(a==b for a,b in shared)
        print(f"{acc} {tree.subfamily_of[leaves[acc]]}: {ids}/{len(shared)} jointly occupied columns "
              f"identical to human; column {col+1} is {row[col]}; flanking alignment {row[col-8:col+9]}.")
        if acc != "P82928":
            response = requests.get(f"https://rest.uniprot.org/uniprotkb/{acc}.json", timeout=40)
            response.raise_for_status()
            entry = response.json()
            domains = sorted(ref["id"] for ref in entry["uniProtKBCrossReferences"] if ref["database"]=="InterPro")
            print(f"{acc} ({entry['organism']['scientificName']}): InterPro {', '.join(domains)}.")


if __name__ == "__main__":
    main()
