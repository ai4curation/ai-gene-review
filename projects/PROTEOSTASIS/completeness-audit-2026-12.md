---
title: "Proteostasis completeness audit, December 2026"
species: [human]
autolink_exclude: [HSP70, HSP90, RPS7]
---

# Proteostasis completeness audit, December 2026

This note records what was checked, what changed and what is still missing in four parts of
the project: the PN-to-GO mappings, the gene reviews, the pathway modules and the GO-CAM
reviews. It is a companion to the [project page](../PROTEOSTASIS.md), which has not been
updated yet; the last section lists the lines there that are now out of date.

## Summary

| Part | State | What is missing |
|------|-------|-----------------|
| PN-to-GO mappings | Complete: all 2,029 PN nodes have a decision | nothing pending |
| Gene reviews | The 371 planned genes are all reviewed; 1,187 of 3,123 PN genes have a review | 1,936 genes |
| Modules | Five added; most ordered PN pathways now have one | EMC insertion and signal peptidase (fly modules only) |
| GO-CAM reviews | 26 added, covering the core proteostasis models that had none | peripheral models |

## Mappings

Every node is curated: 477 map to a GO term, 96 are context only and 1,456 have no
mapping. No target term is obsolete.

The mappings were complete but not all correct. Projecting them onto genes and comparing
the result with the gene reviews gave 71 gene–term pairs that a review contradicts. Most
came from family nodes that reach inactive or divergent members, the pattern described in
section 4.2 of the project page. The mapping blocks were corrected by adding exceptions or
by changing the term.

| Projection, against the same GOA release | Before | After |
|---|---|---|
| Gene–term pairs | 3,486 | 3,412 |
| Pairs that are new to GOA | 651 | 588 |
| Pairs that disagree with a gene review | 71 | 35 |

In the 35 that remain, the review uses a more specific term, so nothing needs fixing.

Two more pairs are unsettled in the review itself, and the script lists them separately:

- **HYAL2, hyaluronidase activity (contested):** the review accepts the term, but a NOT row for
  it is undecided because only the abstract of its paper is available.
- **ACBD5, pexophagy (undecided):** the review row is still undecided.

HYAL3 also has a NOT row, but it covers only an inactive splice form (O43820-2), so the
mapping stands. The "before" count of 71 included HYAL2 and HYAL3.

To repeat the comparison:

```bash
uv run python projects/PROTEOSTASIS/scripts/pn_projection_review_check.py
```

## Gene reviews

No review of a PN gene has a pending row or a validation error. Coverage by PN branch (a
gene can be in more than one branch):

| Branch | Reviewed | Genes |
|---|---|---|
| Cytonuclear proteostasis | 83 | 174 |
| ER proteostasis | 137 | 269 |
| Mitochondrial proteostasis | 60 | 99 |
| Nuclear proteostasis | 18 | 111 |
| PN regulation | 25 | 40 |
| Translation | 142 | 505 |
| Extracellular proteostasis | 13 | 23 |
| Autophagy-Lysosome Pathway | 497 | 856 |
| Ubiquitin Proteasome System | 426 | 1411 |

**Reviews added in this pass:** HSP90AB1, CDC37, OGT, HUWE1, UBL4A, SAE1, UBA2, UBE2I, SENP1.

**Reviews corrected:** PEX6 (core function added), CAMLG and GET1 (membrane insertase
activity), STIP1 (HSP70–HSP90 adaptor activity) and TULP4 (subunit of a CUL5 ubiquitin
ligase). The status field of 51 other reviews was wrong and was reset.

**Status drift, not changed.** 725 reviews are labelled `COMPLETE` but the current validator
computes `DRAFT` for them. The validator's policies on protein binding and cytoplasm rows
were tightened after those reviews were merged. CLAUDE.md says that reviews merged before the
cytoplasm policy are not retroactively defective, so the labels were left alone.

**Next genes to review.** These are central to their pathways and have no review:

- translation control: EIF4EBP1, EIF4EBP2, EIF4EBP3
- ubiquitin and NEDD8 activation: UBA1, UBA6, NAE1, UBA3, UBE2M
- VCP cofactors: PLAA, YOD1, UBXN6
- chaperones: DNAJA1, HSPBP1, ODF1
- membrane protein quality control: RNF126
- autophagy and lysosome: GABARAPL1, MCOLN1

## Modules

| Module | Covers |
|---|---|
| `ufmylation_cascade` | UFM1 maturation, E1, E2, E3 ligation to ribosomes at the ER, release and removal |
| `tail_anchored_protein_insertion` | SGTA capture, the BAG6 complex, GET3 targeting, GET1–CAMLG insertion |
| `autophagic_lysosome_reformation` | from mTORC1 reactivation to scission of the new lysosome |
| `sumoylation_cycle` | SUMO maturation, conjugation, ligation and removal |
| `hsp90_chaperone_cycle` | client loading, closure, client maturation and release |

GO has no term for autophagic lysosome reformation, so that module has no process id.

Two ordered steps still lack a human or general module: membrane protein insertion by the EMC
and signal peptide cleavage. Both have fly modules (`dmel_er_membrane_protein_complex` and
`dmel_signal_peptidase_complex`) that could be generalised.

## GO-CAM reviews

26 models were reviewed: the UFMylation, integrated stress response, SQSTM1, pexophagy,
mTORC1 and mitochondrial import models, and the yeast and fly models closest to them. The
defects most worth reporting to the model owners are:

| Model | Problem | Confidence |
|---|---|---|
| `654d809000000053` | HDAC6 deacetylates KAT5 in the model, SQSTM1 in the paper | confirmed |
| `654d809000000010` | LYPLA1 has itself as substrate; the paper shows SQSTM1 | confirmed |
| `62f58d8800003277` | ATM is placed in the peroxisomal matrix; the paper shows it on the outer surface | confirmed |
| `6994852c00004096` | Erv1 has a term for a hydrogen donor; the donor is a sulfur group | confirmed |
| `6606056e00000903` | ATF4 induction is drawn as IRES-driven; it is delayed reinitiation | probable |
| `6606056e00001669` | The substrate is RPS7 (P62081); the paper follows UBE2M (P61081) | probable |
| four stress response models | EIF2S1 has a cap-binding term, which is the activity of eIF4E | query |
| three SIFI models | KCMF1 is drawn as a ligase; a later paper found no ligase activity | query |

All are recorded as `source_defects` in the review files, so `just export-source-defects`
picks them up.

Not reviewed: viral models, further mTORC1 variants, cGAS–STING and NF-κB signalling, and
models of single cullin-ligase substrates.

## Changes the project page needs

These belong in a separate status PR once this work is merged:

- Section 4.2: the exceptions listed as "not yet" recorded are now in the mapping files.
- Section 5: the table of gaps counts GO-CAMs only. HSP70, HSP90, GET insertion and
  autophagic lysosome reformation now have modules in this repository.
- Section 7: the item on missing exceptions is done, and so are the reviews of the hub genes
  HSP90AB1, HUWE1 and OGT, which completes that list.
