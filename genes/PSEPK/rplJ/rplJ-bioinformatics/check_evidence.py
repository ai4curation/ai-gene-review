"""Check the uL10 protein alignment, leader position, and 70S RNA contact."""

import gzip
import io
import re
import zipfile
from pathlib import Path

import requests
from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
SUPPLEMENT = "https://pmc-oa-opendata.s3.amazonaws.com/PMC3616713.1/supp_gkt055_nar-02964-n-2012-File007.zip"


def fetch(url):
    response = requests.get(url, timeout=90)
    response.raise_for_status()
    return response.content


def alignment():
    target = SeqIO.read(HERE.parent / "rplJ-uniprot.txt", "swiss")
    url = "https://rest.uniprot.org/unisave/P0A7J3?format=txt&versions=162"
    donor = SeqIO.read(io.StringIO(fetch(url).decode()), "swiss")
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    match = aligner.align(target.seq, donor.seq)[0]
    counts = match.counts()
    print(f"KT2440 uL10 (Q88QP3, {len(target)} residues) and E. coli K-12 uL10 (P0A7J3, "
          f"{len(donor)} residues) share {counts.identities} identities over "
          f"{counts.identities + counts.mismatches} aligned residue pairs.")


def leader():
    archive = zipfile.ZipFile(io.BytesIO(fetch(SUPPLEMENT)))
    rows = archive.read("Alignments/L10RNA.sto").decode().splitlines()
    record, = (line for line in rows if line.startswith("NC_002947/"))
    assert record == (HERE / "Fu-L10RNA.txt").read_text().strip()
    motif = re.sub(r"[.-]", "", record.split()[1]).upper().replace("U", "T")
    genome = SeqIO.read(io.StringIO(fetch("https://www.ebi.ac.uk/ena/browser/api/embl/AE015451.2").decode()), "embl")
    assert genome.seq.count(motif) == 1
    start = genome.seq.index(motif)
    end = start + len(motif)
    cds, = (f for f in genome.features if f.type == "CDS" and f.qualifiers.get("locus_tag") == ["PP_0445"])
    assert cds.location.strand == 1
    print(f"The {len(motif)}-nucleotide aligned RNA occurs once on the forward strand of AE015451.2 "
          f"at {start + 1}–{end}. There are {int(cds.location.start) - end} intervening nucleotides "
          f"before the rplJ start at {int(cds.location.start) + 1}.")


def stalk_contact():
    cif = gzip.decompress(fetch("https://files.rcsb.org/download/4YBB.cif.gz")).decode()
    data = MMCIF2Dict(io.StringIO(cif))
    coordinates = {"DC": [], "VB": []}  # Label chain IDs for protein uL10 and 23S RNA of the same 70S.
    for chain, group, element, x, y, z in zip(*(data["_atom_site." + name] for name in
            ("label_asym_id", "group_PDB", "type_symbol", "Cartn_x", "Cartn_y", "Cartn_z"))):
        if chain in coordinates and group == "ATOM" and element != "H":
            coordinates[chain].append((float(x), float(y), float(z)))
    distances, _ = cKDTree(coordinates["VB"]).query(coordinates["DC"])
    print(f"In the E. coli 70S structure 4YBB, the shortest heavy-atom distance between "
          f"uL10 (author chain DI) and 23S rRNA (author chain DA) is {min(distances):.1f} Å.")


if __name__ == "__main__":
    alignment()
    leader()
    stalk_contact()
