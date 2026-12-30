# Chs8 domain architecture and PANTHER reference placement

H99 CNAG_07499 encodes the 1,032-residue protein J9VGT6. The H99 sequence contains the QRRRW motif at residues 685–689, upstream of the first predicted membrane span at 728–748. UniProt lists seven predicted helices. The sequence architecture and InterPro signatures IPR004835 and IPR013616 support a membrane-integrated chitin polymerase. The helices alone do not specify a membrane compartment.

The H99 GOA rows name PTN001115745 as their TreeGrafter reference. In PANTHER 19.0 this leaf represents CNC00050 (Q5KLB8) from the JEC21 reference strain. Its lineage is

```text
PTN001115588 > PTN000753047 > PTN009055633 > PTN001115700 > PTN002740707 > PTN001115716 > PTN001115744 > PTN008584448 > PTN001115745
```

In the PTHR22914 PAINT table, the root carries positive ancestral annotations for chitin synthase activity and chitin biosynthesis. PTN001115700 carries fungal plasma membrane and septum annotations. H99 Chs8 and the septum seed A. nidulans ChsC (P30583) belong to SF9. U. maydis Chs4 (Q99127) belongs to SF9 and seeds the plasma membrane annotation. Independent microscopy in U. maydis covers all eight synthases, including Chs4. TreeGrafter assigned H99 Chs8 to cell periphery and septum. The more specific H99 plasma membrane annotation comes from SL-0039. Reconstructing a reference path does not identify a compartment observed directly in H99.

Both ISS donors, S. cerevisiae Chs3 (P29465) and H99 Chs3 (J9VXM5), belong to SF16. The conserved reaction can be assessed across the subfamilies without assigning donor-specific physiological roles to Chs8.

## Reproduce the sequence and tree checks

Run this Python code from the repository root, passing the indexed PANTHER 19.0 SQLite file as its argument. The node annotations are in `interpro/panther/PTHR22914/PTHR22914-paint.tsv`. The adjacent `PTHR22914-entries.csv` identifies the species and subfamily for each accession.

```python
import re
import sys
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease

record = Path("genes/CRYN9/CHS8/CHS8-uniprot.txt").read_text()
residues = record.split("\nSQ ", 1)[1].split("\n", 1)[1].split("//", 1)[0]
sequence = "".join(residues.split())
print(len(sequence), sequence.index("QRRRW") + 1)
print(re.findall(r"^FT   TRANSMEM\s+(\d+\.\.\d+)", record, re.M))
tree = PantherRelease(Path(sys.argv[1])).tree("PTHR22914")
leaf = tree.an_of["PTN001115745"]
print(tree.nodes[leaf].long_id)
print(" > ".join(tree.ptn_of[node] for node in tree.lineage(leaf)))
```
