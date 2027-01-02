"""Print three experimentally mapped human Gadkin sites across PANTHER 19.0."""
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
family = "PTHR34529"
tree = release.tree(family)
alignment = release.alignment(family)
leaves = tree.leaves_below(tree.root)
human = next(node for node in leaves if tree.nodes[node].long_id.endswith("UniProtKB=Q63HQ0"))

# The release MSA omits some human residues. Locate each intact peptide
# directly in the human row before reading homologous alignment columns.
windows = ("CCWTQC", "DLEWEDEE", "WENDF")
for peptide in windows:
    assert alignment[human].count(peptide) == 1
starts = [alignment[human].index(peptide) for peptide in windows]

print("| Species | Accession | Cys cluster | Shared binding site | AP-1 ear motif |")
print("|---|---|---|---|---|")
for node in leaves:
    member = tree.nodes[node].long_id
    fields = [member.split("|")[0], member.split("UniProtKB=")[-1]]
    for start, peptide in zip(starts, windows, strict=True):
        fields.append(alignment[node][start:start + len(peptide)])
    print("| " + " | ".join(fields) + " |")
