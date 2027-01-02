# INHA (inhibin alpha subunit, P05111) — curation notes

## Identity / architecture
- UniProt P05111, 366 aa precursor; signal peptide (1-18), propeptides (19-61, 62-232), mature **inhibin alpha chain** (233-366). Member of the **TGF-beta family** (cystine-knot cytokine fold; IPR029034, IPR017175 Inhibin_asu, Pfam PF00019 TGF_beta) [source: file:human/INHA/INHA-uniprot.txt "Belongs to the TGF-beta family"].
- PANTHER PTHR11848:SF117 INHIBIN ALPHA CHAIN.

## Core biology
INHA is the **alpha subunit**. It does NOT homodimerise into an activin; it heterodimerises with a beta subunit to form **inhibin**:
- alpha + beta-A (INHBA) = **inhibin A** (GO:0043512 inhibin A complex)
- alpha + beta-B (INHBB) = **inhibin B** (GO:0043513 inhibin B complex)

Inhibin is (1) an endocrine **hormone** that suppresses pituitary FSH, and (2) an **activin antagonist**.
- Endocrine hormone / FSH suppression: [source: file:human/INHA/INHA-uniprot.txt "Inhibits the secretion of FSH from the anterior pituitary gland by acting on pituitary gonadotrope cells"]; EDF paper describes inhibin as "a gonadal protein that suppresses the secretion of pituitary follicle-stimulating hormone" [PMID:3267209]. alpha-inhibin peptides bind human pituitary membranes with high affinity (Kd 0.37 nM) [source: PMID:3035540 "human pituitary has specific binding sites for alpha-inhibins"].
- **Activin antagonism mechanism**: inhibin binds activin type II receptors (ACVR2A/ACVR2B) and the co-receptor **betaglycan (TGFBR3)**, forming a stable complex that **sequesters the type II receptor while excluding the type I receptor (ALK4)**, so no SMAD signalling occurs [source: file:human/INHA/INHA-uniprot.txt "Antagonizes activin A by binding to the proteoglycan, betaglycan, and forming a stable complex with and, thereby, sequestering type II activin receptors while excluding type I receptor"].
  - Betaglycan is an **inhibin co-receptor** that confers inhibin sensitivity [source: PMID:10746731 "the type III TGF-beta receptor, betaglycan, can function as an inhibin co-receptor with ActRII"] [source: PMID:10746731 "betaglycan binds inhibin with high affinity"].
  - Inhibin binds the type II activin receptor (ActRII) at the same hydrophobic surface as activin [source: PMID:10652306 "Inhibin also binds type II activin receptors and antagonizes many activin effects"].
  - Dominant-negative / competitive: [source: PMID:9032295 "the inhibin antagonistic effects on activin-induced biological responses are mediated through a competition for the type II activin receptor but also require the presence of an inhibin-specific binding component"]; [source: PMID:7890768 "inhibin may be a natural antagonist of assembly of the heterodimeric activin receptor complex through a dominant-negative mechanism"].
  - TGFBR3L is a related inhibin B co-receptor regulating female fertility [PMID:34910520].

## Chosen core MFs (OLS-grounded)
- **GO:0005179 hormone activity** — endocrine FSH-suppressing hormone (OLS: GO:0005179). Core.
- **GO:0140311 protein sequestering activity** — OLS def "Binding to a protein to prevent it from interacting with other partners..." fits sequestration of type II activin receptors exactly (IDA, PMID:10652306). Core.
- Core BPs: GO:0032926 negative regulation of activin receptor signaling pathway (IDA); GO:0046882 negative regulation of FSH secretion.

## Antagonist, NOT agonist — do not over-call cytokine/receptor-ligand
- Inhibin does not activate receptors, so **GO:0005125 cytokine activity** (agonist sense) is not the core function; kept non-core as a broad TGF-beta-family secreted-ligand classification. Same for GO:0008083 growth factor activity.
- The betaglycan/TGFBR3 binding is a non-signalling **co-receptor** interaction used for antagonism → kept non-core (consistent with the co-receptor carve-out), not MODIFYed to receptor ligand activity.

## Annotations describing ACTIVIN (not inhibin alpha) — mis-attribution
Several GOA rows cite activin-focused papers and describe **activin** functions attributed to the alpha subunit. The alpha subunit is NOT part of activin, and inhibin generally OPPOSES activin [source: file:human/INHA/INHA-uniprot.txt "Inhibins appear to oppose the functions of activins"].
- **GO:0046881 positive regulation of FSH secretion** (TAS PMID:12456957): directly contradicts inhibin biology (inhibin is a *negative* FSH regulator). This is activin's role → REMOVE + source_defect (WRONG_GENE_PRODUCT; belongs on a beta subunit/activin).
- Hemopoietic/immune activin-A functions from the review "role of activin A in regulation of hemopoiesis" [source: PMID:12456957 "Activin A, a cytokine member of the transforming growth factor-beta superfamily"] [source: PMID:12456957 "In the B-cell lineage, activin A is a cell cycle inhibitor, a mediator of apoptosis, and a cytokine antagonist"]: neg reg B-cell differentiation, neg reg macrophage differentiation, neg reg type II IFN production, neg reg phosphorylation, neg reg cell cycle → MARK_AS_OVER_ANNOTATED (activin-A functions over-annotated to alpha).
- Erythroid differentiation / hemoglobin from activin-A papers: GO:0030218 erythrocyte differentiation (NAS PMID:1310063) → MARK_AS_OVER_ANNOTATED; GO:0042541 hemoglobin biosynthetic process (IDA PMID:1310063 "Effect of activin A on globin gene expression in purified human erythroid progenitors") → UNDECIDED (cached abstract-only; cannot verify inhibin itself was assayed; topic is activin A).
- GO:0001501 skeletal system development (TAS PMID:10865214 "Activin increases bone mass...") → MARK_AS_OVER_ANNOTATED (activin bone effect).
- Cell-cycle/proliferation rows backed by PMID:9032295 (which DID assay inhibin as an activin antagonist in erythroid cells) are kept non-core (real but peripheral antagonism readout).

## Odd electronic ortholog transfers (rat P17490, Ensembl Compara GO_REF:0000107)
- GO:0001750 photoreceptor outer segment, GO:0001917 photoreceptor inner segment, GO:0043025 neuronal cell body → not established for human inhibin alpha; over-propagated → MARK_AS_OVER_ANNOTATED.
- GO:0034711 inhibin binding (enables) → annotating the inhibin subunit itself with "inhibin binding" (OLS: binding to an inhibin monomer) is odd; co-receptor concept belongs to betaglycan → MARK_AS_OVER_ANNOTATED.

## Localization
- Secreted [source: file:human/INHA/INHA-uniprot.txt "Secreted"]; GO:0005576 extracellular region ACCEPT. GO:0005886 plasma membrane (is_active_in, IDA PMID:10652306) kept non-core — acts at the membrane on receptors.

## Protein binding
- All bare GO:0005515 protein binding rows (SIAH1 interactome hits, beta-subunit and receptor/betaglycan IPIs) → REMOVE per protein-binding policy; informative content is captured by GO:0005102 signaling receptor binding (ACVR2A) and the complex terms.

## Disease
- INHA variants linked to premature ovarian failure (A257T) and early-onset epithelial ovarian tumors (R60L) [file:human/INHA/INHA-uniprot.txt]; not GO-annotatable as function here.
