---
title: "Ligand-Named Receptor Terms That Inherit Kinase Activity"
description: >-
  GO's ligand-named receptor terms (insulin, FGF, VEGF, TGF-beta receptor activity
  and others) are is_a the transmembrane receptor kinase classes, so annotating a
  non-kinase co-receptor or decoy to them silently asserts kinase activity.
maturity: SCOPING
index_group: CROSS_CUTTING
species: [human, mouse, rat, DANRE, DROME]
genes: [INSR, IGF1R, INSRR, TGFBR3, FGFRL1, EFEMP1, EFNA4, ROR1, ROR2, NRP1, NRP2, PDGFRL, ENG, EPHB6, EPHA10]
autolink_exclude: [FGF, VEGF, PDGF, EGF, HGF, SCF, BMP, TGF]
last_reviewed: '2026-12-07'
manifest:
  artifacts:
    - href: https://claude.ai/artifact/Nh53LRfuCneZN9LyEVYKbB
      title: Proposal for the GO ontology group
      description: AI generated
proposed_ontology_changes:
- change_type: NODE_MOVE
  ontology: GO
  about_node:
    id: GO:0070123
    label: transforming growth factor beta receptor activity, type III
  old_value: GO:0005024
  subject:
    id: GO:0015026
    label: coreceptor activity
  predicate: rdfs:subClassOf
  change_dsl: move GO:0070123 rdfs:subClassOf GO:0005024 from GO:0005024 to GO:0015026
  justification: >-
    GO:0070123 is defined as combining with TGF-beta and facilitating ligand binding
    to the type I and type II receptors. Betaglycan (TGFBR3), the protein the term was
    made for, has a short cytoplasmic tail and no kinase domain. Its parent GO:0005024
    is defined as transmitting the signal across the membrane by protein
    serine/threonine kinase catalysis, and is itself is_a GO:0004675. So every
    GO:0070123 annotation, including the IDA rows on human and mouse TGFBR3, entails
    serine/threonine kinase activity, contradicting the term's own definition. The
    child is older than the contradiction: GO:0070123 was created under GO:0005024 on
    2008-11-22, and the catalysis clause was added to the parent's definition on
    2012-02-05. GO:0015026 coreceptor activity ("in cooperation with a nearby primary
    receptor") matches the type III definition and has no catalytic ancestor. Keeping
    the ligand by adding has_part GO:0050431 transforming growth factor beta binding
    would preserve what the TGF-beta parent contributed apart from the kinase.
  supported_by:
  - reference_id: PMID:10746731
    supporting_text: betaglycan, can function as an inhibin co-receptor with ActRII
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
  affected_annotations:
  - genes/human/TGFBR3/TGFBR3-ai-review.yaml
- change_type: REMOVE_MAPPING
  ontology: GO
  about_node:
    id: GO:0070123
    label: transforming growth factor beta receptor activity, type III
  old_value: EC:2.7.11.30
  justification: >-
    GO:0070123 carries skos:broadMatch EC:2.7.11.30 (receptor protein
    serine/threonine kinase), added in the 2024 GO-EC alignment of catalytic activity
    terms. The term's definition names no reaction, and the protein it describes
    (betaglycan) has no kinase domain, so a mapping to a kinase EC class is wrong
    whatever is decided about the term's parent. It should be removed, not demoted:
    broadMatch still tells EC consumers the term is a kind of that reaction.
  origin: SELF_PROPOSED
  confidence: CONFIRMED
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
  affected_annotations:
  - genes/human/TGFBR3/TGFBR3-ai-review.yaml
- change_type: COMPLEX_CHANGE
  ontology: GO
  about_node:
    id: GO:0004714
    label: transmembrane receptor protein tyrosine kinase activity
  justification: >-
    About 25 ligand-named receptor activity terms are asserted is_a GO:0004714
    (EGF, FGF, HGF, insulin, IGF, M-CSF, PDGF alpha and beta, SCF, VEGF, PlGF, BDNF,
    ephrin, boss, collagen receptor) or GO:0004675 (TGF-beta type I, II and III,
    activin type I and II, BMP). Since go-ontology 23056 (2022) their textual
    definitions say only "combining with an X receptor ligand and transmitting the
    signal across the plasma membrane", with no catalysis clause; only five carry one (SCF,
    M-CSF, boss, collagen and TGF-beta receptor activity). The kinase content therefore arrives by
    inheritance alone, and a curator who reads the definition cannot see it. Curators
    have annotated non-kinase co-receptors, decoys and pseudokinases to these terms
    on definition-correct grounds: FGFRL1 (IDA, PMID:12813049) to FGF receptor
    activity, neuropilins (TAS, NAS, IMP, zebrafish IDA, and the InterPro2GO mapping
    of IPR014648 Neuropilin family) to VEGF receptor activity, PDGFRL to PDGF
    receptor beta activity, TGFBR3, TGFBR3L and endoglin to TGF-beta receptor
    activity, and EPHB6 and EPHA10 to ephrin receptor activity. Each such row also
    asserts EC:2.7.10.1 or EC:2.7.11.30 through the closure, which the 2024 EC
    broadMatch mappings on 23 of these terms now make explicit. Proposed fix: move
    the ligand-named terms under a non-catalytic receptor class, either
    GO:0004888 transmembrane signaling receptor activity directly or a new grouping
    "ligand-named transmembrane receptor activity", keeping their has_part ligand
    binding and part_of pathway links, and drop the EC broadMatch xrefs from them.
    Kinase receptors then carry GO:0004714 or GO:0004675 as a separate annotation.
    Of the 37 human Swiss-Prot proteins with a kinase domain on these terms, 35
    already have a direct GO:0004714 row (13 curated or experimental, 3 IBA, 19 IEA
    only, INSR among the last); the two without are the pseudokinases EPHA10 and
    EPHB6. A PAINT IBD for GO:0004714 at the receptor tyrosine kinase ancestral nodes
    would back the IEA-only cases. The is_a also hides the kinase on genuine
    kinases: a gene page lists the receptor term, and the kinase is visible only to
    a reader who knows the ontology. Curators already compensate: 29 of the 35
    genuine human receptor kinases on these terms carry a separate curator-made
    kinase row (usually GO:0004713), and the other 6, all Eph receptors, show kinase
    activity only by IEA. Reparenting matches the ontology to this dual-annotation
    practice. The alternative, keeping the is_a and adding the
    catalysis clause to every definition, makes the kinase visible but forces the
    non-kinase rows off these terms and leaves co-receptors with no ligand-specific
    term. A third option, obsoleting the ligand-named terms in favour of the kinase
    class plus has_input, follows the GO:0030369 ICAM-3 receptor activity precedent
    but needs the largest migration.
  supported_by:
  - reference_id: PMID:12813049
    supporting_text: lacked the intracellular protein tyrosine kinase domain required
      for signal transduction
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
  affected_annotations:
  - genes/human/FGFRL1/FGFRL1-ai-review.yaml
  - genes/human/TGFBR3/TGFBR3-ai-review.yaml
  - genes/human/EFEMP1/EFEMP1-ai-review.yaml
  - genes/human/EFNA4/EFNA4-ai-review.yaml
  - genes/human/INSR/INSR-ai-review.yaml
  - genes/mouse/Insr/Insr-ai-review.yaml
  - genes/human/IGF1R/IGF1R-ai-review.yaml
  - genes/DROME/InR/InR-ai-review.yaml
  - interpro/panther/PTHR24416/PTHR24416-review.yaml
  see_also:
  - https://claude.ai/artifact/Nh53LRfuCneZN9LyEVYKbB
