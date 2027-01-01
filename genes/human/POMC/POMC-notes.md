# POMC - Pro-opiomelanocortin Notes

## Polyprotein Biology

POMC is a paradigm for **post-translational processing** - fundamentally different from alternative splicing. A single mRNA produces ONE precursor protein that is then proteolytically cleaved into multiple bioactive peptides with **distinct and sometimes antagonistic functions**.

### Cleavage Products (from UniProt)

| Peptide | Residues | PRO ID | Function |
|---------|----------|--------|----------|
| Signal peptide | 1-26 | - | Secretion |
| NPP | 27-102 | PRO_0000024966 | Unknown |
| Gamma-MSH | 77-87 | PRO_0000024967 | Pigmentation |
| Potential peptide | 105-134 | PRO_0000024968 | Unknown |
| **ACTH** | 138-176 | PRO_0000024969 | **Stimulates cortisol release** |
| **Alpha-MSH** | 138-150 | PRO_0000024970 | **Anorexigenic, pigmentation** |
| CLIP | 156-176 | PRO_0000024971 | Unknown |
| Beta-LPH | 179-267 | PRO_0000024972 | Lipotropic |
| Gamma-LPH | 179-234 | PRO_0000024973 | Lipotropic |
| Beta-MSH | 217-234 | PRO_0000024974 | Pigmentation |
| **Beta-endorphin** | 237-267 | PRO_0000024975 | **Orexigenic opiate** |
| Met-enkephalin | 237-241 | PRO_0000024976 | Opiate |

### Tissue-Specific Processing

The key insight is that **different tissues produce different peptide combinations**:

1. **Anterior pituitary (corticotrophs)**: ACTH is the primary product
   - ACTH stimulates adrenal cortex to release cortisol
   - Processing stops at ACTH level - alpha-MSH is NOT produced here

2. **Intermediate pituitary** (minimal in adult humans): MSH peptides
   - ACTH is further cleaved to produce alpha-MSH and CLIP
   - This is the main source of MSH in other species

3. **Hypothalamus (arcuate nucleus)**: Both alpha-MSH and beta-endorphin
   - Alpha-MSH: reduces appetite (anorexigenic) via MC4R
   - Beta-endorphin: stimulates appetite (orexigenic), pain modulation

### Antagonistic Functions Within Same Precursor

This is critical for GO annotation:
- **Alpha-MSH**: Anorexigenic (suppresses appetite)
- **Beta-endorphin**: Orexigenic (stimulates appetite)

Both peptides are produced in the same hypothalamic neurons! The balance between them affects feeding behavior.

### GO Annotation Challenges

1. **Gene-level vs peptide-level**: GO annotates the gene, but functions are peptide-specific
2. **Antagonistic functions**: The gene should NOT be simply annotated to both "positive regulation of appetite" and "negative regulation of appetite" without context
3. **Tissue specificity**: ACTH function is relevant for pituitary; MSH function for hypothalamus
4. **PRO ontology**: UniProt provides PRO IDs for each peptide - ideal for peptide-specific GO annotation

### Key References

- PMID:9620771 - POMC mutations cause obesity, adrenal insufficiency, red hair (Krude et al. 1998)
- PMID:12165561 - R236G variant affects beta-endorphin processing, causes obesity

## Comparison to Alternative Splicing

| Feature | Alternative Splicing (e.g., BCL2L1) | Polyprotein Processing (POMC) |
|---------|-------------------------------------|-------------------------------|
| Mechanism | Pre-mRNA splicing | Post-translational proteolysis |
| Regulation point | Nucleus (splicing) | ER/Golgi/secretory pathway |
| mRNA products | Multiple distinct mRNAs | Single mRNA |
| Protein products | Different full-length proteins | Multiple peptides from one precursor |
| Tissue specificity | Splice factor expression | Prohormone convertase expression |
| Example enzymes | - | PC1/3, PC2, carboxypeptidases |

## Questions for GO Curation

