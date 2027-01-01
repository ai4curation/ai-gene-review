# RBL901 notes

- Reviewed UniProt and GOA on 2026-05-10.
- UniProt describes RBL901 as a retinoblastoma-related protein that recruits histone deacetylase to control transcription [source: file:POPTR/RBL901/RBL901-uniprot.txt "Regulator of biological processes that recruits a histone deacetylase to control gene transcription."].
- UniProt also supports a cell-cycle role through negative regulation of proliferation/mitotic entry [source: file:POPTR/RBL901/RBL901-uniprot.txt "May play a role in the entry into mitosis, negatively regulating the cell proliferation."].
- The IBA GO:0000977 sequence-specific DNA-binding annotation likely overstates direct DNA binding; modified it to GO:0003712 transcription coregulator activity and proposed GO:0005667 transcription regulator complex. The experimental basis for that proposal is recorded below.

- Addressed PR #470 review on 2026-05-10: removed the duplicate NEW GO:0003712 annotation, leaving transcription coregulator activity as the replacement term for GO:0000977 and as the core molecular function.
- Addressed PR #470 third-cycle consistency suggestion on 2026-05-10: changed NEW GO:0005667 original_reference_id to the UniProt file because the term is absent from the GOA rows.

## Evidence for transcription regulator complex membership

Qi et al. used hybrid poplar, Nanlin 895. Their bimolecular fluorescence complementation assay places PeRBR with PeSCR in the nucleus. [source: PMID:40298459 "PeRBR directly interacts with PeSCR in the nucleus"]

Arabidopsis RBR1 forms a complex with E2FA in dividing cells. [source: PMID:22307083 "E2FA maintains a stable complex with RBR1 in proliferating cells."] These experiments support GO:0005667 for black cottonwood RBL901 by similarity. The seven rows in the poplar GOA file are retained separately from this proposed annotation.

## 2026-12-25 — GOA refresh and transcriptional repression

The refreshed QuickGO record for B9GLX8 has nine annotations. It supersedes the seven-row snapshot and the earlier proposal for GO:0005667. GO_Central already assigns transcription regulator complex (GO:0005667) and cell differentiation (GO:0030154) by IBA. Arabidopsis RBR1 is the closest PAINT seed for both. The DNA-binding IBA now lists mouse Rbl2 as well as fly Rbf.

The revised molecular function is transcription corepressor activity (GO:0003714). Truncating the RBR1-binding region of E2FA impairs promoter recruitment in Arabidopsis [source: PMID:22307083 "interferes with RBR1 recruitment to promoters through E2FA"]. RBR1 represses an E2F target in the same species [source: PMID:22879821 "The transcription factor E2F activates the expression of FBL17, which is repressed by RBR1."].

Cell differentiation is a developmental outcome of RBR activity. Arabidopsis E2FA–RBR1 restrains the transition in dividing cells [source: PMID:22307083 "to inhibit premature differentiation and endocycle entry"]. In hybrid poplar, PeRBR overexpression alters xylem development [source: PMID:40298459 "Transgenic poplar overexpressing PeRBR exhibited significant enhancement in AR system architecture and secondary xylem development"].
