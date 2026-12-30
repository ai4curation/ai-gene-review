"""Compare the two KT2440 HspZ translations at their shared chromosomal locus."""
from io import StringIO
from urllib.request import urlopen

from Bio import SeqIO

# Same chromosome window and numbering in both assembly records.
START = 3748800
STOP = 3749800


def read_cds(accession, locus):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        f"?db=nuccore&id={accession}&seq_start={START}&seq_stop={STOP}"
        "&rettype=gbwithparts&retmode=text"
    )
    with urlopen(url, timeout=45) as response:
        rec = SeqIO.read(StringIO(response.read().decode()), "genbank")
    cds, = [f for f in rec.features if f.type == "CDS" and f.qualifiers.get("locus_tag") == [locus]]
    assert cds.location.strand == -1
    seq = cds.qualifiers["translation"][0]
    lower = START + int(cds.location.start)
    upper = START - 1 + int(cds.location.end)
    print(f"{accession} {locus} complement({lower}..{upper}) {cds.qualifiers['protein_id'][0]} {len(seq)} aa")
    return lower, seq


if __name__ == "__main__":
    short_stop, short = read_cds("AE015451.2", "PP_3312")
    long_stop, long = read_cds("NC_002947.4", "PP_RS17270")
    assert short_stop == long_stop
    offset = len(long) - len(short)
    assert offset > 0 and short[1:] == long[offset + 1:]
    print(f"The longer translation starts {offset} residues upstream. At the aligned start, "
          f"the short form has {short[0]} and the long form has {long[offset]}. "
          f"The remaining {len(short) - 1} residues are identical.")
