"""Compare the deposited EDRF1 clone and the PANTHER 19.0 family alignment.

Run from the repository root with the repository Python environment and the
local PANTHER 19.0 release. The two sequence accessions include their version.
"""
from io import StringIO
from pathlib import Path

import requests
from Bio import SeqIO
from Bio.Align import PairwiseAligner
from ai_gene_review.etl.panther_release import PantherRelease, embed_row


def download(url, fmt):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return SeqIO.read(StringIO(response.text), fmt)


def main():
    clone = download("https://www.ebi.ac.uk/ena/browser/api/embl/AF040247.1", "embl")
    transcript = download(
        "https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?"
        "id=NM_015608.3&db=nuccore&report=fasta&retmode=text", "fasta"
    )
    cds = next(f for f in clone.features if f.type == "CDS")
    peptide = cds.qualifiers["translation"][0]
    record = Path("genes/human/EDRF1/EDRF1-uniprot.txt").read_text()
    protein = "".join(record.split("CRC64;")[-1].split()).removesuffix("//")
    align = PairwiseAligner(mode="local", match_score=2, mismatch_score=-1,
                           open_gap_score=-8, extend_gap_score=-1)
    for name, reference, query in [
        ("AF040247.1 / NM_015608.3", transcript.seq, clone.seq),
        ("AAC00001.1 / Q3B7T1", protein, peptide),
    ]:
        match = align.align(reference, query)[0]
        ref, qry = match.coordinates
        print(name, f"reference {ref[0]+1}-{ref[-1]}, query {qry[0]+1}-{qry[-1]},",
              f"{match.counts().identities}/{match.length} identical")
    release = PantherRelease()
    tree = release.tree("PTHR15000")
    msa = release.alignment("PTHR15000")
    human = msa["AN17"].upper()
    columns = [i for i, aa in enumerate(human) if aa != "-"]
    embedding = embed_row(human, protein)
    if embedding is None:
        raise ValueError("Human PANTHER row differs from UniProt Q3B7T1")
    tpr = [i for i, (pos, certain) in enumerate(embedding)
           if certain and 836 <= pos <= 1227]
    for node in tree.leaves_below(tree.root):
        seq = msa[node].upper()
        def identity(indices):
            return f"{sum(seq[i] == human[i] for i in indices)}/{len(indices)}"
        leaf = tree.leaf(node)
        print(leaf.organism, leaf.accession, tree.ptn_of[node],
              identity(columns), identity(tpr), sep=" | ")


if __name__ == "__main__":
    main()
