# SERPINE1 (plasminogen activator inhibitor-1, PAI-1) — curation notes

Human SERPINE1, UniProtKB:P05121. Fibrinolysis batch of the RGD_PATHWAY_ONTOLOGY
campaign, with PLG, PLAT, PLAU and SERPINF2. This is the gene the other two activator
reviews kept pointing at, so it is worth reading alongside them.

## Deep research

As for the whole batch: perplexity is unavailable and the committed
`SERPINE1-deep-research-asta.md` is off-topic retrieval against the research template's
own prompt text — 20 citations to generic annotation tooling and two mentions of "PAI-1"
in 55 KB, with no synthesis step. Marked `relevance: NONE`; research below by hand.

## Core function

PAI-1 is the primary physiological inhibitor of both plasminogen activators:
[source: file:human/SERPINE1/SERPINE1-uniprot.txt "Is a primary inhibitor of tissue-type plasminogen activator (PLAT) and urokinase-type plasminogen activator (PLAU). As PLAT inhibitor, it is required for fibrinolysis down-regulation and is responsible for the controlled degradation of blood clots"]. As a serpin it works by presenting its reactive-centre loop as a pseudo-substrate;
cleavage triggers the conformational change that translocates and distorts the trapped
protease, giving a covalent, irreversible complex.

Two consequences shape the review:

- `GO:0051918` negative regulation of fibrinolysis and `GO:0010757` negative regulation of
  plasminogen activation are **core** here. That matters because this batch found both
  terms sitting on PLAT and PLAU, where they invert the activators' role. The terms are not
  wrong; they were on the wrong genes.
- `GO:0042730` fibrinolysis, carried by a Reactome TAS from the "Dissolution of Fibrin
  Clot" event, is **not** right for PAI-1. Reactome includes it in the pathway as the
  inhibitor, which is pathway membership rather than GO participation: PAI-1 does none of
  the fibrin cleaving. I checked that this is not simple redundancy — `GO:0051918` is not a
  descendant of `GO:0042730`, because regulation terms sit outside the process they
  regulate — so the row is modified to the negative-regulation term rather than marked too
  general.

## The apparent coagulation contradiction, and why both rows stand

The gene carries `GO:0030194` positive regulation of blood coagulation (IMP) and
`GO:0050820` positive regulation of coagulation (IBA) alongside `GO:0030195` negative
regulation of blood coagulation (IDA and IBA). That reads like a defect, and the temptation
is to flag the odd one out.

It is not a defect. The two directions rest on different mechanisms acting on different
targets, and each row's reference says which:

- The **positive** direction is the core activity read at organism level. PMID:9207454
  characterises human PAI-1 deficiency, in which losing the inhibitor produces a bleeding
  tendency; normal PAI-1 therefore stabilises clots by preventing their lysis.
- The **negative** direction is cofactor-dependent and acts on thrombin, not on the
  plasminogen activators. The IDA's reference is PMID:1695900, "Alteration of serpin
  specificity by a protein cofactor. Vitronectin endows plasminogen activator inhibitor 1
  with thrombin inhibitory properties."

So PAI-1 acts on both arms of haemostasis by different means. Both rows are kept, the
positive as the dominant reading of the core activity and the negative as a non-core,
cofactor-conditional mechanism. This is a case where checking each row's own reference
prevented a tidy-looking correction that would have deleted real biology.

## What this gene's annotations say about the batch's main finding

Reading the five reviews together, the fibrinolysis system shows a consistent annotation
failure mode: **regulatory terms attach to the protein that is regulated rather than to the
regulator.** PAI-1 is where those terms belong, and the evidence that they were misplaced
elsewhere is mostly that the correctly-placed row already exists on this gene.

| term | correct on SERPINE1 | also found on | treatment there |
|---|---|---|---|
| `GO:0051918` negative regulation of fibrinolysis | yes (NAS ×2, IDA) | PLG, PLAT, PLAU | removed from PLG; queried on PLAT and PLAU |
| `GO:0010757` negative regulation of plasminogen activation | yes (IMP ×2, NAS, IDA, IBA) | PLAT, PLAU | queried on both |
| `GO:0045861` negative regulation of proteolysis | yes (IDA, IEA) | PLAT | removed from PLAT |
| `GO:0031012` extracellular matrix | yes (HDA ×2, NAS, IDA) | PLAT, as a correct `NOT` row | accepted on PLAT |

The last row is the instructive one, and it is not a defect at all: PMID:1632457 reports
PAI-1 as a major matrix component and states explicitly that t-PA is never associated with
the matrix, and BHF-UCL recorded exactly that — the positive row on this gene and a
`NOT|located_in` row on PLAT. The first version of the PLAT review misread the negated row as
a positive assertion and asked for its removal; it is accepted there now. The contrast
between the two genes' rows is the clearest single statement in this batch of what
distinguishes the inhibitor from the enzyme.

The two queried cases differ in kind from the removed ones and are recorded as `CHECK`
queries rather than corrections. ComplexPortal propagates a complex's process annotations
to all its components, and for the PAI-1 complexes that places PAI-1's inhibitory processes
on the enzymes it inhibits. The PLAU review shows this is a propagation-policy question and
not a slip: four other ComplexPortal rows on PLAU, from the *activating* uPA–uPAR pairing,
are correct and kept, and only the two from the inhibitory complex invert the role. The
inhibitor-complex membership rows on this gene (`GO:0097180`, `GO:1904090`) are the
legitimate part of the same practice.

## The protease-independent arm

PAI-1 does a substantial amount that has nothing to do with inhibiting proteases:
[source: file:human/SERPINE1/SERPINE1-uniprot.txt "Acts as a regulator of cell migration, independently of its role as protease inhibitor"], and [source: file:human/SERPINE1/SERPINE1-uniprot.txt "As PLAU inhibitor, it is involved in the regulation of cell adhesion and spreading"]. The mechanism is competition with integrins
and uPAR for vitronectin. This is represented in GOA only by downstream process terms
(`GO:0030336`, `GO:0014912`, `GO:2000098`, `GO:2001045`), so the mechanism itself is not
recoverable from the annotations — raised as a `suggested_questions` entry, since there
appears to be no molecular function term for competitive ligand displacement.

Matrix-bound vitronectin is also what stabilises PAI-1 against its spontaneous relaxation
to the latent form, which is why `GO:0031012` extracellular matrix is accepted here as a
second core location rather than treated as a proteomic detection.

`GO:0033629` is obsolete and is marked over-annotated, as elsewhere in this batch. Unlike
the obsolete rows on PLG and PLAU, the underlying claim is squarely this gene's, and the
live term `GO:2001045` is already carried on its own IDA row, so a curator re-expressing
the row has somewhere to put it.
