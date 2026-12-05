# EIF1B review notes

## 2026-12-05

Reviewed human `EIF1B` as the mammalian SUI1-domain paralog in `PTHR10388:SF51`.

Key evidence:

- Human EIF1B has no direct low-throughput translation-initiation assay in GOA. UniProt curates the protein as "Probably involved in translation" and as a member of the SUI1 family.
- `EIF1B-phylo.yaml` places EIF1B under the same `PANTHER:PTN000044132` eIF1 node that is seeded by human EIF1 and yeast SUI1 for `GO:0003743`, `GO:0016282`, and `GO:0043024`.
- The same phylo receipt places the root `GO:0003723` RNA-binding IBD at `PTN000044131`; its seed set includes two short Arabidopsis eIF1/SUI1 proteins as well as longer plant APO proteins, so the row is too broad beside the accepted EIF1-family projections but does not need a PAINT loss on the animal branch.
- `PMID:7904817` identifies a 113-amino-acid human isolog of yeast SUI1 but the abstract does not name EIF1B or test regulation of translational initiation.
- `PMID:32296183` and `PMID:32814053` provide high-throughput yeast-two-hybrid protein-binding rows only.

Row decisions:

- Accepted the PAINT/InterPro projections for translation-initiation-factor activity, translational initiation, 43S-PIC membership, and 40S binding because there is no PAINT loss or gene-specific evidence for EIF1B divergence.
- Kept the PANTHER `GO:0003723` IBA and the HDA mRNA-bound-proteome row as broad non-core RNA-binding calls.
- Removed all bare `GO:0005515` rows under the protein-binding policy.
- Left the `GO:0006446` NAS row `UNDECIDED`, because the cited EST paper supports SUI1/eIF1 identity in general but does not verify that EIF1B regulates translational initiation.
- Marked the ARBA `GO:0010468` row as an over-broad electronic process call next to EIF1B's inferred SUI1-domain initiation role.

No production GO-CAM in `gocams/index.tsv` names EIF1B. EIF1B also does not define a standalone module with EIF1 because the human EIF1B role rests on PAINT and InterPro projection rather than a characterized two-subunit mechanism.
