"""Compare PP_4748 translations and summarize the published KT2440 fitness matrix.

Run with Python and Biopython. Pass --data-dir to use local copies of the
two published CSVs. All accession coordinates refer to AE015451.1, strand 2.
"""
import argparse
import csv
import hashlib
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio.Seq import Seq

GENOME = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore"
          "&id=AE015451.1&rettype=fasta&retmode=text&strand=2"
          "&seq_start=5404415&seq_stop=5405252")
RAW = ("https://raw.githubusercontent.com/fModules/putida-code/"
       "f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data/")
DIGEST = {
    "rb_tn_Seq_332.csv": "7e20c19f3f2ce9e77a010310b06808849934b453230705fc8ef4a72c0db150d9",
    "updated_sample_table.csv": "baff9ae1e592f7f0ad639a5c359c42ff3bc6cf2f345e3cb5b810618785fb2630",
}


def fasta(url):
    with urlopen(url, timeout=40) as response:
        lines = response.read().decode().splitlines()
    if not lines[0].startswith(">"):
        raise ValueError(f"Expected FASTA from {url}")
    return "".join(lines[1:])


def csv_rows(name, directory):
    if directory:
        data = (directory / name).read_bytes()
    else:
        with urlopen(RAW + name, timeout=90) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != DIGEST[name]:
        raise ValueError(f"Unexpected version of {name}")
    return csv.DictReader(StringIO(data.decode("utf-8-sig")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path)
    args = parser.parse_args()
    dna = Seq(fasta(GENOME))
    for accession, offset in [("Q88DS5", 35), ("A0ACN4WU91", 2)]:
        protein = fasta(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta")
        coding = dna[offset:836]
        match = coding.translate(table=11, cds=True) == protein
        if not match:
            raise ValueError(f"Genome translation differs from {accession}")
        print(f"{accession}: {len(protein)} aa, genomic start {5405252 - offset}, exact match {match}")
    samples = {r["expName"]: r["expDesc"] for r in csv_rows("updated_sample_table.csv", args.data_dir)}
    for row in csv_rows("rb_tn_Seq_332.csv", args.data_dir):
        locus = row.pop("locusId")
        if locus not in {"PP_4748", "PP_4749", "PP_4750", "PP_4751"}:
            continue
        values = {name: float(value) for name, value in row.items()}
        print(f"{locus}: {len(values)} scores, range {min(values.values()):.3f} to {max(values.values()):.3f}")
        for name, value in values.items():
            if "cystine" in samples[name].lower() or "cysteine" in samples[name].lower():
                print(f"  {name} {samples[name]}: {value:.3f}")


if __name__ == "__main__":
    main()
