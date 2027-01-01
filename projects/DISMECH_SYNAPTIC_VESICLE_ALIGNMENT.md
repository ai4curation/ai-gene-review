---
title: dismech synaptic vesicle disorders aligned with ai-gene-review
maturity: IN_PROGRESS
description: Coordinated review of dismech disorders of synaptic vesicle dysfunction and the gene reviews, PANTHER families, orthologs, modules and GO-CAMs behind their causal genes
tags: [BIOLOGY_DOMAIN]
species: [human, worm, rat, DROME]
genes: [STXBP1, UNC13A, SYN1, SYT1, SNAP25, VAMP2, STX1B, CPLX1, DNM1, ATP6V0C, TBC1D24, TSPOAP1, CACNA2D4]
index_group: CROSS_CUTTING
---

# dismech synaptic vesicle disorders aligned with ai-gene-review

dismech models how a disease arises; ai-gene-review records what each gene product normally
does. For a monogenic disorder the two should tell one story: the lesion at the head of the
disease pathograph should be a loss or change of exactly the function the gene review calls
core. This page records that comparison for disorders of the synaptic vesicle cycle, and what was
changed on each side to make the two agree.

## Summary

Before the review only three of the 14 disorders could be compared with a gene review at all.
Eight entries named their causal gene on no mechanism node, six genetic records were untyped, and
ten of the 13 genes had no finished human review.

After it:

- All 13 genes have a human gene review: 12 complete, DNM1 a draft.
- All 13 PANTHER families and all six GO-CAM models that use one of the genes have a review.
- All 17 dismech entries name the causal gene on the node that describes its lesion, and every
  one has at least one GO term there that matches a core function of the gene review.
- Fourteen dismech entries were corrected. Three of the corrections removed a molecular function
  that the entry's own evidence did not support.
- The ten family reviews written here agree with every gene review in their families, as checked
  by the family validator.
- No core function of a human review is rejected by an ortholog or paralog review, and no GO-CAM
  activity conflicts with a gene review.

