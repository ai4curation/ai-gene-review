"""Compare the annotated PP_3234 starts on the two versioned KT2440 chromosome records."""
from io import StringIO
from urllib.request import urlopen

from Bio import SeqIO


def get_model(accession, locus):
    window_start, window_end = 3671100, 3672000
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
           f"?db=nuccore&id={accession}&seq_start={window_start}&seq_stop={window_end}"
           "&rettype=gbwithparts&retmode=text")
    with urlopen(url, timeout=45) as handle:
        record = SeqIO.read(StringIO(handle.read().decode()), "genbank")
    cds, = [feature for feature in record.features if feature.type == "CDS"
            and feature.qualifiers.get("locus_tag") == [locus]]
    if cds.location.strand != 1:
        raise ValueError(f"Unexpected CDS strand for {locus}")
    start = window_start + int(cds.location.start)
    end = window_start - 1 + int(cds.location.end)
    protein = cds.qualifiers["protein_id"][0]
    aa = cds.qualifiers["translation"][0]
    dna = cds.extract(record.seq)
    if str(dna.translate(table=11, cds=True)) != aa:
        raise ValueError(f"Translation differs from {protein}")
    print(f"{accession} {locus} {start}..{end} {protein} {len(aa)} aa")
    return start, end, dna, aa


if __name__ == "__main__":
    long_start, long_end, long_dna, long_aa = get_model("AE015451.2", "PP_3234")
    short_start, short_end, short_dna, short_aa = get_model("NC_002947.4", "PP_RS16860")
    shift = short_start - long_start
    if long_end != short_end or shift <= 0 or shift % 3 or long_dna[shift:] != short_dna:
        raise ValueError("The records do not identify nested in-frame CDSs with a shared stop.")
    offset = shift // 3
    if long_aa[offset + 1:] != short_aa[1:]:
        raise ValueError("Translations differ beyond the alternative start.")
    print(f"The RefSeq start is {shift} nucleotides ({offset} codons) downstream of the GenBank start.")
    print(f"The downstream start codon is {short_dna[:3]}. The remaining {len(short_aa)-1} residues are identical.")
