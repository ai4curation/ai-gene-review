# EFCAB12 source records

## Domain mapping

[InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go), retrieved 2026-12-27.

InterPro:IPR002048 EF-hand domain > GO:calcium ion binding ; GO:0005509

[PROSITE PDOC00018](https://prosite.expasy.org/PDOC00018) distinguishes its profile from its sequence pattern.

We also developed a profile that covers the loop and the two alpha helices.

Positions 1 (X), 3 (Y) and 12 (-Z) are the most conserved.

PROSITE consensus pattern (PDOC00018)

D-{W}-[DNS]-{ILVFYW}-[DENSTG]-[DNQGHRK]-{GP}-[LIVMC]-[DENQSTAGC]-x(2)-[DE]-[LIVMFYW]

## Calmodulin EF-hand I

Chain A of 1CLL matches residues 2–149 of human P0DP23 sequence version 1. Its first loop (DKDGDGTITTKE) begins at canonical Asp21. The OD1 atoms of canonical Asp21 and Asp23 contact calcium A149 at 2.42 and 2.50 Å. The Q6NXP0 residues corresponding to positions 1 and 3 of the 12-residue dog-registered loop are Gly209 and Gly211. This comparison aligns loop positions across EF-hands. [PDB 1CLL coordinates](https://files.rcsb.org/download/1CLL.pdb) · [Calmodulin-1](https://www.uniprot.org/uniprotkb/P0DP23/entry)

```text
LINK         OD1 ASP A  20                CA    CA A 149     1555   1555  2.42
LINK         OD1 ASP A  22                CA    CA A 149     1555   1555  2.50
```

## Human interaction records

[IntAct MITAB](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier:Q6NXP0?format=tab27), retrieved 2026-12-27. Fields 14, 1, 2, 7, 9, 29 and 28 identify the interaction record, participants, method, paper, assay host and panel.

intact:EBI-10570774 | uniprotkb:Q6NXP0 | uniprotkb:Q13643 | psi-mi:"MI:1356"(validated two hybrid) | imex:IM-23318|pubmed:25416956 | taxid:4932(yeasx)|taxid:4932("Saccharomyces cerevisiae (Baker's yeast)") | figure legend:supplementary table 2G|full coverage:Only protein-protein interactions|curation depth:imex curation

intact:EBI-10251540 | uniprotkb:Q13643 | uniprotkb:Q6NXP0 | psi-mi:"MI:1112"(two hybrid prey pooling approach) | imex:IM-23318|pubmed:25416956 | taxid:4932(yeasx)|taxid:4932("Saccharomyces cerevisiae (Baker's yeast)") | figure legend:supplementary table 2G|full coverage:Only protein-protein interactions|curation depth:imex curation

intact:EBI-10406686 | uniprotkb:Q6NXP0 | uniprotkb:Q13643 | psi-mi:"MI:0397"(two hybrid array) | imex:IM-23318|pubmed:25416956 | taxid:4932(yeasx)|taxid:4932("Saccharomyces cerevisiae (Baker's yeast)") | figure legend:supplementary table 2G|full coverage:Only protein-protein interactions|curation depth:imex curation

intact:EBI-20929728 | uniprotkb:Q6NXP0 | uniprotkb:P16403 | psi-mi:"MI:0030"(cross-linking study) | pubmed:30021884|imex:IM-26653|doi:10.1074/mcp.ra118.000924 | taxid:9606(human-u2os)|taxid:9606(Homo sapiens U2OS osteosarcoma cell) | figure legend:Table S2-white, Table S1|comment:"\"interaction detected in:  TX100 unsoluble fraction (fractionated nuclei), unfractionated nuclei\""|curation depth:imex curation|full coverage:Only protein-protein interactions

## Human Protein Atlas antibody records

[HPA v25 EFCAB12](https://v25.proteinatlas.org/ENSG00000172771-EFCAB12/subcellular), retrieved 2026-12-27. Entries give antibody, cell line, RNA abundance in nTPM, staining and variation flags where reported.

HPA037694 A-431 0.4 Nucleoplasm Nuclear bodies Yes

HPA037694 U-251MG 0.1 Nucleoplasm Nuclear bodies Yes

HPA037694 U2OS 0.1 Nucleoplasm Nuclear bodies Yes

HPA057532 A-549 0.3 Nucleoplasm Midbody ring Yes Intensity

HPA057532 Hep-G2 0.9 Nucleoplasm

HPA057532 U2OS 0.1 Nucleoplasm

## Domain matches in the canonical human sequence

In Q6NXP0, IPR011992 spans residues 194–265 and PF28620 (EFCAB12_C, IPR063423) spans residues 350–444. [EF-hand domain pair](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011992/protein/uniprot/Q6NXP0/) · [EFCAB12_C](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF28620/protein/uniprot/Q6NXP0/)

## Primary supplementary tables

PMID:25416956, Table S2G, worksheet `2G`, row 1757, columns A–E. [Original workbook](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/588/S-EPMC4266588/Files/NIHMS640363-supplement-10.xlsx). SHA-256 `0a7157f64a1dd4006f3f0081b9c6c82f793985065cad98049a09454a27bc840c`.

```
entrez_gene_ida | entrez_gene_idb | gene_symbol_a | gene_symbol_b | screens_found
2275 | 90288 | FHL3 | EFCAB12 | 1
```

PMID:30021884, Supplemental Table S2, worksheet `TX100_Sol+Insol_Inter-links`, row 4432. Columns N, R, S, T, X and Y are transcribed in workbook order below. Column A identifies the U2OS insoluble fraction, and column H gives scan 23546. The semicolons in the partner fields are present in the workbook. [Original workbook](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/682/S-EPMC6166682/Files/138901_1_supp_169845_pc0m81.xlsx). SHA-256 `f9fcdf01ca35cde09dd624971ad640e731ea8ed33ac87014cbd5ebb0dc7a1b07`.

```
Sequence A | Uniprot IDs A | Positions A | Sequence B | Uniprot IDs B | Positions B
TPKKSK | Q6NXP0 | 471 | ASGPPVSELITKAVAASK | P16403;P10412;P16402 | 45;45;46
```

On canonical Q6NXP0 (sequence version 1), TPKKSK spans residues 470–475. Column Q (Peptide Position A) gives 3, the first Lys of TPKKSK. This places the crosslink at Lys472. Column S reports 471, which is Pro in the canonical sequence. The partner peptide ASGPPVSELITKAVAASK spans residues 35–52 of P10412 (H1.4). Column W (Peptide Position B) gives 12, the internal Lys46, one above the reported 45. The table above preserves the reported coordinates.