- change_type: REMOVE_MAPPING
  ontology: GO
  about_node:
    id: GO:0005021
    label: vascular endothelial growth factor receptor activity
  old_value: InterPro:IPR014648
  justification: >-
    InterPro2GO maps IPR014648 Neuropilin family to GO:0005021, which is is_a
    GO:0004714, so every neuropilin carrying the signature receives an IEA asserting
    receptor tyrosine kinase activity. Neuropilins have a short cytoplasmic tail with
    no kinase domain and act as co-receptors for the VEGF receptor kinases. This
    removal is needed only while GO:0005021 stays under GO:0004714; if the complex
    change above is adopted, the mapping becomes correct and should stay.
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
---

# Ligand-Named Receptor Terms That Inherit Kinase Activity

**Bottom line.** GO has two kinds of receptor term under the transmembrane receptor
kinase classes. The class terms (GO:0004714 *transmembrane receptor protein tyrosine
kinase activity*, GO:0004675 *... serine/threonine kinase activity*) define the
activity by its catalysis. The ligand-named terms beneath them (GO:0005009 *insulin
receptor activity*, GO:0005007 *fibroblast growth factor receptor activity*,
GO:0005021 *vascular endothelial growth factor receptor activity*, GO:0005024
*transforming growth factor beta receptor activity* and about 20 more) are defined by
the ligand alone: "combining with an X receptor ligand and transmitting the signal
across the plasma membrane". Their kinase content comes only from the `is_a` link,
which a curator reading the definition does not see. Curators have therefore
annotated non-kinase co-receptors, decoys and pseudokinases to them, correctly by the
definition and wrongly by the closure: FGFRL1 to FGF receptor activity, the
neuropilins to VEGF receptor activity, betaglycan and endoglin to TGF-beta receptor
activity. One child term, GO:0070123 *TGF-beta receptor activity, type III*,
contradicts its own parent: it describes a receptor that facilitates ligand binding,
and sits under a term defined by kinase catalysis.