1. Should annotations be made at the PRO level for peptide-specific functions?
2. How to handle antagonistic functions from the same gene?
3. Is "regulation of appetite" appropriate when the gene produces both appetite-increasing and appetite-decreasing peptides?

## Falcon deep research integration - 2026-05-12

Falcon deep research was added as `POMC-deep-research-falcon.md`. It reinforces
the existing review's main caution: POMC should be treated as a secreted
prohormone precursor whose cleavage products carry distinct receptor-binding and
physiological activities [source: file:human/POMC/POMC-deep-research-falcon.md "**Pro-opiomelanocortin (POMC)** is best curated in GO as a **secreted prohormone precursor** that is sorted to regulated secretory granules and **proteolytically processed in a tissue-specific manner** to yield multiple bioactive peptides (ACTH, α/β/γ-MSH, β-endorphin; enkephalin motifs embedded in the β-LPH/β-endorphin region)."].

The report specifically supports keeping the generic protein-binding annotation
removed and preferring peptide/receptor-specific terms over broad GPCR or
behavior terms [source: file:human/POMC/POMC-deep-research-falcon.md "**Generic protein binding / identical protein binding:** Do not annotate generic binding (including ... identical protein binding ... ) unless there is direct biochemical interaction evidence for the relevant molecular entity (precursor vs peptide)."]
and [source: file:human/POMC/POMC-deep-research-falcon.md "**Melanocortin receptor binding vs generic GPCR binding:** Prefer **melanocortin receptor binding** terms, with **MC2R specificity for ACTH** explicitly supported; do not use generic ... GPCR binding ... for POMC gene product as a catch-all."].

## 2026-12-06 LIGANDS_IN_SIGNALING decision 4 and the opioid module

- **Decision 4.** Decision 4 of projects/LIGANDS_IN_SIGNALING.md now applies here, as for the endothelins. These rows are MODIFY to hormone activity (GO:0005179), a child of receptor ligand activity that fits the secreted POMC peptide hormones:
  - the melanocortin receptor binding rows (MC1R GO:0070996, MC3R GO:0031781, MC4R GO:0031782);
  - signaling receptor binding (GO:0005102), previously ACCEPT;
  - the two G protein-coupled receptor binding rows (GO:0001664). Their earlier MARK_AS_OVER_ANNOTATED verdicts preferred the specific melanocortin terms that decision 4 retires.
- **IBA row.** The IBA row carries a propagation_review. POMC is itself a seed of the tetrapod PAINT node PTN008517630, so the transfer is sound and only the term is wrong.
- **Withdrawn NEW row.** The NAS NEW corticotropin hormone receptor binding row (GO:0031780) is withdrawn. It cited no reference, and under decision 4 no receptor-binding term is proposed for a ligand.
- **Core functions.** The three receptor-binding core functions now have hormone activity as their molecular function. Each keeps its own cleavage product (ACTH, alpha-MSH for appetite, alpha-MSH for pigmentation) and its processes. They stay separate rather than merging into one hormone-activity core because each peptide acts on a different receptor, tissue and process. The isoform-specific terms of the cleavage products no longer list the retired melanocortin receptor binding terms; beta-endorphin now lists opioid peptide activity.
- **Rows that duplicate an existing term.** The signaling receptor binding IMP row (PMID:9620771) is MODIFY to hormone activity, which GOA already holds as an IMP from the same paper. In practice the MODIFY asks GO to retire the general row; several EDN1 rows have the same shape.
- **Opioid peptide activity.** The NEW opioid peptide activity row (GO:0001515) now rests on a primary paper rather than NAS. It is IDA from PMID:9689128, which shows beta-endorphin binding and activating the human mu opioid receptor: "the A118G variant receptor binds beta-endorphin, an endogenous opioid that activates the mu opioid receptor" [PMID:9689128]. This row anchors the POMC beta-endorphin ligand step added to modules/opioid_receptor_signaling.yaml.
