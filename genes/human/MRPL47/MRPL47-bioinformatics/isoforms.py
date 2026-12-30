"""Compare native MRPL47 coverage with UniProt's alternative sequence deletions."""

from Bio import SeqIO
from Bio.SeqUtils import seq1
from collections import defaultdict
from itertools import groupby
from pathlib import Path

from structures import get

API = "https://www.ebi.ac.uk/pdbe/api/"
gene = Path(__file__).resolve().parents[1]
record = SeqIO.read(gene / "MRPL47-uniprot.txt", "swiss")
deletions = {}
for feat in record.features:
    if feat.type == "VAR_SEQ" and "Missing" in feat.qualifiers.get("note", ""):
        name = feat.qualifiers["note"]
        deletions[name] = set(
            range(int(feat.location.start) + 1, int(feat.location.end) + 1)
        )
        print(
            "UniProt alternative sequence",
            record.id,
            name,
            min(deletions[name]),
            max(deletions[name]),
            sep="\t",
        )

for pdb in ("7qi4", "6zm5", "3j7y", "5ool", "6nu2"):
    mappings = get(f"{API}mappings/uniprot/{pdb}").json()[pdb]["UniProt"]["Q9HD33"][
        "mappings"
    ]
    entry = get(f"{API}pdb/entry/residue_listing/{pdb}").json()[pdb]
    observed = defaultdict(set)
    for mapping in mappings:
        p1, p2 = mapping["start"]["residue_number"], mapping["end"]["residue_number"]
        s1, s2 = mapping["unp_start"], mapping["unp_end"]
        assert p2 - p1 == s2 - s1
        for mol in entry["molecules"]:
            if str(mol["entity_id"]) != str(mapping["entity_id"]):
                continue
            for chain in mol["chains"]:
                if chain["struct_asym_id"] != mapping["struct_asym_id"]:
                    continue
                key = (chain["chain_id"], chain["struct_asym_id"])
                for residue in chain["residues"]:
                    n = residue["residue_number"]
                    if p1 <= n <= p2 and residue["observed_ratio"] > 0:
                        unp = s1 + n - p1
                        if seq1(residue["residue_name"]) != record.seq[unp - 1]:
                            raise ValueError(
                                (pdb, unp, residue["residue_name"], record.seq[unp - 1])
                            )
                        observed[key].add(unp)
    if not observed:
        raise ValueError(f"No modeled residues for {pdb}")
    for (auth, label), positions in sorted(observed.items()):
        spans = []
        for _, group in groupby(
            enumerate(sorted(positions)), lambda item: item[1] - item[0]
        ):
            interval = [n for i, n in group]
            spans.append(f"{interval[0]}-{interval[-1]}")
        print(
            "observed",
            pdb.upper(),
            "author " + auth,
            "label " + label,
            "Q9HD33",
            ",".join(spans),
            sep="\t",
        )
        for deletion, missing in deletions.items():
            print(
                "observed overlap with deletion",
                pdb.upper(),
                deletion,
                len(positions & missing),
                sep="\t",
            )
