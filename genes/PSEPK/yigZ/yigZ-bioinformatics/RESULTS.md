# Sequence, structure and localization of PP_0593

PSORTb 3.00 predicts cytoplasm (score 9.97) for the DOT-T1E YigZ record WP_010951864.1. Its 194 residues match all 194 residues of KT2440 Q88QA1. The PSORTdb record reports cytoplasmic calls from CytoSVM and SCL-BLAST and no internal helices from ModHMM. This is a sequence prediction. The strain on the prediction record is DOT-T1E. [PSORTdb record](https://db.psort.org/browse/genome/sequence?version=3.00&id=65932672&dataset=c)

The deposited E. coli K-12 YigZ structure is 1VI7 chain A (P27862). The comparison uses the native sequence interval in the mmCIF reference alignment, excluding cloning residues. Run `python check_evidence.py` in this directory to reproduce both comparisons. The global alignment uses BLOSUM62 with gap-open −10 and gap-extension −0.5. The identity denominator counts aligned residue pairs. [PDB 1VI7](https://www.rcsb.org/structure/1VI7)

```text
PSORTdb input ref|WP_010951864.1||Pseudomonas putida DOT-T1E: 194/194 identical residues.
PSORTb: Cytoplasmic, score 9.97.
1VI7 chain A: P27862, 204 native residues, 2.80 Å.
KT2440 versus 1VI7 native sequence: 78 identities in 191 paired positions (40.8%).
```

The PAINT 19.0 export dated 2026-08-28 assigns both terms at the family root PTN000418654 from mouse IMPACT (MGI:1098233). The bacterial graft path is PTN000418654 → PTN009290131 → PTN008564523 → PTN008564524 → PTN002313964. The leaf corresponds to PAO1 PA0168 (Q9I6W4). The positive TreeGrafter export agrees with the two imported KT2440 rows. The tree service also emits GO-Slim display strings with “(NOT)” on this leaf. The signed family event table records losses on PTN000418709, outside the bacterial path. The mapping and IBD records below establish provenance. [PAINT export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [PANTHER tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR16301)

```text
PTHR16301:AN291	PTHR16301:SF20  GO:0005737;GO:0006446;  	PTN002313964
PANTHER	PTN000418654	PTN000418654		GO:0005737	GO_REF:0000033	IBD	MGI:MGI:1098233	C
PANTHER	PTN000418654	PTN000418654		GO:0006446	GO_REF:0000033	IBD	MGI:MGI:1098233	P
```
