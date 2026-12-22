# H99 dihydrofolate reductase and the primary sequence record

The ENA record S58802.1 cites Sirawaraporn et al. (PMID:8473332) and deposits the CDS translation AAB26198.1. The 229-residue translation matches the reviewed JEC21 reference protein Q07801 (sequence version 1) in full. The deposition names C. neoformans without a strain designation. The match identifies the protein sequence assayed in 1993 without assigning a strain to the source material. [Primary deposition](https://www.ebi.ac.uk/ena/browser/view/S58802) · [JEC21 reference](https://www.uniprot.org/uniprotkb/Q07801/entry)

The H99 sequence J9VT85 has 239 residues. A global alignment pairs the entire 229-residue deposited translation with residues 11–239 of J9VT85. There are 210 identities in 229 paired residues. The only gap is opposite the first ten H99 residues. Reproduce the comparison with Biopython 1.85 by running `python genes/CRYN9/CNAG_04764/CNAG_04764-bioinformatics/compare.py`. The script reads the archived ENA deposition and the tracked H99 UniProt record.

The H99 QuickGO rows give PTN002334404 as their TreeGrafter assignment. In the PANTHER 19 release database, `PantherRelease.locate_node("PTN002334404")` returns PTHR48069, AN129. The leaf PTN002334404 is CRYNJ|EnsemblGenome=CNJ01940|UniProtKB=Q07801. Its lineage passes through PTN000167322 (root), PTN000556119 (Eukaryota), PTN000900019 (Fungi), PTN000900020 (Dikarya) and PTN000900030 (Basidiomycota). The DHFR and tetrahydrofolate biosynthesis IBDs lie at the root. The mitochondrial IBD is at the eukaryotic node and has mammalian seeds. None of the seven H99 rows is an IBA.

The alignment uses global BLOSUM62 scoring with gap-open −10 and gap-extension −0.5. The script also compares the translation against the deposited JEC21 [UniProt FASTA](https://rest.uniprot.org/uniprotkb/Q07801.fasta). All three sequence inputs are included for offline replay.

To check the TreeGrafter assignment with a local PANTHER 19 release database, run the following from the repository root, passing its path as the final argument.

```sh
uv run python - .cache/panther_release/PANTHER19.0.sqlite <<'PYTHON'
from pathlib import Path
import sys
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(sys.argv[1]))
family, node = release.locate_node("PTN002334404")
tree = release.tree(family)
print(family, node, tree.nodes[node].long_id)
print([(tree.ptn_of[n], tree.nodes[n].taxon) for n in tree.lineage(node)])
PYTHON
```
