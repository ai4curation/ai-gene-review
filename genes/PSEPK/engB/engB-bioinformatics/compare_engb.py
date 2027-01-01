"""Compare EngB precursors and the GTP-binding regions of the KT2440 protein."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def record(accession):
    with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.txt", timeout=45) as response:
        result = SeqIO.read(StringIO(response.read().decode()), "swiss")
    assert result.id == accession and result.annotations["sequence_version"] == 1
    return result


def compare(target, donor):
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    alignment = aligner.align(target.seq, donor.seq)[0]
    mapping = {i: j for i, j in alignment.indices.T if i >= 0 and j >= 0}
    print(f"{donor.id}: {alignment.counts().identities} identities / {alignment.length} columns")
    if donor.id != "G4NYN9":
        return
    print(f"  paired residues: {len(mapping)} of {len(donor.seq)} donor and {len(target.seq)} target residues")
    for feature in target.features:
        if feature.type != "BINDING" or feature.qualifiers.get("ligand") != "GTP":
            continue
        positions = list(feature.location)
        query = str(feature.extract(target.seq))
        matched = "".join(donor.seq[mapping[i]] if i in mapping else "-" for i in positions)
        print(f"  {positions[0]+1}-{positions[-1]+1}: {query} vs {matched}")


if __name__ == "__main__":
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "engB-uniprot.txt", "swiss")
    assert target.id == "Q88RK5" and target.annotations["sequence_version"] == 1
    donors = {a: record(a) for a in ("Q9HT81", "P0A6P7", "P38424", "G4NYN9")}
    family_signatures = {"InterPro:IPR019987", "NCBIfam:TIGR03598"}
    for protein in (target, donors["P38424"], donors["G4NYN9"]):
        assert family_signatures.issubset(protein.dbxrefs), protein.id
    for donor in donors.values():
        compare(target, donor)
    print("Bacillus sequences differ at:", [(i, a, b) for i, (a, b) in enumerate(
        zip(donors["P38424"].seq, donors["G4NYN9"].seq, strict=True), 1) if a != b])
    release = PantherRelease()
    assert release.manifest()["release"] == "19.0"
    family, node = release.locate_node("PTN002268045")
    tree = release.tree(family)
    print(f"PTN002268045: {family}, {node}, {tree.nodes[node].long_id}")
    for acc in ("Q88RK5", "P0A6P7", "P38424", "Q9HT81"):
        leaf = tree.find_leaf("UniProtKB:" + acc)
        print(f"{acc}: " + (" > ".join(tree.ptn_of[n] for n in tree.lineage(leaf)) if leaf else "absent"))
