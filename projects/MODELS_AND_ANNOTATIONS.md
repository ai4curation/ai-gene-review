---
title: "Models and annotations"
maturity: IN_PROGRESS
tags: [PIPELINE, EVALUATION]
collections: [MODELS]
description: Index of projects that set computational cell models against GO annotations, in both directions
autolink_gene_symbols: false
index_group: CROSS_CUTTING
---
# Models and annotations

**Bottom line:** a computational model of a cell (a genome-scale metabolic
model, a whole-cell model, a Boolean network) is built from gene-function
assignments, and its predictions can be checked against experiment. When a
prediction fails, either the model or an annotation is wrong, so the failure is
a cheap pointer to a specific gene. Neither side is the reference: the projects
in this collection have found errors in GO and UniProt annotations using
models, and errors in models using reviewed annotations. This page indexes
those projects.

## Three directions

| Direction | What it finds | Projects |
|---|---|---|
| Model checks annotation | Annotations that conflict with a model's curated gene-reaction rules, or that a model run shows cannot be right | [Metabolic model analysis](METABOLIC_MODEL_ANALYSIS.md), [Yeast metabolic engineering](YEAST_METABOLIC_ENGINEERING.md), [Whole-cell model](WHOLE_CELL_MODEL.md) |
| Annotation checks model | Model gene assignments, reactions or mechanistic explanations that the reviewed literature does not support | [Metabolic model analysis](METABOLIC_MODEL_ANALYSIS.md), [Yeast metabolic engineering](YEAST_METABOLIC_ENGINEERING.md), [Whole-cell model](WHOLE_CELL_MODEL.md) |
| Annotation builds model | Gaps that only appear when curated modules are run as models | [Executable models](EXECUTABLE_MODELS.md), [Boolean models](BOOLEAN_MODELS.md), [Agent-based trafficking](ABM_TRAFFICKING.md) |

[Genome-wide validation](GENOME_WIDE_VALIDATION.md) sits beside these: it
checks whether a whole genome's annotation set could support a viable cell,
and its planned minimal-genome pilot can reuse the essential-function set of
a whole-cell model.

Examples so far:

- The metabolic model analysis found GO and UniProt wrong for *mdcD* (a
  decarboxylase annotated as a carboxylase) and for HADHB, and the models wrong
  for *rbsD*, *glgX*, CPT1C and HADHB (mapped only to histidase in Recon3D).
  HADHB is the clearest two-sided case: each side corrected the other. A flux-balance run showed that correcting
  *rbsD* turns a no-effect knockout on ribose into a lethal one.
- The yeast metabolic engineering audit of iMM904 found the model assigning
  GPD2 only to a mitochondrial reaction. Unmodified iMM904 secretes no glycerol
  anaerobically, so the error only showed once three anaerobic bypass loops
  were closed: a *gpd2* knockout then had no predicted effect on glycerol. The
  gene rule was corrected and the knockout predictions rerun against known
  mutant phenotypes. The same wrong EC (5.3.3.1) appears on ERG26 in iMM904
  and on NSDHL in Recon3D, by different routes; both models come from BiGG, so
  this is not independent confirmation.
- In the whole-cell model of *Mycoplasma genitalium*, the model's name *pdp*
  (pyrimidine-nucleoside phosphorylase) for MG051 fits the evidence better than
  UniProt's "thymidine phosphorylase", while the model's explanation that Nox
  replaces the E3 subunit of pyruvate dehydrogenase is not supported by the
  enzyme's chemistry.

## Rules the projects share

- **Model output is a lead, not evidence.** A fitted rate constant, a gene-
  reaction rule or a simulated phenotype can point at a gene, but it never
  supports a GO annotation by itself. Put model hypotheses in
  `suggested_questions` and `suggested_experiments`, and judge the annotation
  on the literature and on sequence.
- **A knockout phenotype shows necessity, not function.** That a disrupted gene
  slows or stops growth, in a model or in culture, says the gene is needed. It
  does not say which step the product performs (see "Do not add what curators
  deliberately declined to add" in `CLAUDE.md`).
- **Check where the model's assignments came from.** Many models take their
  gene functions from the same homology transfers that produced the electronic
  GO annotations. Agreement between such a model and those annotations is not
  independent confirmation.
- **Filter known conventions first.** Metabolic models attach every EC number
  of a complex to every subunit; this alone accounts for much of the apparent
  disagreement with UniProt.
- **Record errors on the side where they live.** Annotation errors go into the
  gene review (`REMOVE`, `source_defects`); model errors go into the project's
  own report and, where the model is maintained, to its authors.
