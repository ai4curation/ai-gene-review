# ACOD1 notes

## 2026-12-06

Reviewed ACOD1 as the only human reviewed member of PANTHER:PTHR16943:SF11. The family review already covered PrpD/2-methylcitrate dehydratase biology; this ACOD1 pass extends it to the animal cis-aconitate decarboxylase node PTN000424272.

Core ACOD1 biology is mitochondrial cis-aconitate decarboxylation to itaconate in activated macrophages. PMID:23610393 directly identifies IRG1 as the enzyme that makes itaconate from cis-aconitate, and PMID:31548418 independently assays recombinant human CAD and shows it is homodimeric. PMID:35662396 links LPS-stimulated IRG1-dependent itaconate to TFEB activation and lysosomal antibacterial activity.

The family does not form a standalone human multi-part module: ACOD1 contributes one enzyme activity to broader innate-immune macrophage models. Two production GO-CAMs already cover that context for human ACOD1:

- `62900b6400001385`: Lysosome biogenesis by TFEB and regulation of cytoplasmic retention via phosphorylation by MTOR or alkylation.
- `68b0f0d000007160`: Detoxification of itaconate in macrophages.

Mouse Acod1 stimulus-transfer rows were weighed from their cached PMID support. PMID:23609450 and UniProt CC:FUNCTION support LPS tolerance, TLR4-linked negative inflammatory/TLR-triggered cytokine regulation, and ROS/A20 induction, while the exact TLR2 ISS row remains `UNDECIDED` because the local cache does not name a TLR2 agonist. PMID:19014335 supports IFN-gamma/TNF induction and says Irg1 is induced by several proinflammatory cytokines and TLR agonists, but these and the IFN-beta, IL-1, and progesterone rows rest on upstream induction rather than a demonstrated ACOD1-protein role in each stimulus response, so they are marked `MARK_AS_OVER_ANNOTATED` consistently.

The 12:52 follow-up corrected that stimulus-row call: existing GO `cellular response to X` annotations can be supported by gene-expression changes, so the IFN-gamma/TNF and progesterone ISS rows with named stimulus support are better kept as non-core context. The IFN-beta and IL-1 ISS rows remain `UNDECIDED` because the exact stimulus support is not present in the local cached abstracts. The cocaine IEA is still marked over-annotated as a rat Ensembl Compara drug-response transfer with no matching human ACOD1 support in the reviewed immune literature.
