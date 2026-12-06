# ACOD1 notes

## 2026-12-06

Reviewed ACOD1 as the only human reviewed member of PANTHER:PTHR16943:SF11. The family review already covered PrpD/2-methylcitrate dehydratase biology; this ACOD1 pass extends it to the animal cis-aconitate decarboxylase node PTN000424272.

Core ACOD1 biology is mitochondrial cis-aconitate decarboxylation to itaconate in activated macrophages. PMID:23610393 directly identifies IRG1 as the enzyme that makes itaconate from cis-aconitate, and PMID:31548418 independently assays recombinant human CAD and shows it is homodimeric. PMID:35662396 links LPS-stimulated IRG1-dependent itaconate to TFEB activation and lysosomal antibacterial activity.

The family does not form a standalone human multi-part module: ACOD1 contributes one enzyme activity to broader innate-immune macrophage models. Two production GO-CAMs already cover that context for human ACOD1:

- `62900b6400001385`: Lysosome biogenesis by TFEB and regulation of cytoplasmic retention via phosphorylation by MTOR or alkylation.
- `68b0f0d000007160`: Detoxification of itaconate in macrophages.

Mouse Acod1 stimulus-transfer rows were weighed from their cached PMID support. PMID:23609450 supports LPS tolerance, negative inflammatory/TLR-triggered cytokine regulation, and ROS/A20 induction at the aggregate TLR level, but the abstract-only cache does not expose exact TLR2 or TLR4 assays. PMID:19014335 supports IFN-gamma/TNF responses and says Irg1 is induced by several proinflammatory cytokines and TLR agonists, but the abstract does not name IFN-beta or IL-1. Those four exact ISS rows are therefore `UNDECIDED` instead of removed from incomplete source text.
