"""Check the RH TgECR deposit against the published ME49 records (Biopython 1.85).

Run with python align_tgecr.py. Coordinates in the report are 1-based inclusive.
Only summary counts and coordinates of the protein alignment are printed.
"""

from difflib import SequenceMatcher
from io import StringIO
from time import sleep

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from Bio import SeqIO, SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


session = requests.Session()
session.mount(
    "https://",
    HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1, status_forcelist=(429, 502, 503, 504))),
)


def ncbi_sequence(accession, database, **region):
    # Keep consecutive requests within NCBI's anonymous client rate limit.
    sleep(0.4)
    response = session.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        params={"id": accession, "db": database, "rettype": "fasta", "retmode": "text", **region},
        timeout=60,
    )
    response.raise_for_status()
    record = SeqIO.read(StringIO(response.text), "fasta")
    if record.id.split(":")[0] != accession:
        raise ValueError(f"Expected {accession}, received {record.id}")
    return str(record.seq)


def main():
    rh = ncbi_sequence("AEX26875.1", "protein")
    me49 = ncbi_sequence("XP_002369182.1", "protein")
    response = session.get(
        "https://rest.uniprot.org/unisave/S8F509",
        params={"versions": 41, "format": "txt"},
        timeout=60,
    )
    response.raise_for_status()
    archived = SwissProt.read(StringIO(response.text))
    if "S8F509" not in archived.accessions or archived.sequence != me49:
        raise ValueError("S8F509 v41 and the versioned ME49 RefSeq protein disagree")

    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    alignment = aligner.align(rh, me49)[0]
    paired = identical = 0
    print("RH interval\tME49 interval\tpaired\tidentical\tmismatched")
    for (r_start, r_end), (m_start, m_end) in zip(*alignment.aligned):
        length = r_end - r_start
        matches = sum(a == b for a, b in zip(rh[r_start:r_end], me49[m_start:m_end]))
        print(f"{r_start+1}-{r_end}\t{m_start+1}-{m_end}\t{length}\t{matches}\t{length-matches}")
        paired += length
        identical += matches
    print(f"Total: {identical}/{paired} identical paired residues")
    print(f"Unpaired: {len(rh)-paired} RH residues and {len(me49)-paired} ME49 residues")

    transcript = ncbi_sequence("JN544918.1", "nuccore")
    # NCBI Gene 7896191, ME49 chromosome V, transcribed orientation.
    locus = ncbi_sequence("NC_031472.1", "nuccore", seq_start=2492298, seq_stop=2499239, strand=2)
    mrna = ncbi_sequence("XM_002369141.1", "nuccore")
    for label, reference in [("ME49 locus", locus), ("ME49 predicted mRNA", mrna)]:
        matcher = SequenceMatcher(None, transcript, reference, autojunk=False)
        lengths = [block.size for block in matcher.get_matching_blocks() if block.size >= 31]
        print(f"RH bases in ordered exact blocks of >=31 nt against {label}: "
              f"{sum(lengths)}/{len(transcript)} in {len(lengths)} blocks")


if __name__ == "__main__":
    main()
