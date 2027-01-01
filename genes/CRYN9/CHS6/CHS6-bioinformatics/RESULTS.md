# H99 Chs6 domain architecture and TreeGrafter reference

## H99 protein

UniProtKB J9VWT0 (CNAG_06487, 944 residues) carries the chitin synthase signatures IPR004835 and IPR013616. The QRRRW motif spans residues 647–651 and precedes the first predicted membrane helix at 690–710. The UniProt feature table lists four further membrane spans. This architecture supports a membrane-integrated polymerase. Topology alone does not distinguish the plasma membrane from other membranes.

## Reference lineage

The six electronic GO rows and two ISS rows in the H99 GOA file name J9VWT0 as the subject. TreeGrafter gives PTN001115741 as its reference. In the indexed PANTHER 19.0 PTHR22914 tree this leaf is CRYNJ|EnsemblGenome=CNN02110|UniProtKB=Q5K6V8 (strain JEC21). Its root-to-leaf path is

```text
PTN001115588 > PTN000753047 > PTN009055633 > PTN001115700 > PTN002740707 > PTN001115716 > PTN001115744 > PTN008584448 > PTN001115741
```

In the repository's PTHR22914 PAINT table, PTN001115588 has positive IBDs for chitin synthase activity and chitin biosynthesis. PTN001115700 has fungal plasma membrane and septum IBDs. Both location IBDs include the SF9 protein P30583 (A. nidulans ChsC) among their seeds. Q99127 (U. maydis Chs4, also SF9) seeds the plasma membrane row. Weber et al. independently reported septal fluorescence for all eight U. maydis synthases. These observations support the inferred location while leaving the native distribution of H99 Chs6 unresolved. The path check interprets the reference lineage in the available release. It does not reproduce a TreeGrafter run or change the evidence code to IBA.

## Reproduce

From the repository root, pass the indexed PANTHER 19.0 SQLite file as the argument to the following Python code. The PAINT node rows and subfamily assignments are in `interpro/panther/PTHR22914/PTHR22914-paint.tsv` and `PTHR22914-entries.csv`, respectively.

```python
import re
import sys
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease

record = Path("genes/CRYN9/CHS6/CHS6-uniprot.txt").read_text()
sequence = "".join(record.split("\nSQ ", 1)[1].split("\n", 1)[1].split("//", 1)[0].split())
print(len(sequence), sequence.index("QRRRW") + 1)
print(re.findall(r"^FT   TRANSMEM\s+(\d+\.\.\d+)", record, re.M))
tree = PantherRelease(Path(sys.argv[1])).tree("PTHR22914")
leaf = tree.an_of["PTN001115741"]
print(tree.nodes[leaf].long_id)
print(" > ".join(tree.ptn_of[node] for node in tree.lineage(leaf)))
```
