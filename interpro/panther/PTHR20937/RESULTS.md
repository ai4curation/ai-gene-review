# Mesp, mesogenin and Sage in the PANTHER 19.0 alignment

The pinned tree contains 70 proteins from 24 species. All retain the leucine at the column corresponding to human MESP2 L125. The human L125V variant occurs in a patient with vertebral segmentation defects. UniProt describes the variant as inactive. Sequence conservation alone does not distinguish DNA binding, dimerization or stability as the affected property. [Human MESP2 genetics](https://pubmed.ncbi.nlm.nih.gov/18485326/) · [UniProt feature records](sources.tsv)

The alignment comparison uses the 55 residue positions of the human MESP2 bHLH domain (81–135). All five SF3 sequences have an aligned residue at 54 positions. Every other leaf has an aligned residue at all 55. Occupancy measures alignment coverage, independent of amino acid identity. [Per-protein alignment](members.tsv)

SF4 forms the vertebrate mesogenin clade of 20 leaves. Its sister clade contains 45 Mesp proteins from five subfamilies. SF6 labels 23 of those 45 leaves, so their common ancestor also contains other subfamilies. The common ancestor of the five SF3 members is the bilaterian family root. SF4, SF17, SF18, SF19 and SF20 each have an exclusive common ancestor. [Subfamily counts and boundaries](subfamilies.tsv)

Fly Sage helps maintain salivary gland identity, whereas vertebrate mesogenins promote presomitic mesoderm differentiation. These primary observations support transcriptional activity across the bilaterian root. The zebrafish mesoderm-formation PAINT seeds meet at the vertebrate duplication. The mouse and fish mutant phenotypes distinguish early mesoderm formation from later rostrocaudal somite patterning. [Fly Sage](https://pubmed.ncbi.nlm.nih.gov/23578928/) · [Mouse and frog mesogenin](https://pubmed.ncbi.nlm.nih.gov/10837126/) · [Mouse Mesp genetics](https://pubmed.ncbi.nlm.nih.gov/34679163/) · [Zebrafish Mesp genetics](https://pubmed.ncbi.nlm.nih.gov/27385009/)

From the repository root, run these commands with the PANTHER 19.0 release database installed. The second and third commands retrieve current database assignments and GO mapping lines.

```sh
uv run python interpro/panther/PTHR20937/alignment.py
uv run python interpro/panther/PTHR20937/sources.py
uv run python interpro/panther/PTHR20937/mappings.py
```