The `is_a` links are not recent; they are in the oldest GO release we could read
(2004). What changed recently is how visible the kinase is. In 2022 the definitions
were rewritten to name only the ligand, and in 2024 the terms were given EC
broadMatch mappings (EC:2.7.10.1, EC:2.7.11.30) in the GO-EC alignment of catalytic
activity terms, including the non-catalytic type III term. We found no earlier
tracker discussion of the non-kinase members. Details are in
[the ontology history](RECEPTOR_KINASE_INHERITANCE/ONTOLOGY_HISTORY.md) and
[the affected annotations](RECEPTOR_KINASE_INHERITANCE/AFFECTED_ANNOTATIONS.md).

## How it came up

While reviewing the insulin receptor family (INSR, IGF1R, INSRR, mouse Insr,
*Drosophila* InR), the core function picked for INSR was GO:0005009 *insulin receptor
activity*. That term is more specific than GO:0004714 because it is `is_a` GO:0004714:
it already entails a transmembrane receptor tyrosine kinase. That is right for INSR,
and it means the separate kinase core function was redundant and was dropped. It also
means anything else annotated to GO:0005009 is asserted to be a tyrosine kinase. The
same holds across the branch.

## The three receptor branches

| Branch | Class term | Ligand-named children | Catalysis in the children's definitions |
|---|---|---|---|
| Tyrosine kinase | GO:0004714 | ephrin (and GPI-linked, transmembrane), EGF, FGF, HGF, insulin, IGF, M-CSF, PDGF (alpha, beta), SCF, VEGF, PlGF, BDNF, boss, collagen | SCF, M-CSF, boss and collagen |
| Serine/threonine kinase | GO:0004675 | TGF-beta (type I, II, III), activin (type I, II), BMP | TGF-beta only; type III says the opposite |
| Histidine kinase | GO:0009784 | cytokinin, ethylene and osmosensor receptors (plants, fungi, bacteria) | not examined here |

Most of these terms were gene-product names before they were activities. The 2002
definitions of GO:0005009 and GO:0005020 described a "type I membrane protein with
tyrosine kinase activity" and a "type III transmembrane receptor kinase". The 2003
rewrite to "combining with X" removed the kinase from the text, and the `is_a` link
kept it.

## Who is affected

A scan of QuickGO annotations to the tyrosine-kinase branch in seven model organisms
(human, mouse, rat, zebrafish, fly, worm, chicken; 3,509 annotations), cross-checked
against UniProt domain content, found 321 annotated proteins with no protein kinase
domain. Most are TrEMBL fragments and isoforms carrying IEA rows. The ones that
matter are curated or experimental:

- **Co-receptors and decoys with no kinase domain.** FGFRL1 (IDA, human and mouse),
  NRP1 and NRP2 (TAS, NAS, ISS, mouse IMP, zebrafish IDA, IBA, and InterPro2GO IEA),
  PDGFRL (TAS, IEA), TGFBR3, TGFBR3L and endoglin (IDA, IMP, IBA, NAS on GO:0005024 and
  GO:0070123), rat IGF2R (TAS on IGF receptor activity).
- **Pseudokinase receptors.** EPHB6 (TAS, IBA) and EPHA10 (IBA) on ephrin receptor
  activity. ROR1 and RYK already carry `NOT` rows for GO:0004714.
- **Proteins that are not receptors.** Ephrins (EFNA3, EFNA4, EFNB3) annotated to
  ephrin receptor activity, neuregulin 2, EFEMP1, CRIM1, LTBP1 and LTBP4, and the mouse
  major urinary proteins. These are annotation problems independent of the ontology
  question, listed separately on the affected-annotations page as leads to check.

Six reviews in this repository already meet the problem and handled it row by row.
FGFRL1, EFEMP1 and EFNA4 MODIFY their receptor rows away from the ligand-named term.
TGFBR3 MODIFIES GO:0005024 for exactly this reason but ACCEPTs GO:0070123, which
inherits the same kinase. ROR1 keeps its `NOT` row.

## The converse: correct kinases look unannotated