What is still open is listed under [Differences left open](#differences-left-open) and
[Limits](#limits).

The work is on the branch `claude/determined-noether-6mf1pb` of each repository. Both branches were
brought up to date with their `main` on 2027-01-01 and neither has been merged into `main`.

## Scope

The disorders are 17 dismech entries (`scope.yaml` in the `DISMECH_SYNAPTIC_VESICLE_ALIGNMENT/`
directory beside this page):

- the 14 entries that declared `conforms_to` on the dismech `synaptic_vesicle_cycle` mechanism
  module when the project started;
- three other entries for two of the same genes: adult-onset dystonia 22 (TSPOAP1), and familial
  infantile myoclonic epilepsy and DOORS syndrome (TBC1D24).

The genes are the 13 causal genes of the first 14 entries. For each gene the review covers the
human gene review, the PANTHER family it belongs to, the ortholog and paralog reviews already in
this repository, the vesicle-cycle modules that name it, and the GO-CAM models that use it or an
ortholog. DOORS syndrome has a second causal gene, ATP6V1B2, whose review was already complete
and was not re-examined.

## Method

The comparison is the one built for
[DISMECH_METABOLIC_ALIGNMENT](DISMECH_METABOLIC_ALIGNMENT.md), run over this scope with the same
script (`projects/DISMECH_METABOLIC_ALIGNMENT/align_audit.py`). For each gene bound in an
entry's `genetic` records it takes the GO molecular functions and biological processes on the
pathophysiology nodes that name that gene and tests each against the gene review's core
functions, counting a pair as aligned when either term is an is_a/part_of ancestor of the other.
That page sets out why this is a weak test, and the caveats apply here unchanged: the relation is
symmetric and unbounded in distance, node terms are read per node and not per gene, and module
membership is not module coverage. Flag meanings are listed there too.

The script was run twice, before any change and after the last one. Both tables below are
generated from the committed reports (`report-baseline.yaml`, `report-final.yaml`) by
`make_table.py` in the project directory, and each names the revisions it read. The second run
read the two review branches after each had been merged with its `main`. The ai-gene-review
commits made after that run changed family reviews, gene notes files and this page, none of which
the script reads.

## After the review

Run `2027-01-01T14:26:26Z`; dismech `b759ff2a4`; ai-gene-review `ec0e2098f` (after the coordinated review, both branches merged with main); GO `2026-07-26`.

| dismech entry | Gene | Relationship | Origin | Nodes naming gene | Review | Aligned node terms | Unmatched node terms | Modules | Flags |
|---|---|---|---|---|---|---|---|---|---|
| STXBP1_Encephalopathy | STXBP1 | CAUSATIVE | GERMLINE | 2 | COMPLETE | `GO:0016079`, `GO:0017075`, `GO:0030674`, `GO:0031629`, `GO:0035493`, `GO:0099504` | - | synaptic_vesicle_exocytosis | ok |
| UNC13A_Congenital_NDD_with_Epilepsy | UNC13A | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0007268`, `GO:0016079`, `GO:0016082`, `GO:0017075`, `GO:0035543` | - | synaptic_vesicle_exocytosis | ok |
| UNC13A_NDD_with_Seizures_and_Movement_Disorder | UNC13A | CAUSATIVE | GERMLINE | 2 | COMPLETE | `GO:0007268`, `GO:0016079`, `GO:0016082`, `GO:0019992` | `GO:2000300` | synaptic_vesicle_exocytosis | `PARTIAL_ALIGNMENT`, `PARTIAL_COVERAGE` |
| SYN1-Related_Disorder | SYN1 | CAUSATIVE | GERMLINE | 2 | COMPLETE | `GO:0097091`, `GO:0099504`, `GO:0106006` | - | synaptic_vesicle_cycle | ok |
| SYT1_Baker-Gordon_Syndrome | SYT1 | CAUSATIVE | DE_NOVO | 1 | COMPLETE | `GO:0005544`, `GO:0061891`, `GO:0099504` | - | synaptic_vesicle_cycle, synaptic_vesicle_exocytosis | `PARTIAL_COVERAGE` |
| SNAP25_Encephalopathy | SNAP25 | CAUSATIVE | GERMLINE | 4 | COMPLETE | `GO:0005484`, `GO:0016079`, `GO:0016082`, `GO:0099502`, `GO:0099504` | `GO:0017156`, `GO:0035493`, `GO:0061669` | synaptic_vesicle_cycle, synaptic_vesicle_exocytosis | `PARTIAL_ALIGNMENT` |
| VAMP2-Related_Disorder | VAMP2 | CAUSATIVE | GERMLINE | 4 | COMPLETE | `GO:0005484`, `GO:0016079`, `GO:0099502`, `GO:0099504` | `GO:0035493` | glut4_insulin_stimulated_glucose_uptake, synaptic_vesicle_cycle, synaptic_vesicle_exocytosis, vasopressin_receptor_signaling | `PARTIAL_ALIGNMENT` |
| STX1B-Related_Epilepsy | STX1B | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0005484`, `GO:0099504` | - | synaptic_vesicle_cycle, synaptic_vesicle_exocytosis | ok |
| CPLX1-Related_DEE | CPLX1 | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0000149` | - | synaptic_vesicle_exocytosis | ok |
| DNM1_Encephalopathy | DNM1 | CAUSATIVE | GERMLINE | 2 | DRAFT | `GO:0016185`, `GO:0048488`, `GO:0099050`, `GO:0099504`, `GO:1990606` | - | synaptic_vesicle_cycle, synaptic_vesicle_endocytosis | `AIGR_NOT_COMPLETE` |
| ATP6V0C-Related_Epilepsy | ATP6V0C | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0046961` | - | vacuolar_atpase_acidification | ok |
| Developmental_And_Epileptic_Encephalopathy_16 | TBC1D24 | CAUSATIVE | GERMLINE | 4 | COMPLETE | `GO:0005546`, `GO:0031267`, `GO:1903421` | `GO:0006914`, `GO:0032012`, `GO:0051117`, `GO:0070070` | - | `PARTIAL_ALIGNMENT`, `NO_MODULE_MEMBERSHIP` |
| Dystonia_22_Juvenile_Onset | TSPOAP1 | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0044325`, `GO:0098882` | - | synaptic_vesicle_exocytosis | `PARTIAL_COVERAGE` |
| CACNA2D4-related_Retinopathy | CACNA2D4 | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0005246` | - | high_voltage_activated_calcium_channels | ok |
| Dystonia_22_Adult_Onset | TSPOAP1 | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0044325`, `GO:0098882` | - | synaptic_vesicle_exocytosis | `PARTIAL_COVERAGE` |
| Familial_Infantile_Myoclonic_Epilepsy | TBC1D24 | CAUSATIVE | GERMLINE | 3 | COMPLETE | `GO:0005546`, `GO:0031267`, `GO:1903421` | `GO:0032012`, `GO:0048488` | - | `PARTIAL_ALIGNMENT`, `NO_MODULE_MEMBERSHIP` |
| DOORS_Syndrome | TBC1D24 | CAUSATIVE | GERMLINE | 4 | COMPLETE | `GO:0005546`, `GO:0031267`, `GO:1903421` | `GO:0016192`, `GO:0048488`, `GO:0051117`, `GO:0070070`, `GO:0099504` | - | `PARTIAL_ALIGNMENT`, `NO_MODULE_MEMBERSHIP` |
| DOORS_Syndrome | ATP6V1B2 | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0046961` | - | vacuolar_atpase_acidification | ok |

No row carries `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `UNTYPED`, `NO_ORIGIN`, `NO_AIGR_REVIEW`
or `NO_GO_ALIGNMENT`. What remains:

- **`PARTIAL_ALIGNMENT`, six rows.** Some node terms match a core function and others match
  nothing in the review. None is a contradiction; they fall into three kinds.
  - *A process GO does not relate to the review's term.* The TBC1D24 review gives regulation of
    synaptic vesicle recycling as the process. The dismech nodes carry synaptic vesicle
    endocytosis, synaptic vesicle cycle and vesicle-mediated transport, decreased or abnormal,
    and the test relates none of them to the regulation term. The same holds for calcium-ion
    regulated exocytosis on the SNAP25 fusion node and for regulation of synaptic vesicle
    exocytosis, abnormal, on the UNC13A node for the type C variants: the reviews name synaptic
    vesicle exocytosis and priming.
  - *A role the review does not give as core.* The SNAP25 and VAMP2 entries carry SNARE complex
    assembly; the reviews give SNAP receptor activity in synaptic vesicle exocytosis as core, and
    VAMP2's accepted SNARE complex assembly row is not among its core processes. The TBC1D24
    entries carry regulation of ARF protein signal transduction, and ATPase binding,
    proton-transporting V-type ATPase complex assembly and autophagy. The TBC1D24 review
    deliberately gives no v-ATPase function, because two studies disagree on its direction: an in
    vitro study finds that TBC1D24 inhibits the pump by inducing its disassembly (PMID:38593795),
    and a study of mouse knockout neurons finds that it is needed for assembly (PMID:39758816).
    dismech now cites both, one as support and one as refutation.
  - *A process that describes the disease state and not the normal protein.* Spontaneous
    neurotransmitter secretion, increased, on the SNAP25 node for the V48F and D166Y variants.
- **`PARTIAL_COVERAGE`, four rows.** A node term aligns with the review but no module annoton
  reaches it: diacylglycerol binding (UNC13A), calcium-dependent phospholipid binding (SYT1) and
  calcium channel binding (TSPOAP1, both entries). The exocytosis module gives each of these
  proteins one activity.
- **`NO_MODULE_MEMBERSHIP`, three rows.** TBC1D24 is in no module, on purpose: see
  [Modules](#modules).
- **`AIGR_NOT_COMPLETE`, one row.** DNM1.

CACNA2D4 went from no module at the baseline to `high_voltage_activated_calcium_channels`. That
module arrived on `main` independently of this work.

## Before the review

Run `2026-11-13T00:09:13Z`; dismech `0669e13e5`; ai-gene-review `ba3c1b4ad` (baseline before the coordinated review); GO `2026-07-26`.

| dismech entry | Gene | Relationship | Origin | Nodes naming gene | Review | Aligned node terms | Unmatched node terms | Modules | Flags |
|---|---|---|---|---|---|---|---|---|---|
| STXBP1_Encephalopathy | STXBP1 | - | GERMLINE | 0 | none | - | - | - | `UNTYPED`, `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `NO_AIGR_REVIEW` |
| UNC13A_Congenital_NDD_with_Epilepsy | UNC13A | - | GERMLINE | 0 | none | - | - | - | `UNTYPED`, `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `NO_AIGR_REVIEW` |
| UNC13A_NDD_with_Seizures_and_Movement_Disorder | UNC13A | - | DE_NOVO | 0 | none | - | - | - | `UNTYPED`, `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `NO_AIGR_REVIEW` |
| SYN1-Related_Disorder | SYN1 | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0099504` | `GO:0140090`, `GO:7770062` | synaptic_vesicle_cycle | `PARTIAL_ALIGNMENT` |
| SYT1_Baker-Gordon_Syndrome | SYT1 | CAUSATIVE | DE_NOVO | 1 | none | - | - | - | `NO_AIGR_REVIEW` |
| SNAP25_Encephalopathy | SNAP25 | CAUSATIVE | GERMLINE | 0 | none | - | - | - | `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `NO_AIGR_REVIEW` |
| VAMP2-Related_Disorder | VAMP2 | - | GERMLINE | 0 | none | - | - | - | `UNTYPED`, `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `NO_AIGR_REVIEW` |
| STX1B-Related_Epilepsy | STX1B | - | GERMLINE | 0 | none | - | - | - | `UNTYPED`, `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `NO_AIGR_REVIEW` |
| CPLX1-Related_DEE | CPLX1 | CAUSATIVE | GERMLINE | 1 | none | - | - | - | `NO_AIGR_REVIEW` |
| DNM1_Encephalopathy | DNM1 | - | GERMLINE | 0 | DRAFT | - | - | synaptic_vesicle_cycle, synaptic_vesicle_endocytosis | `UNTYPED`, `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `AIGR_NOT_COMPLETE` |
| ATP6V0C-Related_Epilepsy | ATP6V0C | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0046961` | - | vacuolar_atpase_acidification | ok |
| Developmental_And_Epileptic_Encephalopathy_16 | TBC1D24 | CAUSATIVE | GERMLINE | 0 | none | - | - | - | `GENE_ON_NO_NODE`, `NO_GO_ON_GENE_NODES`, `NO_AIGR_REVIEW` |
| Dystonia_22_Juvenile_Onset | TSPOAP1 | CAUSATIVE | - | 1 | none | - | - | - | `NO_ORIGIN`, `NO_AIGR_REVIEW` |
| CACNA2D4-related_Retinopathy | CACNA2D4 | CAUSATIVE | GERMLINE | 1 | COMPLETE | `GO:0005246` | - | - | `NO_MODULE_MEMBERSHIP` |

- **Eight of the 14 entries named their causal gene on no pathophysiology node**
  (`GENE_ON_NO_NODE`). The gene was bound in `genetic`, and the node text described its protein,
  but no node carried a `genes` descriptor, so the pathograph did not link gene to mechanism and
  there was nothing to compare against a gene review.
- **Six genetic records carried no `relationship_type`** (`UNTYPED`), and one carried no
  `variant_origin` (`NO_ORIGIN`).
- **Ten of the 13 genes had no finished human review**: nine had none (`NO_AIGR_REVIEW`) and
  DNM1 was a draft.
- Of the three entries that could be compared, ATP6V0C and CACNA2D4 aligned on their core
  molecular function. SYN1 aligned on the synaptic vesicle cycle process, while two molecular
  functions on its dismech node, `GO:0140090` membrane curvature sensor activity and `GO:7770062`
  vesicle membrane tethering activity, matched nothing in the SYN1 review's core functions.

## Gene reviews

All 13 causal genes now have a human review. Twelve are `COMPLETE`; DNM1 stays `DRAFT` because nine
supported protein-binding rows are kept as non-core under the ClinGen Mendelian instructions, which
the generic validator reports as warnings. The eight human reviews written or changed here (CPLX1,
STXBP1, SYT1, UNC13A, TBC1D24, TSPOAP1, DNM1, SYN1) validate under the validators on `main` as of
2027-01-01, DNM1 with those nine warnings.

| Gene | UniProt | Status | Rows | Core molecular functions | Reviewed by |
|---|---|---|---|---|---|
| STXBP1 | P61764 | COMPLETE | 110 | syntaxin-1 binding; protein-macromolecule adaptor activity (SNARE template); vesicle docking activity | this project |
| UNC13A | Q9UPW8 | COMPLETE | 31 | syntaxin-1 binding (MUN domain opens syntaxin-1); diacylglycerol binding (C1 domain) | this project |
| SYN1 | P17600 | COMPLETE | 40 | cytoskeletal protein-membrane anchor activity | earlier review; one row changed |
| SYT1 | P21579 | COMPLETE | 175 | calcium ion sensor activity; calcium-dependent phospholipid binding; SNARE binding | this project |
| SNAP25 | P60880 | COMPLETE | 95 | helical-bundle zippering fusogenic activity (`GO:0005484`); syntaxin-1 binding | independent review on `main` (SNAP family) |
| VAMP2 | P63027 | COMPLETE | 173 | helical-bundle zippering fusogenic activity (`GO:0005484`) | independent review on `main` (VAMP family) |
| STX1B | P61266 | COMPLETE | 79 | SNAP receptor activity (`GO:0005484`); vesicle docking activity | independent review on `main` (syntaxin family) |
| CPLX1 | O14810 | COMPLETE | 47 | SNARE binding, in regulation of synaptic vesicle fusion | this project |
| DNM1 | Q05193 | DRAFT | 79 | membrane scission GTPase motor activity; SH3 domain binding | existing draft, checked and extended by this project |
| ATP6V0C | P27449 | COMPLETE | 67 | proton-transporting ATPase activity, rotational mechanism; proton transmembrane transporter activity | earlier review, unchanged |
| TBC1D24 | Q9ULP9 | COMPLETE | 29 | phosphatidylinositol-4,5-bisphosphate binding; small GTPase (ARF6) binding. No Rab GTPase-activator activity is asserted | this project |
| TSPOAP1 | O95153 | COMPLETE | 28 | structural constituent of presynaptic active zone; transmembrane transporter (calcium channel) binding | this project |
| CACNA2D4 | Q7Z3S7 | COMPLETE | 8 | calcium channel regulator activity | earlier review, unchanged |

SNAP25, VAMP2 and STX1B were also reviewed by this project, in parallel with the family batches that
reached `main` first. The versions on `main` were kept and this project's copies dropped; the same
applies to the family reviews of `PTHR19305`, `PTHR19957` and `PTHR11566` and to the GO-CAM review of
model `62f58d8800006739`.

`GO:0005484` carries two labels in the table because GO renamed it: QuickGO and the GOA files now say
"helical-bundle zippering fusogenic activity", while the ontology snapshot the validators use, and so
the modules, the STX1B review and dismech, still say "SNAP receptor activity". It is one term.

## PANTHER families

Every family has a review. Names are PANTHER's own, from `interpro/panther/panther.obo`.

| Family | Name | Gene | Verdict | PAINT nodes judged | What the review found | Reviewed by |
|---|---|---|---|---|---|---|
| `PTHR11679` | VESICLE PROTEIN SORTING-ASSOCIATED | STXBP1 | MOSTLY_COHERENT | 8 | `PTN000187656` secretory granule and `PTN000187659` presynaptic dense core vesicle exocytosis are placed too deep; C. elegans UNC-18 sits in the invertebrate subfamily `SF30`, not with human and rat Munc18-1 in `SF35` | this project |
| `PTHR10480` | PROTEIN UNC-13 HOMOLOG | UNC13A | COHERENT | 6 | five nodes sound; synaptic vesicle membrane at `PTN000049880` left unresolved | this project |
| `PTHR10841` | SYNAPSIN | SYN1 | COHERENT | 4 | all four nodes sound | this project |
| `PTHR10024` | SYNAPTOTAGMIN | SYT1 | MOSTLY_COHERENT | 5 | calcium ion sensor activity and calcium-dependent phospholipid binding at the root `PTN000001283` need pruning for synaptotagmin-12 (`SF252`); both are safe for synaptotagmin-1, -3 and -10, and the sensor activity for synaptotagmin-7; plasma membrane is left unresolved because gene reviews of the vesicle isoforms disagree | this project |
| `PTHR19305` | SYNAPTOSOMAL ASSOCIATED PROTEIN | SNAP25 | MOSTLY_COHERENT | 14 | seven nodes need pruning | independent review on `main` |
| `PTHR45701` | SYNAPTOBREVIN FAMILY MEMBER | VAMP2 | MOSTLY_COHERENT | 7 | all seven nodes sound | this project |
| `PTHR19957` | SYNTAXIN | STX1B | MOSTLY_COHERENT | 9 | two nodes need pruning | independent review on `main` |
| `PTHR16705` | COMPLEXIN | CPLX1 | COHERENT | 6 | SNARE complex and terminal bouton nodes left unresolved | this project |
| `PTHR11566` | DYNAMIN | DNM1 | MOSTLY_COHERENT | 8 | three nodes need pruning | independent review on `main` |
| `PTHR10263` | V-TYPE PROTON ATPASE PROTEOLIPID SUBUNIT | ATP6V0C | COHERENT | 1 | sound | this project |
| `PTHR23354` | NUCLEOLAR PROTEIN 7/ESTROGEN RECEPTOR COACTIVATOR-RELATED | TBC1D24 | HETEROGENEOUS | 1 | PAINT propagates no Rab GTPase-activator term anywhere in the family, so the TBC1D24 review, which asserts none, does not conflict with PAINT; only the skywalker/TBC1D24 subfamily was examined; PANTHER 19.0 places that clade in `PTHR23353` (RAB-GAP/TBC-RELATED), which was not reviewed | this project |
| `PTHR14234` | RIM BINDING PROTEIN-RELATED | TSPOAP1 | MOSTLY_COHERENT | 3 | mitochondrion (`PTN001022784`, wrong node) and benzodiazepine receptor binding (`PTN008554881`, too deep) are both seeded only by human TSPOAP1's own rows from the 1999 study that named the protein | this project |
| `PTHR10166` | VOLTAGE-DEPENDENT CALCIUM CHANNEL SUBUNIT ALPHA-2/DELTA-RELATED | CACNA2D4 | MOSTLY_COHERENT | 3 | channel complex and channel activity at `PTN000018330` left unresolved: an auxiliary subunit contributes to channel activity and does not have it | this project |

All ten family reviews written here pass `just validate-families` against the merged corpus, with
no conflict against a gene review. That check exposed four errors in them, now corrected:

- In the synaptotagmin review, five terms were scoped to the subfamilies that inherit the PAINT row,
  although those rows had not been adjudicated. That read as a claim that, for example, synaptic
  vesicle is unsafe for synaptotagmin-1. They are now recorded as unresolved, with what is known
  outside the PAINT clade. Calcium ion sensor activity lists synaptotagmin-3, -7 and -10 beside
  synaptotagmin-1, and exocytic vesicle is no longer family-wide, since synaptotagmin-3 resides in
  the plasma membrane.
- In the RIM-BP review, glutamatergic synapse was scoped to RIM-BP2 only. It now covers RIM-BP1,
  for which the TSPOAP1 review keeps it.
- In the Sec1/Munc18 review, UNC-18 was listed under the vertebrate Munc18-1 subfamily.
- Six verdicts that dispute a PAINT placement did not quote the tree. Each now quotes the node
  summary from the family's tree extract (`<family>-tree-nodes.yaml`).

Four reviews also gained an assessment of the molecular function that a module grounds in the
family: proton transmembrane transporter activity (V-ATPase proteolipid, family-wide, as a
contribution to the c-ring), calcium channel regulator activity (the alpha-2/delta subfamilies),
structural constituent of presynaptic active zone (the neuronal RIM-BPs, not RIMBP3) and
cytoskeletal protein-membrane anchor activity (synapsin-1 and the invertebrate synapsins;
synapsin-2 was not checked).

One notice remains. PANTHER's own classification files put TBC1D24 in `PTHR23353:SF34`, while
UniProt cross-references `PTHR23354:SF122`; the validator accepts both.

## Orthologs and paralogs

`ortholog_compare.py` compares each human review with the ortholog and paralog reviews already in the
repository: 20 pairs, in worm (unc-18, unc-13, snt-1, ric-4, snb-1, unc-64, cpx-1, snn-1, dyn-1, vha-1,
rimb-1), rat (Stxbp1, Syt1), fly (DROME/Syt1), squid (cpx) and human paralogs (SYN2, DNM2, ATP6V0B,
RIMBP2, CACNA2D1). TBC1D24 has no ortholog or paralog review. The output is
`ortholog-comparison.yaml`.

- **No core function of one review is rejected by the other** in any pair.
- Ten shared terms were at first judged in opposite directions, none of them core. Six were
  reconciled, where one verdict contradicted the review's own rows, the PANTHER tree or the evidence
  behind the row:
  - rat Stxbp1, secretory granule and intracellular protein transport (IBA): now kept as non-core,
    as in the human and worm reviews. Human STXBP1, the one-to-one ortholog, is itself a seed of
    the granule node.
  - worm dyn-1, microtubule (IBA): now kept as non-core. dyn-1 is itself a seed of that node,
    through its own spindle microtubule row.
  - human SYT1, postsynaptic density and postsynaptic membrane (IEA): now kept as non-core. The
    rat annotation they are transferred from rests on immunogold electron microscopy
    (PMID:28686803), not on fractionation, as the human review had assumed.
  - human SYN1, Schaffer collateral - CA1 synapse (IEA): now kept as non-core, as in the SYN2 and
    CPLX1 reviews.
- Five shared terms are still judged in opposite directions. They are listed under
  [Differences left open](#differences-left-open).
- Two worm reviews name a broader core function than their human counterpart. dyn-1 has GTPase
  activity where DNM1 has membrane scission GTPase motor activity, although the dyn-1 text itself
  describes membrane fission. unc-18 lacks the SNARE complex assembly and vesicle priming processes
  the STXBP1 review gives. Neither is a conflict; both are candidates for a refinement when those
  reviews are next revisited.

## Modules

The umbrella `synaptic_vesicle_cycle` module and its three stage modules stay `DRAFT`. Each annoton
whose participant is one of the reviewed genes was compared with that gene review's core functions:

- Exocytosis: Munc18-1 gains synaptic vesicle priming, and its role text names the SNARE-template
  role; Munc13 gains positive regulation of SNARE complex assembly; the complexin process becomes
  regulation of synaptic vesicle fusion to presynaptic active zone membrane; the synaptotagmin
  calcium sensor no longer carries vesicle fusion itself, which it triggers and does not execute.
- Endocytosis and cycle: the dynamin annotons use membrane scission GTPase motor activity and
  vesicle scission, as the DNM1 review does.
- STX1B and TSPOAP1 are added as representative members of the syntaxin-1 and RIM-BP participants,
  which were represented only by their paralogs STX1A and RIMBP2.
- ATP6V0C, TBC1D24 and CACNA2D4 are not parts of these modules, and the notes now say why: ATP6V0C
  belongs to `vacuolar_atpase_acidification`, which the loading module refers to; TBC1D24 regulates
  vesicle recycling by a mechanism that is not settled, so no step can be assigned to it; CACNA2D4
  is an auxiliary calcium-channel subunit best established at photoreceptor ribbon synapses and is
  modelled in `high_voltage_activated_calcium_channels`.
- Four `knowledge_gaps` entries that were curation gaps moved to notes.

All four modules validate with no errors against the merged corpus. Seven of the remaining
warnings are scope notices: the annoton's participant is a whole PANTHER family, and the family
review limits the function to named subfamilies. They concern calcium ion sensor activity in the
synaptotagmin family (three annotons), syntaxin-1 binding in the Sec1/Munc18 family, structural
constituent of presynaptic active zone in the RIM-BP family, cytoskeletal protein-membrane anchor
activity in the synapsin family and calcium channel regulator activity in the alpha-2/delta family.
They are expected for as long as a module names the family and not the clade. The other warnings
are review-coverage notices, among them that the worm dyn-1 review and the dynamin family review
do not yet adjudicate membrane scission GTPase motor activity.

## GO-CAM models

Six production models use one of the genes or an ortholog (`gocams/index.tsv`). All six now have a
review.

| Model | Species | Title | Activities reviewed | Verdicts | Reviewed by |
|---|---|---|---|---|---|
| `69729a3800000783` | rat | Stxbp1 SNARE assembly | 3 | 1 wrong, 2 uncertain | this project |
| `682fbcd000006614` | rat | Syp vesicle fusion | 3 | 1 wrong, 2 uncertain | this project |
| `682fbcd000002630` | rat | Syt1 vesicle organization | 5 | 5 uncertain | this project |
| `69729a3800000567` | rat | dense core granule exocytosis | 3 | 1 wrong, 2 uncertain | this project |
| `5b528b1100000489` | worm | XBP-1 is a cell-nonautonomous regulator of stress resistance and longevity | 5 | 1 OK, 4 uncertain | this project |
| `62f58d8800006739` | mouse | Negative regulation of insulin secretion 2 | 7 | 2 OK, 5 uncertain | independent review on `main` |

The recurring finding in the four rat models is a binding term used as the activity of a protein
whose function is something else: rat Vamp2 and Snap25 are SNAREs and should carry `GO:0005484`, not
a binding term. No activity conflicts with a gene review. Rat Unc13a, Vamp2, Snap25, Syp, Sv2a, Cadps
and Csnk1a1 have no gene review in this repository, so their activities could only be checked
against the human reviews.

## What changed in dismech

Fourteen of the 17 entries were edited. CPLX1-Related_DEE, ATP6V0C-Related_Epilepsy and
CACNA2D4-related_Retinopathy already agreed with their gene reviews once those reviews existed and
were left alone. In every edited entry the causal gene is now named on the node or nodes that
describe its own lesion, and the genetic record is typed.

| Entry | Gene | What was wrong | What the nodes naming the gene say now |
|---|---|---|---|
| STXBP1_Encephalopathy | STXBP1 | gene on no node; record untyped; two dangling causal targets; a fusion node carried the calcium sensor's process | syntaxin-1 binding, adaptor activity, SNARE complex assembly and synaptic vesicle fusion to presynaptic active zone membrane, all decreased |
| UNC13A_Congenital_NDD_with_Epilepsy | UNC13A | gene on no node; record untyped; priming node had no priming term | syntaxin-1 binding, synaptic vesicle priming and positive regulation of SNARE complex assembly, all decreased, at the presynaptic active zone |
| UNC13A_NDD_with_Seizures_and_Movement_Disorder | UNC13A | gene on no node; record untyped | type B (gain of function): transmission and exocytosis increased, priming abnormal, since the resting primed pool is unchanged and its refilling is slower; type C: diacylglycerol binding decreased, graded indirect |
| SYN1-Related_Disorder | SYN1 | lesion node carried membrane curvature sensor activity and vesicle membrane tethering activity, both resting on a sentence about where the S79W variant sits | cytoskeletal protein-membrane anchor activity decreased; a separate vesicle clustering node is abnormal and not decreased, because S79W raises clustering and lowers mobility |
| SYT1_Baker-Gordon_Syndrome | SYT1 | lesion node carried calcium ion binding and SNARE binding | calcium ion sensor activity and calcium-dependent phospholipid binding decreased; SNARE binding removed, because the variants leave t-SNARE binding unaffected (PMID:32362337) |
| SNAP25_Encephalopathy | SNAP25 | gene on no node; SNARE complex assembly decreased for every allele | gene on four nodes; SNAP receptor activity abnormal on the lesion node and decreased on the fusion node; SNARE complex assembly abnormal, since I67N destabilizes the complex while V48F and D166Y assemble it prematurely; new priming and unclamped spontaneous fusion nodes |
| VAMP2-Related_Disorder | VAMP2 | gene on no node; record untyped | SNAP receptor activity on the trigger, dominant-negative, haploinsufficiency and fusion nodes |
| STX1B-Related_Epilepsy | STX1B | lesion node carried SNARE binding | SNAP receptor activity decreased: syntaxin-1B is itself a SNARE; the V216E variant, which enhances fusogenicity, is recorded as evidence against a uniform decrease |
| DNM1_Encephalopathy | DNM1 | gene on no node; record untyped; one node bundled reduced transmission with hyperexcitability | membrane scission GTPase motor activity, vesicle scission and synaptic vesicle budding decreased, with a dominant-negative genetic context; the bundled node is split |
| Developmental_And_Epileptic_Encephalopathy_16 | TBC1D24 | gene on no node; lesion node gave GTPase activator activity as the lost function | phosphatidylinositol-4,5-bisphosphate binding and small GTPase binding decreased; regulation of synaptic vesicle recycling abnormal; ATPase binding and V-type ATPase complex assembly decreased, with the opposing study cited as refutation |
| Dystonia_22_Juvenile_Onset | TSPOAP1 | generic adaptor activity on the lesion node; no variant origin | structural constituent of presynaptic active zone and calcium channel (transmembrane transporter) binding decreased |
| Dystonia_22_Adult_Onset | TSPOAP1 | one node bundled the variant with its effect on release; generic adaptor activity; no conformance to the module | a variant node: scaffold dysregulated, calcium channel binding increased; a separate enhanced-release node that conforms to the module and carries the phenotype edges |
| Familial_Infantile_Myoclonic_Epilepsy | TBC1D24 | gene on one node; ARF6 terms had no direction; the endocytosis node named no gene and did not conform | ARF6 binding decreased, for D147H only; phosphatidylinositol-4,5-bisphosphate binding with no direction; the endocytosis node names the gene and conforms to the module |
| DOORS_Syndrome | TBC1D24 | one pump node named both TBC1D24 and ATP6V1B2 | a TBC1D24 anchoring node and a TBC1D24 v-ATPase assembly node, separate from the ATP6V1B2 p.Arg506* node |

Three of these corrections went against the dismech entry and for the gene review on the entry's
own evidence. The TBC1D24 entry asserted loss of Rab GTPase-activator activity on a sentence that
said only that the TBC domain is shared by Rab-GAPs, while a paper it already cited reports that the
domain lacks the catalytic arginine finger and that mammalian TBC1D24 binds ARF6 and not Rab35. The
SYN1 entry bound two molecular functions nobody had measured. The SYT1 entry bound SNARE binding as
the lost function although the variants leave it intact.

The alignment also showed where a blanket "decreased" was wrong for part of an allelic series, which
no gene review can show because it describes the normal protein: SNAP25 V48F and D166Y and UNC13A
type B variants increase or unclamp release, STX1B V216E enhances fusogenicity, SYN1 S79W increases
vesicle clustering, and TSPOAP1 p.Gly1808Ser enhances evoked release.

One correction came from the gene review's reference grading. The TBC1D24 review marks the two
studies of TBC1D24 and the v-ATPase as disputing each other. The two dismech entries that model a
loss of v-ATPase assembly cited only the study that supports it; they now cite the other as
refuting evidence, and DEE16 carries a knowledge-gap discussion on the direction of the effect.

### Module and grouping

The dismech `synaptic_vesicle_cycle` module has seven nodes, two of them new: impaired synaptic
vesicle clustering and reserve pool maintenance, and dysregulated or excessive neurotransmitter
release. All 17 entries conform to it. By node: protein deficiency 13 entries, release failure 9,
calcium-triggered fusion 8, endocytosis and recycling 5, docking and priming 3, dysregulated
release 3 (SNAP25, UNC13A type B, adult dystonia 22), vesicle clustering 1 (SYN1).

The `Synaptic_Vesicle_Cycle_Disorders` grouping has 15 members, five added here. DOORS syndrome and
the CACNA2D4 retinopathy are left out. The defining features of DOORS syndrome are not explained by
the vesicle cycle, and the CACNA2D4 lesion is in the calcium channel of photoreceptor ribbon
synapses, not in a component of the vesicle cycle machinery; it conforms to the module only at the
release-failure endpoint.

### Evidence

Every causal edge this review created carries its own evidence. Of the 257 causal edges in the 17
entries, 73 still have none; all of them predate the review: DEE16 27, DOORS 18, ATP6V0C 14,
familial infantile myoclonic epilepsy 6, STXBP1 4, CACNA2D4 4. Seven of the module's eleven edges
are also uncited and older.

ClinGen gene-disease validity was copied only where ClinGen's assertion is for the entry's own
disease term: both UNC13A entries (Definitive; separate recessive and dominant assertions). For
STXBP1, SNAP25 (both Definitive) and VAMP2 (Moderate) ClinGen classifies the gene against a broader
developmental-disorder term, so no tier was copied.

### What `main` changed meanwhile

While this review was open, dismech `main` changed nine of the same entries, the grouping and the
module. A sweep assigned a node class to every pathophysiology node; the four nodes added here are
classed like their siblings. Two entries were re-curated:

- SYT1_Baker-Gordon_Syndrome gained phenotypes (40 now), C2A-domain variants and the correction that
  epilepsy affects a minority of patients and is not absent. Those changes are kept, with the
  molecular functions above.
- Dystonia_22_Adult_Onset gained phenotypes and five phenotype edges drawn from the single mechanism
  node that this review had split. The edges now leave the enhanced-release node and keep the
  evidence `main` gave them.

## Differences left open

Between dismech and the gene reviews:

- **SNARE complex assembly** is on the SNAP25 and VAMP2 lesion nodes and is not a core process in
  either review. Either the reviews should name it, or the dismech nodes should carry only SNAP
  receptor activity.
- **TBC1D24 and the v-ATPase.** dismech models loss of v-ATPase assembly; the gene review asserts no
  v-ATPase function because the two studies disagree on its direction. dismech records the
  disagreement but keeps its direction.
- **STX1B.** The review's second core function, `GO:0160321`, rests on loss-of-function phenotypes.
  In dismech, V216E may need a dysregulated-release node of the kind SNAP25 and UNC13A type B have.
- **SYN1.** `GO:0106006` cytoskeletal protein-membrane anchor activity is the closest term for
  tethering vesicles to actin and is an imperfect fit.
- **DOORS syndrome.** The cochlear supporting-cell node carries small GTPase binding on weak support.
- **VAMP2.** ClinGen rates the gene-disease relationship Moderate; dismech types it as causative.
- **UNC13A type B.** The definition of `MONDO:0980941` does not match the gain-of-function
  disorder the entry describes.
- **`GO:0005484`** carries its old label in dismech and in the validators' ontology snapshot, and
  its new one in GOA.
- The dismech module has no node for neurotransmitter loading, which the ai-gene-review modules
  treat as a stage.

Between gene reviews of orthologs and paralogs, five shared terms are judged in opposite
directions:

| Term | Kept as non-core | Marked as over-annotated | Why it was left |
|---|---|---|---|
| platelet degranulation | human STXBP1 (IMP) | rat Stxbp1 (IEA, ISO) | the experimental row is kept and its transfer is not |
| response to estradiol | rat Stxbp1 (IEP) | human STXBP1 (IEA) | the same asymmetry, the other way round |
| microtubule binding | human DNM1 | worm dyn-1 (IBA) | an in vitro activity with one fly seed; the worm review argues from the tree |
| plasma membrane | human SYT1 | DROME/Syt1 (IBA) | also split between rat Syt1 and worm snt-1 (kept) and rat Syt4 (over-annotated); the family review records it as unresolved |
| regulation of macroautophagy | human ATP6V0C (NAS) | human ATP6V0B (NAS) | the same row, from PMID:22982048, is judged three ways across 19 V-ATPase subunit reviews (12 over-annotated, 5 non-core, 2 undecided); it needs one decision for the complex |

Two worm reviews name a broader core function than the human one: dyn-1 has GTPase activity where
DNM1 has membrane scission GTPase motor activity, and unc-18 lacks the SNARE complex assembly and
priming processes of STXBP1.

## Limits

- **Two allele-level results are quoted from UniProt and not from the paper.** The TSPOAP1
  p.Gly1808Ser binding result was checked against the journal's article page and agrees; the
  TBC1D24 D147H result on ARF6 binding (PMID:20727515) was not checked. Both evidence items carry a
  full-text request.
- **DNM1 is a draft**, and was not written here.
- **The gene-review checklist was not filled** for the six new human reviews, and the history
  records name the agent tool without a model.
- **ATP6V1B2**, the second DOORS gene, and the family reviews of `PTHR19305`, `PTHR19957` and
  `PTHR11566` were taken from `main` as they are.
- **`PTHR23353`**, where PANTHER 19.0 places TBC1D24, has no review.
- **Validation.** In dismech, `just validate-disorders` passes for all 14 changed entries and the
  module and grouping batches pass, on the tree merged with `main`. In ai-gene-review,
  `just validate` passes for the changed gene reviews, and the family and module validators pass
  for what this branch changes. No pull request has been opened, so neither repository's CI has
  run on the branches.

## Not covered

dismech has further disorders of the synaptic vesicle cycle whose entries do not conform to the
module and were outside this review: Congenital_Myasthenic_Syndrome_7 (SYT2),
Spasticity-Ataxia-Gait_Anomalies_Syndrome (includes VAMP1), SYNJ1-Related_Parkinson_Disease,
DNAJC6-Related_Parkinson_Disease, Adult_Neuronal_Ceroid_Lipofuscinosis (DNAJC5), CEDNIK_Syndrome
(SNAP29), Benign_Familial_Infantile_Epilepsy and Paroxysmal_Dyskinesia (PRRT2),
Autosomal_Dominant_Nonsyndromic_Hearing_Loss_25 (SLC17A8), Auditory_Neuropathy (includes OTOF) and
Neurodevelopmental_Disorder_With_Epilepsy_And_Brain_Atrophy (ATP6V0A1). When this list was drawn up,
VAMP1, DNAJC6, DNAJC5, SNAP29 and ATP6V0A1 had complete gene reviews and SYT2, SYNJ1, PRRT2, SLC17A8
and OTOF had none.
