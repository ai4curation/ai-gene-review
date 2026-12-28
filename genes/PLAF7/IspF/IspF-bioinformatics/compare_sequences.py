"""Compare accession- and version-pinned canonical UniProt sequences."""

from hashlib import sha256
from urllib.request import urlopen


def canonical_sequence(accession: str, entry_version: int) -> str:
    url = f"https://rest.uniprot.org/unisave/{accession}?format=fasta&versions={entry_version}"
    with urlopen(url, timeout=30) as response:
        header, *lines = response.read().decode("ascii").splitlines()
    if not header.startswith(f">sp|{accession}|"):
        raise ValueError(f"Unexpected UniSave record for {accession}")
    sequence = "".join(lines)
    if not sequence or not sequence.isalpha() or not sequence.isupper():
        raise ValueError(f"Malformed canonical sequence for {accession}")
    return sequence


if __name__ == "__main__":
    three_d7 = canonical_sequence("P62368", 122)
    hb3 = canonical_sequence("P62369", 85)
    if three_d7 != hb3:
        raise SystemExit("The pinned 3D7 and HB3 sequences differ.")
    print(f"UniProt P62368 (3D7, entry 122) and P62369 (HB3, entry 85) match at all {len(hb3)} residues.")
    print(f"SHA-256: {sha256(hb3.encode('ascii')).hexdigest()}")