The overloaded `is_a` also hides the kinase on the genes that are kinases. INSR's
curated rows say *insulin receptor activity* and, separately, the generic *protein
tyrosine kinase activity* (EXP, IDA, IMP); GO:0004714, the term that joins the two, is
there only as an IEA. Choosing *insulin receptor activity* as INSR's core function made
a kinase core function redundant, and the review then read as though the kinase had
been left out. Across the 35 genuine human receptor kinases annotated to these terms,
16 have GO:0004714 by manual evidence, 13 have another kinase term (GO:0004713,
GO:0004672) by manual evidence, and 6 (EPHA3, EPHA5, EPHA6, EPHA8, EPHB1, EPHB3) have a
kinase term only by IEA.

PAN-GO shows the split most plainly, because it is built from IBA annotations alone.
PAINT gives each of these receptors one molecular-function term by IBA, never both: 26
of the 35 receive only the ligand-named receptor term (INSR, IGF1R, INSRR, FGFR1-4,
FLT1, FLT4, KDR, PDGFRA, PDGFRB, MET, CSF1R, DDR1, DDR2, NTRK2 and nine Eph receptors)
and 9 receive only GO:0004714 (EGFR, ERBB4, KIT, FLT3, MST1R, NTRK1, EPHA1, EPHA2,
EPHB4). A PAN-GO reader sees INSR as a receptor with no kinase activity and EGFR as a
kinase with no ligand (QuickGO IBA rows, 2026-12-07).

Curators already annotate the receptor and the kinase
separately; reparenting would make the ontology agree with that practice, and makes
the argument for dual annotation rather than an overloaded `is_a`.

## Proposed changes

Recorded structurally in the frontmatter, all `SELF_PROPOSED` and not yet filed:

1. **Move GO:0070123 under GO:0015026 coreceptor activity** (with `has_part`
   GO:0050431 *transforming growth factor beta binding*). The term contradicts its
   parent's definition, and the contradiction is younger than the term.
2. **Remove EC:2.7.11.30 from GO:0070123.** A kinase EC class on a term for a protein
   with no kinase domain is wrong under either parent.
3. **Decouple the ligand-named terms from the kinase classes** (complex change). Two
   options: move them under a non-catalytic receptor class and annotate the kinase
   separately, or keep the `is_a` and put the catalysis back into every definition.
   The first keeps ligand-specific terms available to co-receptors; the second makes
   the kinase visible but leaves co-receptors with nothing ligand-specific. The first
   is our recommendation.
4. **Remove the InterPro2GO mapping of IPR014648 Neuropilin family to GO:0005021**,
   but only if item 3 is not adopted.

## Plan

- [ ] Search the go-ontology tracker for earlier tickets on any of these terms (our
  search reached only the term-tracker items on the terms themselves and web search;
  see the history page).
- [ ] Draft a ticket for items 1 and 2, which are narrow and self-contained.
- [ ] Draft a discussion ticket for item 3 with the inventory, framed as a choice
  between the two options.
- [ ] Revisit the TGFBR3 review once item 1 is decided: its ACCEPT of GO:0070123 is
  inconsistent with its MODIFY of GO:0005024 under the current ontology.
- [ ] Review the not-yet-reviewed co-receptors (NRP1, NRP2, PDGFRL, ENG, EPHB6,
  EPHA10), recording each receptor row with the reasoning above.
- [ ] Extend the scan to the serine/threonine and histidine kinase branches with the
  same scripts.
- [ ] Consider a validator that warns when a review keeps a term whose closure
  includes a kinase class on a protein UniProt records as lacking a kinase domain,
  modelled on `ec_class_consistency.py`.

## Reproducing the scan

Scripts are in [`RECEPTOR_KINASE_INHERITANCE/scripts/`](RECEPTOR_KINASE_INHERITANCE/scripts/)
and the term lists they read are in `RECEPTOR_KINASE_INHERITANCE/data/`. They call the
public QuickGO and UniProt REST APIs; outputs are written to the working directory and
are not committed. Run them from `projects/RECEPTOR_KINASE_INHERITANCE/`.

```bash
python scripts/fetch_annotations.py data/rtk_terms.txt annotations.json
```

```bash
python scripts/fetch_uniprot.py annotations.json uniprot.json
```

```bash
python scripts/flag_non_kinases.py annotations.json uniprot.json data/rtk_terms.txt > flagged.txt
```

```bash
python scripts/term_history.py data/rtk_terms.txt data/stk_terms.txt > history.txt
```

The second flag category in the output ("kinase domain but described inactive") is a
regular-expression match on UniProt FUNCTION and CAUTION text and is noisy: it catches
active kinases whose text mentions an inactive state. Read it by hand.
