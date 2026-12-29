# ISL1 review notes

Deep research could not be generated locally: `just deep-research-falcon human ISL1 --fallback perplexity-lite` found only the `claude_code` provider and did not fall back to a usable provider. A follow-up attempt with the CLAUDE.md command form, `just deep-research human ISL1 --provider perplexity`, failed the same way with `Provider 'perplexity' not available. Available: claude_code`. This review therefore used cached UniProt and GOA records, the PTHR24204 phylogenetic summaries, and locally cached primary publications.

ISL1 is a nuclear LIM-homeodomain transcription factor. The direct human insulin-promoter papers support RNA polymerase II cis-regulatory DNA binding, transcription activator activity and BETA2 binding, while the PTHR24204 PAINT rows support the conserved ISL-family DNA-binding transcription-factor, nuclear, transcriptional-activation, neuron-fate and axonogenesis annotations.

Several propagated mouse and rat developmental terms were kept deliberately conservative. Sensory-neuron and sinoatrial-node claims are supported by cached mouse primary papers, pancreas development is supported by the original Islet1 knockout abstract, and UniProt's ISL1 functional synthesis supports keeping the BHF-UCL outflow-tract, right-ventricle, pharyngeal and atrial rows as non-core cardiac developmental roles. Endocardial cushion morphogenesis remains over-annotated because that structure is not named by the second-heart-field progenitor synthesis. The cytokine-production rows from the myocardial-infarction gene-transfer source and the angiogenesis/VEGF rows from that same source were marked over-annotated because the naked-DNA repair assay reported left-ventricular functional salvage, enhanced vascularization and reduced fibrosis rather than direct ISL1 participation in each cytokine-production or angiogenic program. Nuclear receptor binding, estrogen-receptor signaling, Smoothened signaling and calcium-ion import were likewise marked over-annotated because the cited assays support other ISL1 roles rather than those transferred terms.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

ISL1 carried 43 substantive negatives (41 `MARK`, 2 `REMOVE`). Unlike the other genes in this pass
these are not one template applied forty times — each row has its own specific reason. But almost all
share a method: read the abstract of an inaccessible paper, find the annotated process absent from it,
and conclude the curator over-reached. The curators here are **BHF-UCL and RGD**, who read full texts
we do not have.

### 24 of the 43 rows come from one paper, and the reference-level view answers the objection

`PMID:22727192` "Islet-1 gene delivery improves myocardial performance after experimental infarction"
was faulted on 24 rows for "report[ing] ventricular function" rather than the annotated process.
Querying QuickGO **by reference** shows what the curator actually did — 12 annotations, all on mouse
Isl1, all BHF-UCL, split cleanly by evidence code:

- **10 "positive regulation of X production" rows, all IDA**: GM-CSF, IFN-γ, IL-1α, IL-1β, IL-12,
  IL-6, TNF, G-CSF, M-CSF, VEGF.
- **2 in vivo phenotype rows, both IMP**: `GO:0045766` angiogenesis, `GO:0050728` negative regulation
  of inflammatory response.

Those ten analytes are the panel of a standard mouse cytokine antibody array, and the IDA/IMP split
maps onto two different experiments — an array read on cells, and the intramyocardial gene transfer.
The abstract names only the in vivo arm, which is why the array is invisible to us; it also reports
that "Isl1 gives rise to subpopulations of progenitors in both the bone marrow and spleen", so a
cell-based arm exists. The contradiction the review flagged — nine pro-inflammatory cytokines up, yet
inflammation down — resolves the same way: different assays at different levels.

What is verified is the **shape** of the curation, not the paper's content. Under the project's own
rule an annotation pattern is a lead that can *drop* an accusation but never prove one — and it is
enough to drop this one. The 20 array rows become `KEEP_AS_NON_CORE` with an **open
`full_text_request`** naming exactly what to confirm. The two IMP rows are corroborated by the abstract
we can read: "partial salvage of left ventricular function, enhanced vascularization, and reduced
myocardial fibrosis".

### The estrogen-receptor cluster is stated outright in its own abstract

Seven rows trace to `PMID:11043578` "The LIM/homeodomain protein islet-1 modulates estrogen receptor
functions", whose abstract contains each annotated claim verbatim:

- "ISL1 **directly interacts in vivo and in vitro with the rat ER, as well as with various other
  nuclear receptors**" → `GO:0016922` nuclear receptor binding (#51/#52), IDA *and* IPI.
- "ISL1 prevents ER dimerization in solution, thus leading to a **strong and specific inhibition of ER
  DNA binding activity**"; "specifically inhibits the ER-driven transcriptional activation in some
  promoter contexts" → `GO:0033147` negative regulation of intracellular ER signaling (#80/#81).

The reasons on these rows talked instead about "LIM-domain cofactor binding and BETA2-mediated
synergy", which belongs to a *different* paper (the insulin-promoter study, `PMID:19619559`). Four
other rows cite the wrong donor paper the same way — `GO:0045880` smoothened signaling was faulted
using the β-catenin cardiac-progenitor study when its actual donor is the diabetic-neuropathy paper,
and `GO:0090280` was faulted using a knockdown/apoptosis study when its donor is the TCF7L2 paper.

### Donors checked one by one

| row | term | real donor |
|---|---|---|
| #11 | core promoter sequence-specific DNA binding | rat RGD IDA, ER paper — kept, with a `CHECK` on core promoter vs response element |
| #19/#20 | endocardial cushion morphogenesis | mouse BHF-UCL **IGI**, β-catenin/Islet1 |
| #43/#44 | cytoplasm | rat RGD IDA + human NAS — `KEEP_AS_NON_CORE` per `projects/CYTOPLASM.md` |
| #61 | axon regeneration | rat IEP, "Regulation of the LIM-type homeobox gene islet-1 during neuronal regeneration" |
| #90 | positive regulation of smoothened signaling | rat IDA; full text: *"ISL1 positively mediated the SHH signaling pathway"* after lentiviral ISL1 in sciatic nerve |
| #104/#125 | neg. reg. epithelial / mesenchymal cell proliferation | rat IMP, "**Islet-1 is a dual regulator** of fibrogenic epithelial-to-mesenchymal transition" |
| #115 | cardiac cell fate determination | human IDA + mouse MGI IMP, "Notch1/beta-catenin/Isl1 determines cardiac progenitor cell fate" |
| #120/#121 | cellular response to glucocorticoid | rat BHF-UCL IEP — the response-to-X convention |
| #127 | positive regulation of calcium ion import | rat IMP, "**ISL1 mediates the function of TCF7L2** in pancreatic beta cells" |

`GO:0060913` cardiac cell fate determination is promoted to **`ACCEPT`**: ISL1 is the defining marker
and requirement of the second heart field, the evidence is an IDA plus an MGI IMP, and this review
already accepts the equivalent neuronal row (`GO:0048665` neuron fate specification).

### The two REMOVEs stand, on a clearer basis

`GO:0030331` **obsolete** nuclear estrogen receptor binding (#58/#59). The earlier reason read as
though the claim were doubtful — it is not; the abstract states the interaction. The rows go because
GO has **retired the class**, and a request to keep a retired term is not one GO can act on. Nothing
is lost: the live equivalent `GO:0016922` sits on two retained rows, and the regulatory consequence is
on the `GO:0033147` rows.

### Outcome

1 `ACCEPT`, 40 `KEEP_AS_NON_CORE`, 2 `REMOVE` standing. One `full_text_request` opened against
`PMID:22727192`.
