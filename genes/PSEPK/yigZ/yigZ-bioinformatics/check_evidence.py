"""Check the compartment prediction and the bacterial structural homolog.

Run with the repository Python environment. The optional directory holds cached
psort.html and 1VI7.cif.gz inputs from the two URLs below.
"""
import argparse
import gzip
from io import StringIO
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from bs4 import BeautifulSoup
import requests


PSORT = "https://db.psort.org/browse/genome/sequence?version=3.00&id=65932672&dataset=c"
PDB = "https://files.rcsb.org/download/1VI7.cif.gz"


def read_input(directory, filename, url):
    if directory:
        return (directory / filename).read_bytes()
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response.content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path)
    args = parser.parse_args()
    record = Path(__file__).resolve().parents[1] / "yigZ-uniprot.txt"
    target = str(SeqIO.read(record, "swiss").seq)
    html = read_input(args.inputs, "psort.html", PSORT)
    page = BeautifulSoup(html, "html.parser")
    fasta = next(p for p in page.select("pre") if "WP_010951864.1" in p.get_text())
    predicted = SeqIO.read(StringIO(fasta.get_text("\n", strip=True)), "fasta")
    if str(predicted.seq) != target:
        raise ValueError("The PSORTb input differs from KT2440 YigZ")
    fields = {}
    for row in page.select("tr"):
        cells = row.find_all("td", recursive=False)
        if len(cells) == 2:
            fields[cells[0].get_text(strip=True).rstrip(":")] = cells[1].get_text(strip=True)
    print(f"PSORTdb input {predicted.description}: {len(target)}/{len(target)} identical residues.")
    print(f"PSORTb: {fields['Final Localization']}, score {fields['Cytoplasmic Score']}.")

    raw = read_input(args.inputs, "1VI7.cif.gz", PDB)
    cif = MMCIF2Dict(StringIO(gzip.decompress(raw).decode()))
    accession, = cif["_struct_ref.pdbx_db_accession"]
    sequence, = cif["_entity_poly.pdbx_seq_one_letter_code_can"]
    start, = cif["_struct_ref_seq.seq_align_beg"]
    end, = cif["_struct_ref_seq.seq_align_end"]
    natural = "".join(sequence.split())[int(start)-1:int(end)]
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(target, natural)[0]
    paired = (alignment.indices >= 0).all(axis=0).sum()
    identical = alignment.counts().identities
    print(f"1VI7 chain A: {accession}, {len(natural)} native residues, "
          f"{cif['_refine.ls_d_res_high'][0]} Å.")
    print(f"KT2440 versus 1VI7 native sequence: {identical} identities in "
          f"{paired} paired positions ({100 * identical / paired:.1f}%).")


if __name__ == "__main__":
    main()
