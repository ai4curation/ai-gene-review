---
title: "Whole-cell model of Mycoplasma genitalium vs gene reviews"
maturity: IN_PROGRESS
tags: [EVALUATION]
collections: [MODELS]
description: Reviewing the genes behind the whole-cell model's knockout mismatches, and what each side corrects in the other
species: [MYCGE]
genes: [pdhD, nox, thyA, tdk, deoD, deoA]
index_group: BACTERIA
---
# Whole-cell model of *Mycoplasma genitalium* vs gene reviews

**Bottom line:** Karr et al. 2012 (PMID:22817898) built a whole-cell model of
*M. genitalium* that assigns every annotated gene to one of 28 cellular
processes. Where its single-gene knockout predictions disagreed with measured
growth, the authors proposed new gene functions or refitted rate constants. We
reviewed the six genes behind three of those cases: one essentiality mismatch
and two growth-rate mismatches. The model's gene functions
mostly agree with the reviewed annotations, and in one case beat UniProt's, but
none of its three explanations for the mismatches holds up as stated. In the
other direction, the reviews removed two wrong electronic annotations that the
model never relied on. The other 84 essentiality mismatches in Figure 6A are a
queue of genes worth reviewing the same way.

We are doing this because a model whose prediction fails points at a specific
gene for a reason a sequence pipeline cannot see, and because a model built on
reviewed annotations would simulate better biology than one built on homology
transfers.

## The model

- 525 genes, 28 submodels with different mathematics (flux balance for
  metabolism, stochastic models for transcription, translation, replication and
  decay), integrated on a 1 s time step.
- Gene functions were "primarily based on homologs identified by bidirectional
  best BLAST" from the CMR annotation, refined from about 900 sources. Most
  assignments are therefore homology transfers, not *M. genitalium* assays.
- The model calls 284 genes essential and 117 nonessential. Knockout
  essentiality matched transposon data (Glass et al. 2006, PMID:16407165) for
  316 of these 401 genes (79%): 270 essential in both, 46 nonessential in both,
  14 predicted essential but disrupted in culture (lpdA among them), and 71
  predicted nonessential but never disrupted (Figure 6A).
- Separately, the growth rates of four disruption strains differed
  quantitatively from the model's predictions (Figure 7A); thyA and deoD are
  two of them.

## Pilot: three mismatch cases, six genes

The first case is an essentiality mismatch (Figure 6A); the other two are
growth-rate mismatches (Figure 7A).

| Case | Model's explanation | Review verdict |
|---|---|---|
| pdhD (model *lpdA*, MG271) / nox (MG275), essentiality | The lpdA strain lives because Nox replaces LpdA, the E3 subunit of pyruvate dehydrogenase, by substrate promiscuity (fitted kcat about 50 s⁻¹) | **Not supported.** Nox lacks the class-I redox disulfide the E3 uses on the lipoyl group, the E3 reaction reduces NAD⁺ while an NADH oxidase oxidises NADH, and 25% identity is background within this enzyme family. Polar effects and residual PdhD activity were not ruled out. |
| thyA (MG227) / tdk (MG034), growth rate | The thyA strain's growth rate is matched by lowering the Tdk rate constant | **Cannot be checked.** No *Mycoplasma* thymidine kinase has been purified. In *M. pneumoniae*, losing thyA raises thymidine kinase activity about tenfold (PMID:20860090), so a single lowered constant probably stands in for regulation or thymidine supply. A second thymidylate synthase is also possible. |
| deoD (MG049) / deoA (model *pdp*, MG051), growth rate | The deoD strain lives because Pdp makes the same products from deoxyuridine | **Reasoning has errors.** The paper gives deoxyadenosine breakdown D-ribose 1-phosphate instead of 2-deoxyribose 1-phosphate, and a pyrimidine phosphorylase cannot make adenine; only the deoxyribose 1-phosphate is shared. |

What each side corrected in the other:

- **Model corrects annotation.** The model's name *pdp* (pyrimidine-nucleoside
  phosphorylase) fits MG051 better than UniProt's "thymidine phosphorylase":
  the *M. hyorhinis* ortholog prefers uridine (PMID:22475552).
- **Annotation corrects model.** The three explanations above. The model also
  leaves out deoxyuridine phosphorylation by Tdk and any second thymidylate
  synthase.
- **Review corrects electronic annotation, model not involved.** REMOVE
  GO:0004645 1,4-alpha-oligoglucan phosphorylase activity on deoA (a wrong
  InterPro2GO mapping), GO:0006103 2-oxoglutarate metabolic process on pdhD
  (the organism has no OGDH complex and no TCA cycle), and GO:0006259 DNA
  metabolic process on tdk (a nucleoside salvage kinase does not act on DNA).

Model output was used only as a lead: fitted rate constants and knockout
phenotypes appear in `suggested_questions` and `suggested_experiments`, never
as support for an annotation.

## Open items

- [ ] PTHR22912 family review rates the PTN000530299 GO:0006103 node SOUND with
      no *M. genitalium* exception, which now disagrees with the pdhD REMOVE.
- [ ] Read the model's strain table (Table S1) and Data S1. UniProt calls deoD
      "probably essential" from the transposon screen, while the model paper
      grew a deoD strain; the rate-constant comparisons are only in Figure 7H
      and Data S1.
- [ ] Review the remaining essentiality mismatches: the 71 genes the model
      calls nonessential but culture says are needed (missing function in the
      model, or a misassigned gene), then the other 13 the model calls
      essential that were disrupted in culture.
- [ ] Identify the current whole-cell models of the JCVI-syn3A minimal cell and
      decide whether they are a better target than the 2012 model.
- [ ] Use the model's gene-to-process map as the minimal-genome
      essential-function set for [Genome-wide validation](GENOME_WIDE_VALIDATION.md).
