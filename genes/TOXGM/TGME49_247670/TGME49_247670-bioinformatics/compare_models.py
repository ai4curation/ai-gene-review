"""Cross-check archived ME49 protein records against the 4NU7 entity and UniProt.

Run with the repo Python environment. The three inputs are public database
responses, either fetched here or supplied with --cache as old.gp, current.gp
and pdb.json. Coordinates in the report are one-based and inclusive.
"""
import argparse
import io
import json
from pathlib import Path
from urllib.request import urlopen

from Bio import SeqIO


def source(cache, filename, url):
    if cache is not None:
        return (cache / filename).read_text()
    with urlopen(url, timeout=30) as response:
        return response.read().decode()


def refseq(cache, filename, accession):
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
           f"?db=protein&id={accession}&rettype=gp&retmode=text")
    record = SeqIO.read(io.StringIO(source(cache, filename, url)), "genbank")
    assert record.id == accession
    cds, = [feature for feature in record.features if feature.type == "CDS"]
    assert "GeneID:7899303" in cds.qualifiers["db_xref"]
    return str(record.seq), cds.qualifiers["locus_tag"][0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path)
    cache = parser.parse_args().cache
    old, old_tag = refseq(cache, "old.gp", "XP_002367134.1")
    current, current_tag = refseq(cache, "current.gp", "XP_018634973.1")
    record = Path(__file__).resolve().parents[1] / "TGME49_247670-uniprot.txt"
    uniprot = SeqIO.read(record, "swiss")
    assert uniprot.id == "S8G0B9" and current == str(uniprot.seq)

    entity = json.loads(source(cache, "pdb.json",
                               "https://data.rcsb.org/rest/v1/core/polymer_entity/4NU7/1"))
    polymer = "".join(entity["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
    assert polymer.startswith(old)
    suffix = 0
    for a, b in zip(reversed(old), reversed(current)):
        if a != b:
            break
        suffix += 1
    old_start = len(old) - suffix + 1
    current_start = len(current) - suffix + 1
    print(f"GeneID 7899303 links {old_tag} (XP_002367134.1, {len(old)} aa) "
          f"and {current_tag} (XP_018634973.1, {len(current)} aa).")
    print(f"All {len(old)} residues of XP_002367134.1 match the beginning of "
          f"4NU7 entity 1 ({len(polymer)} residues).")
    print(f"All {len(current)} residues of XP_018634973.1 match S8G0B9.")
    print(f"The uninterrupted identical C-terminal segment spans XP_002367134.1 "
          f"{old_start}–{len(old)} and S8G0B9 {current_start}–{len(current)} "
          f"({suffix} residues).")
    for pos, letter in [(37, "H"), (39, "D"), (71, "H"), (182, "D")]:
        assert old[pos - 1] == letter
        if pos >= old_start:
            print(f"4NU7 {letter}{pos} maps to S8G0B9 {letter}{pos + current_start - old_start}.")
        else:
            print(f"4NU7 {letter}{pos} lies outside the identical segment.")


if __name__ == "__main__":
    main()
