# EIF2S3B mapping records

InterPro mappings from the [GO external2go distribution](https://current.geneontology.org/ontology/external2go/interpro2go), version 2026/07/06.

```text
InterPro:IPR000795 Translational (tr)-type GTP-binding domain > GO:GTPase activity ; GO:0003924
InterPro:IPR000795 Translational (tr)-type GTP-binding domain > GO:GTP binding ; GO:0005525
InterPro:IPR004161 Translation elongation factor EFTu-like, domain 2 > GO:GTP binding ; GO:0005525
InterPro:IPR044127 Initiation factor eIF2 gamma, domain 2 > GO:tRNA binding ; GO:0000049
InterPro:IPR044128 Initiation factor eIF2 gamma, GTP-binding domain > GO:GTP binding ; GO:0005525
```

Reaction mapping from the [GO Rhea mapping](https://current.geneontology.org/ontology/external2go/rhea2go), GO release 2026-07-26.

```text
RHEA:19669 > GO:GTPase activity ; GO:0003924
```

## Displayed sequences

The displayed human EIF2S3B and EIF2S3 sequences match at 465 of 472 positions, including all residues in the three predicted GTP-binding intervals of Q2VIR3 (51–56 AHGKST, 190–193 NKID and 225–227 SAQ). Run from the repository root with Biopython installed.

```python
from Bio import SeqIO
from pathlib import Path

def displayed(symbol):
    record = Path("genes/human") / symbol / f"{symbol}-uniprot.txt"
    return str(SeqIO.read(record, "swiss").seq)

retrocopy, parent = displayed("EIF2S3B"), displayed("EIF2S3")
assert len(parent) == len(retrocopy) == 472
print(sum(a == b for a, b in zip(retrocopy, parent)), len(parent))
for start, end in [(51, 56), (190, 193), (225, 227)]:
    print(start, end, retrocopy[start-1:end], parent[start-1:end])
```

## Yeast donor record

On 2026-12-30 the exact-term QuickGO query for P32481 and GO:0003924 returned UniProt annotation `UniProtKB:P32481!237945644`, EXP, PMID:3888990, dated 2025-10-27. This identifies the later database attribution. The scope of the 1985 assay and the 1993 subunit identification are evaluated separately in the gene review. [QuickGO exact-term query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AP32481&goId=GO%3A0003924&goUsage=exact)
