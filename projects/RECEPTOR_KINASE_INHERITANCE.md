---
title: "Ligand-Named Receptor Terms That Inherit Kinase Activity"
description: >-
  GO's ligand-named receptor terms (insulin, FGF, VEGF, TGF-beta receptor activity
  and others) are is_a the transmembrane receptor kinase classes, so annotating a
  non-kinase co-receptor or decoy to them silently asserts kinase activity.
maturity: SCOPING
index_group: CROSS_CUTTING
species: [human, mouse, rat, DANRE, DROME, HORSE, EQUAS]
genes: [TGFBR3, FGFRL1, EFEMP1, EFNA4, ROR1, ROR2, ENG, EGFR, EPHB4, DDR1, DDR2, FLT4, AMHR2]
autolink_exclude: [FGF, VEGF, PDGF, EGF, HGF, SCF, BMP, TGF]
last_reviewed: '2026-12-08'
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
    contradiction is as old as the term. GO:0005024 was already is_a GO:0004675 in the
    earliest archived GO release (2004-03-01), GO:0004675 has been defined as
    catalysis of the kinase reaction since 2007-10-25, and GO:0070123 was created under
    GO:0005024 on 2008-11-22, so it has inherited serine/threonine kinase catalysis
    through its grandparent since its creation. What changed on 2012-02-05 is that the
    catalysis clause was added to GO:0005024's own definition, the text a curator reads
    when using the child. Betaglycan binds TGF-beta through its N-terminal
    endoglin-related region and presents it to the type II receptor kinase, and its
    cytoplasmic domain is not needed for that presentation (PMID:8106553).
    GO:0015026 coreceptor activity ("in cooperation with a nearby primary receptor")
    matches the type III definition and has no catalytic ancestor.
    Curators already treat betaglycan as a coreceptor: human TGFBR3 carries GO:0015026
    by IDA from PMID:10746731 (BHF-UCL, 2008-08-20), the same paper and group behind
    its GO:0070123 IDA row (2009-01-15), so after the move the two annotations agree.
    The TGF-beta ligand and pathway are kept by the two EDGE_CREATION entries that
    follow. State checked on 2026-12-07 against GO releases/2026-07-26, the release
    the go.obo PURL served on that date.
  supported_by:
  - reference_id: PMID:10746731
    supporting_text: betaglycan, can function as an inhibin co-receptor with ActRII
  - reference_id: PMID:8106553
    supporting_text: Betaglycan, also known as the TGF-beta type III receptor, is a
      membrane-anchored proteoglycan that presents TGF-beta to the type II signaling
      receptor, a transmembrane serine/threonine kinase.
  - reference_id: PMID:8106553
    supporting_text: The remainder of the extracellular domain and the cytoplasmic
      domain are not required for presentation of TGF-beta to receptor II
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
  affected_annotations:
  - genes/human/TGFBR3/TGFBR3-ai-review.yaml
  - genes/HORSE/TGFBR3/TGFBR3-ai-review.yaml
  - genes/EQUAS/TGFBR3/TGFBR3-ai-review.yaml
  see_also:
  - https://github.com/ai4curation/ai-gene-review/blob/main/projects/RECEPTOR_KINASE_INHERITANCE/PROPOSAL.md
- change_type: EDGE_CREATION
  ontology: GO
  about_node:
    id: GO:0070123
    label: transforming growth factor beta receptor activity, type III
  subject:
    id: GO:0050431
    label: transforming growth factor beta binding
  predicate: BFO:0000051
  change_dsl: create edge GO:0070123 BFO:0000051 GO:0050431
  justification: >-
    Companion to the move of GO:0070123 under GO:0015026 coreceptor activity. The
    ligand is what distinguishes the type III receptor from other coreceptors, and
    leaving GO:0005024 would otherwise leave it only in the text definition. Other
    ligand-named receptor terms carry their ligand the same way (GO:0005007 has_part
    GO:0017134 fibroblast growth factor binding). GO:0005024 itself has no has_part
    edge in releases/2026-07-26, so this adds a relation rather than restoring one.
    Betaglycan binds TGF-beta directly, through the N-terminal endoglin-related region
    of its extracellular domain (PMID:8106553).
  supported_by:
  - reference_id: PMID:8106553
    supporting_text: TGF-beta binds to the NH2-terminal endoglin-related region of
      betaglycan
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
  affected_annotations:
  - genes/human/TGFBR3/TGFBR3-ai-review.yaml
  - genes/HORSE/TGFBR3/TGFBR3-ai-review.yaml
  - genes/EQUAS/TGFBR3/TGFBR3-ai-review.yaml
- change_type: EDGE_CREATION
  ontology: GO
  about_node:
    id: GO:0070123
    label: transforming growth factor beta receptor activity, type III
  subject:
    id: GO:0007179
    label: transforming growth factor beta receptor signaling pathway
  predicate: BFO:0000050
  change_dsl: create edge GO:0070123 BFO:0000050 GO:0007179
  justification: >-
    Companion to the move of GO:0070123 under GO:0015026 coreceptor activity, so that
    the type III receptor activity stays linked to the TGF-beta pathway it presents
    ligand to. Ligand-named receptor terms record their pathway this way (GO:0005007
    part_of GO:0008543 fibroblast growth factor receptor signaling pathway).
    GO:0070123 has no part_of edge in releases/2026-07-26.
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
  affected_annotations:
  - genes/human/TGFBR3/TGFBR3-ai-review.yaml
  - genes/HORSE/TGFBR3/TGFBR3-ai-review.yaml
  - genes/EQUAS/TGFBR3/TGFBR3-ai-review.yaml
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
    broadMatch still tells EC consumers the term is a kind of that reaction. The
    mapping is present in GO releases/2026-07-26, the release the go.obo PURL served
    when this was checked on 2026-12-07.
  origin: SELF_PROPOSED
  confidence: CONFIRMED
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
  affected_annotations:
  - genes/human/TGFBR3/TGFBR3-ai-review.yaml
  - genes/HORSE/TGFBR3/TGFBR3-ai-review.yaml
  - genes/EQUAS/TGFBR3/TGFBR3-ai-review.yaml
- change_type: COMPLEX_CHANGE
  ontology: GO
  about_node:
    id: GO:0004714
    label: transmembrane receptor protein tyrosine kinase activity
  justification: >-
    Twenty-six ligand-named receptor activity terms are asserted is_a a transmembrane
    receptor kinase class, directly or through another ligand-named term. Under
    GO:0004714: GO:0005003, GO:0005004, GO:0005005 (ephrin), GO:0005006 (EGF),
    GO:0005007 (FGF), GO:0005008 (HGF), GO:0005009 (insulin), GO:0005010 (IGF),
    GO:0005011 (M-CSF), GO:0005017, GO:0005018, GO:0005019 (PDGF), GO:0005020 (SCF),
    GO:0005021 (VEGF), GO:0008288 (boss), GO:0036332 (PlGF), GO:0038062 (collagen),
    GO:0060175 (BDNF). Under GO:0004675: GO:0005024, GO:0005025, GO:0005026,
    GO:0070123 (TGF-beta), GO:0016361, GO:0016362, GO:0017002 (activin), GO:0098821
    (BMP). Since go-ontology 23056 (2022) most of their definitions say only
    "combining with an X receptor ligand and transmitting the signal across the
    plasma membrane"; only five carry a catalysis clause (SCF, M-CSF, boss, collagen
    and TGF-beta receptor activity). The kinase content therefore arrives by
    inheritance alone, and a curator who reads the definition cannot see it. Curators
    have annotated non-kinase co-receptors, decoys and pseudokinases to these terms
    on the strength of the ligand the definition names: FGFRL1 (IDA, PMID:12813049)
    to FGF receptor activity, neuropilins (TAS, NAS, IMP, zebrafish IDA, and the InterPro2GO mapping
    of IPR014648 Neuropilin family) to VEGF receptor activity, PDGFRL to PDGF
    receptor beta activity, TGFBR3, TGFBR3L and endoglin to TGF-beta receptor
    activity, and EPHB6 and EPHA10 to ephrin receptor activity. The last two are a
    formal contradiction, not a judgement call: EPHB6 has NOT enables GO:0004672
    protein kinase activity (IDA PMID:9207182; IDA and IKR PMID:34431498) and EPHA10
    has NOT enables GO:0004672 (IKR PMID:34431498), while both are positively
    annotated to GO:0005005, which is_a GO:0005003 is_a GO:0004714 is_a GO:0004672.
    Mouse, rat and chimpanzee EPHB6 and mouse EPHA10 carry the same pair. Each
    co-receptor row also asserts EC:2.7.10.1 or EC:2.7.11.30 through the closure,
    which the 2024 EC broadMatch mappings on 23 of these terms now make explicit.
    Proposed fix (option A): move the ligand-named terms under a non-catalytic
    receptor class, either GO:0004888 transmembrane signaling receptor activity
    directly or a new grouping "ligand-named transmembrane receptor activity",
    keeping their has_part ligand binding and part_of pathway links, and drop the EC
    broadMatch xrefs from them. Kinase receptors then carry GO:0004714 or GO:0004675
    as a separate annotation. Precondition: reparenting removes the inherited kinase
    from every protein whose only kinase claim is the ligand-named term. In PAN-GO,
    built from IBA alone, that is 26 of the 35 active human receptor kinases on these
    terms; the other 9 receive GO:0004714 by IBA, all from the IBD at PTN001230349.
    FGFR1 sits below that node too (it receives plasma membrane by IBA from it) but
    receives no GO:0004714 IBA, which suggests the IBA release omits a term entailed
    by a more specific IBA term on the same protein. If so, the GO:0004714 IBA would
    reach the 26 once the is_a is removed; that must be confirmed with PAINT, and
    where it does not hold a GO:0004714 IBD is needed at each node carrying a
    ligand-named IBD (PTN000699977, PTN000699279, PTN000699611, PTN002814441,
    PTN002814453, PTN008404994, PTN002814370, PTN002814407, PTN002814394,
    PTN002814558, PTN002400507, PTN002814914 for the human proteins). The
    serine/threonine branch needs the same check. Outside PAINT nothing correct is
    lost. Counting each of the 37 human Swiss-Prot proteins with a kinase domain on
    these terms once, by the best evidence on its direct GO:0004714 row: 13
    experimental or other curated, 3 IBA (EPHA1, EPHA2, MST1R), 19 IEA only (INSR
    among them), and none for the pseudokinases EPHA10 and EPHB6. Counting any
    generic kinase term instead (GO:0004714, GO:0004713, GO:0004672, GO:0016301,
    GO:0019199), 26 of the 35
    active kinases have one by experimental or curated evidence, 3 by IBA and 6 by
    IEA only (EPHA3, EPHA5, EPHA6, EPHA8, EPHB1, EPHB3). The is_a also hides the
    kinase on genuine kinases: a gene page lists the receptor term, and the kinase is
    visible only to a reader who knows the ontology. Reparenting matches the ontology
    to the dual annotation curators already make. Option A fixes the pseudokinase
    rows exactly: EPHB6 and EPHA10 bind ephrins and transduce but do not catalyse, so
    their ephrin receptor rows can stay and no longer contradict their NOT rows. It
    does not make a ligand-named term right for decoys, co-receptors and secreted
    proteins (FGFRL1, NRP1, NRP2, PDGFRL, TGFBR3), because a reparented term still
    says, in its definition text, that the protein transmits the signal across the
    plasma membrane. Under any option the rule is a ligand-named
    receptor term for proteins that transduce the signal, GO:0015026 coreceptor
    activity plus a ligand-binding term for proteins that present the ligand to a
    receptor, and a ligand-binding term alone for decoys. The alternative (option B),
    keeping the is_a and adding the catalysis clause to every definition, makes the
    kinase visible but forces the pseudokinase rows off these terms as well. A third
    option, obsoleting the ligand-named terms
    in favour of the kinase class plus has_input, needs the largest migration; the
    nearest precedent, GO:0030369 ICAM-3 receptor activity, was obsoleted with
    replaced_by GO:0004888 because no gene product was known to have it. State
    checked on 2026-12-07 against GO releases/2026-07-26.
  supported_by:
  - reference_id: PMID:12813049
    supporting_text: lacked the intracellular protein tyrosine kinase domain required
      for signal transduction
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-12-07'
  affected_annotations:
  - genes/DANRE/kita/kita-ai-review.yaml
  - genes/DROME/Ddr/Ddr-ai-review.yaml
  - genes/DROME/Egfr/Egfr-ai-review.yaml
  - genes/DROME/InR/InR-ai-review.yaml
  - genes/DROME/babo/babo-ai-review.yaml
  - genes/DROME/btl/btl-ai-review.yaml
  - genes/DROME/put/put-ai-review.yaml
  - genes/EQUAS/TGFBR3/TGFBR3-ai-review.yaml
  - genes/HORSE/TGFBR3/TGFBR3-ai-review.yaml
  - genes/human/ACVR1/ACVR1-ai-review.yaml
  - genes/human/ACVR1B/ACVR1B-ai-review.yaml
  - genes/human/ACVR1C/ACVR1C-ai-review.yaml
  - genes/human/ACVR2A/ACVR2A-ai-review.yaml
  - genes/human/ACVR2B/ACVR2B-ai-review.yaml
  - genes/human/ACVRL1/ACVRL1-ai-review.yaml
  - genes/human/AMHR2/AMHR2-ai-review.yaml
  - genes/human/BMPR1A/BMPR1A-ai-review.yaml
  - genes/human/BMPR1B/BMPR1B-ai-review.yaml
  - genes/human/BMPR2/BMPR2-ai-review.yaml
  - genes/human/CSF1R/CSF1R-ai-review.yaml
  - genes/human/DDR1/DDR1-ai-review.yaml
  - genes/human/DDR2/DDR2-ai-review.yaml
  - genes/human/EFEMP1/EFEMP1-ai-review.yaml
  - genes/human/EFNA4/EFNA4-ai-review.yaml
  - genes/human/EGFR/EGFR-ai-review.yaml
  - genes/human/EPHA1/EPHA1-ai-review.yaml
  - genes/human/EPHB4/EPHB4-ai-review.yaml
  - genes/human/FGFR1/FGFR1-ai-review.yaml
  - genes/human/FGFR2/FGFR2-ai-review.yaml
  - genes/human/FGFR3/FGFR3-ai-review.yaml
  - genes/human/FGFR4/FGFR4-ai-review.yaml
  - genes/human/FGFRL1/FGFRL1-ai-review.yaml
  - genes/human/FLT1/FLT1-ai-review.yaml
  - genes/human/FLT4/FLT4-ai-review.yaml
  - genes/human/IGF1R/IGF1R-ai-review.yaml
  - genes/human/INSR/INSR-ai-review.yaml
  - genes/human/KIT/KIT-ai-review.yaml
  - genes/human/NTRK2/NTRK2-ai-review.yaml
  - genes/human/TGFBR1/TGFBR1-ai-review.yaml
  - genes/human/TGFBR2/TGFBR2-ai-review.yaml
  - genes/human/TGFBR3/TGFBR3-ai-review.yaml
  - genes/mouse/Egfr/Egfr-ai-review.yaml
  - genes/mouse/Insr/Insr-ai-review.yaml
  - genes/rat/Egfr/Egfr-ai-review.yaml
  - genes/rat/Kdr/Kdr-ai-review.yaml
  - genes/worm/daf-2/daf-2-ai-review.yaml
  - genes/worm/daf-4/daf-4-ai-review.yaml
  - genes/worm/let-23/let-23-ai-review.yaml
  - genes/worm/sma-6/sma-6-ai-review.yaml
  - genes/worm/vab-1/vab-1-ai-review.yaml
  - interpro/panther/PTHR24416/PTHR24416-review.yaml
  see_also:
  - https://github.com/ai4curation/ai-gene-review/blob/main/projects/RECEPTOR_KINASE_INHERITANCE/PROPOSAL.md
  - https://claude.ai/artifact/Nh53LRfuCneZN9LyEVYKbB
- change_type: REMOVE_MAPPING
  ontology: GO
  about_node:
    id: GO:0005021
    label: vascular endothelial growth factor receptor activity
  old_value: InterPro:IPR014648
  justification: >-
    InterPro2GO maps IPR014648 Neuropilin family to GO:0005021 vascular endothelial
    growth factor receptor activity, so every neuropilin carrying the signature
    receives an IEA for it. While GO:0005021 is_a GO:0004714, that IEA asserts receptor
    tyrosine kinase activity, and neuropilins have a short cytoplasmic tail with no
    kinase domain; they bind VEGF and act as co-receptors that present it to the VEGF
    receptor kinases. Reparenting GO:0005021 (option A of the complex change above,
    proposal 3 on the project page) would remove that kinase claim, the most serious
    error, but not the rest of what the mapping asserts: GO:0005021 would still be
    defined as combining with a VEGF receptor ligand and transmitting the signal
    across the plasma membrane, so every neuropilin would still be annotated as a
    transducer of the VEGF signal. That neuropilins transduce a VEGF signal through
    their own short cytoplasmic tail is not established by the evidence we could
    cite, and a family-wide mapping should not assert it. The mapping should be
    removed or repointed under every outcome of proposal 3, to GO:0015026 coreceptor
    activity and/or GO:0038085 vascular endothelial growth factor binding. Removal is
    the minimum request; repointing is the preferred form. Not yet filed with
    InterPro.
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
*transforming growth factor beta receptor activity* and 22 more, 26 in all) are mostly
defined by the ligand alone: "combining with an X receptor ligand and transmitting the signal
across the plasma membrane". Their kinase content comes only from the `is_a` link,
which a curator reading the definition does not see. Curators have therefore
annotated non-kinase co-receptors, decoys and pseudokinases to them, matching the
ligand the definition names and, through the closure, asserting a kinase: FGFRL1 to
FGF receptor activity, the
neuropilins to VEGF receptor activity, betaglycan and endoglin to TGF-beta receptor
activity. One child term, GO:0070123 *TGF-beta receptor activity, type III*,
contradicts its own parent: it describes a receptor that facilitates ligand binding,
and sits under a term defined by kinase catalysis. For two pseudokinases the problem is
a formal contradiction in the annotation set: EPHB6 and EPHA10 carry curated `NOT`
rows for *protein kinase activity* beside positive *ephrin receptor activity* rows
whose closure entails it.

The `is_a` links are not recent; they are in the oldest GO release we could read
(2004). What changed recently is how visible the kinase is. In 2022 the definitions
were rewritten to name only the ligand, and in 2024 the terms were given EC
broadMatch mappings (EC:2.7.10.1, EC:2.7.11.30) in the GO-EC alignment of catalytic
activity terms, including the non-catalytic type III term. We found no earlier
tracker discussion of the non-kinase members. Details are in
[the ontology history](RECEPTOR_KINASE_INHERITANCE/ONTOLOGY_HISTORY.md),
[the affected annotations](RECEPTOR_KINASE_INHERITANCE/AFFECTED_ANNOTATIONS.md) and
[the proposed OBO changes](RECEPTOR_KINASE_INHERITANCE/PROPOSAL.md), which are also
mirrored on the companion page for the GO ontology group linked above. The ontology
state was checked on 2026-12-07 against GO `releases/2026-07-26`, which the `go.obo`
PURL still served on that date.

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
| Histidine kinase | GO:0009784 | GO:0009885 cytokinin receptor; other members not listed | not examined here |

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
- **Pseudokinase receptors.** EPHB6 (TAS, IBA) and EPHA10 (IBA; IDA on isoform 2) on
  ephrin receptor activity. Both also carry curated `NOT` rows for GO:0004672
  *protein kinase activity*: EPHB6 by IDA (PMID:9207182) and by IDA and IKR
  (PMID:34431498), EPHA10 by IKR (PMID:34431498), with copies on mouse, rat and
  chimpanzee EPHB6 and mouse EPHA10. GO:0005005 is `is_a` GO:0005003, which is `is_a`
  GO:0004714, which is under GO:0004672, so each positive ephrin receptor row entails
  exactly what the `NOT` row denies. This is the one part of the problem that is a
  logical inconsistency rather than a judgement. ROR1 and RYK carry `NOT` rows for
  GO:0004714 itself.
- **Proteins that are not receptors.** Ephrins (EFNA3, EFNA4, EFNB3) annotated to
  ephrin receptor activity, neuregulin 2, EFEMP1, CRIM1, LTBP1 and LTBP4, and the mouse
  major urinary proteins. These are annotation problems independent of the ontology
  question, listed separately on the affected-annotations page as leads to check.

57 gene reviews in this repository use these terms: 52 on `main` and 5 in the open
insulin receptor family PR (INSR, IGF1R, INSRR, mouse Insr, *Drosophila* InR). The
[affected annotations page](RECEPTOR_KINASE_INHERITANCE/AFFECTED_ANNOTATIONS.md#reviews-in-this-repository-that-use-these-terms)
sorts them. In short:

- 7 are about proteins that are not active kinases. FGFRL1, EFEMP1 and EFNA4 MODIFY
  their receptor rows away from the ligand-named term, and the fly Ddr review (a
  predicted pseudokinase) MODIFYs GO:0038062 to GO:0004888. The human, horse and donkey
  TGFBR3 reviews MODIFY GO:0005024 for exactly this reason but keep GO:0070123, which
  inherits the same kinase, as a core function, beside GO:0015026 *coreceptor
  activity*.
- 43 are about active kinases and keep a ligand-named term, usually as a core function.
  In 9 of them it is the review's only kinase assertion, and all 9 rely on the `is_a`
  to carry it: 8 MODIFYed generic kinase rows (GO:0004714, GO:0004713, GO:0004672,
  GO:0004675) into the ligand-named term, and FLT4 marked its six generic kinase rows
  TOO_GENERAL on the grounds that GO:0005021 entails them. AMHR2 already shows
  the alternative: its review MODIFYs its TGF-beta receptor rows to GO:1990272
  *anti-Mullerian hormone receptor activity* plus GO:0004675, a receptor term and a
  kinase term side by side.
- 5 REMOVE a ligand-named row on other grounds (wrong ligand, or a lipocalin
  annotated as insulin receptor), and 2 only mention a term.

## The converse: correct kinases look unannotated

The overloaded `is_a` also hides the kinase on the genes that are kinases. INSR's
curated rows say *insulin receptor activity* and, separately, the generic *protein
tyrosine kinase activity* (EXP, IDA, IMP); GO:0004714, the term that joins the two, is
there only as an IEA. Choosing *insulin receptor activity* as INSR's core function made
a kinase core function redundant, and the review then read as though the kinase had
been left out.

The 35 active human receptor kinases annotated to these terms, each counted once by the
best evidence behind its generic kinase rows (GO:0004714, GO:0004713, GO:0004672,
GO:0016301, GO:0019199, the set `scripts/kinase_evidence.py` queries; experimental,
then other curated, then IBA, then IEA):

| Best evidence for a generic kinase term | Proteins |
|---|---|
| GO:0004714 itself, experimental or other curated | 13 |
| another kinase term (GO:0004713, GO:0004672, GO:0016301, GO:0019199) experimental or curated; GO:0004714 only by IEA | 13 |
| GO:0004714 by IBA, nothing better (EPHA1, EPHA2, MST1R) | 3 |
| IEA only (EPHA3, EPHA5, EPHA6, EPHA8, EPHB1, EPHB3) | 6 |

So 19 of the 35 have GO:0004714 itself only by IEA, and all 35 have it by IEA at least.
These are buckets, not row counts: a protein with an IBA row and a curated row is
counted once, under curated, so the number of proteins with a GO:0004714 IBA row (9,
below) is larger than the IBA bucket (3).

PAN-GO shows the split most plainly, because it is built from IBA annotations alone.
PAINT gives each of these receptors one molecular-function term by IBA, never both: 26
of the 35 receive only the ligand-named receptor term (INSR, IGF1R, INSRR, FGFR1-4,
FLT1, FLT4, KDR, PDGFRA, PDGFRB, MET, CSF1R, DDR1, DDR2, NTRK2 and nine Eph receptors)
and 9 receive only GO:0004714 (EGFR, ERBB4, KIT, FLT3, MST1R, NTRK1, EPHA1, EPHA2,
EPHB4). A PAN-GO reader sees INSR as a receptor with no kinase activity and EGFR as a
kinase with no ligand (QuickGO IBA rows, 2026-12-07).

Part of this split is expected. In the INSR and FGFR direction the ligand-named term
entails GO:0004714, and an annotation set that shows only the most specific term on a
protein, as GAF files and the IBA release appear to do (see FGFR1 below), is behaving
correctly: nothing is missing from the closure. The real gap is the other direction:
EGFR, KIT and the other seven receive no ligand-named term by IBA at all. The point
about INSR is about what a reader sees: on a gene page the kinase is not shown, and
only a reader who knows the ontology can infer it.

Curators already annotate the receptor and the kinase separately; reparenting would
make the ontology agree with that practice, and makes the argument for dual annotation
rather than an overloaded `is_a`.

## What option A costs, and what it needs first

Reparenting the ligand-named terms (option A of item 3 below) removes the inherited
kinase from every protein whose only kinase claim is the ligand-named term. In PAN-GO
that is the 26 receptors above, INSR and the FGFRs among them; in this repository it is
the 9 reviews that keep no separate kinase term (fly babo, btl and put; human ACVR2A,
DDR1, DDR2, EPHB4 and FLT4; rat Kdr). Option A is therefore recommended with a
precondition, not on its own:

- **PAINT.** The 9 kinases that receive GO:0004714 by IBA all receive it from one IBD,
  at PTN001230349. FGFR1 sits below that node too: it receives *plasma membrane* and
  *signaling receptor complex* by IBA from PTN001230349, but not GO:0004714, and its
  only molecular-function IBA is GO:0005007 from the deeper node PTN000699279. That
  suggests the IBA release leaves out a term already entailed by a more specific IBA
  term on the same protein, in which case the GO:0004714 IBA would reach the 26 once
  the `is_a` is gone, with no new curation. This has to be confirmed with PAINT before
  the reparenting lands; where it does not hold, GO:0004714 IBDs are needed at the
  nodes that now carry the ligand-named IBDs (listed on the
  [proposal page](RECEPTOR_KINASE_INHERITANCE/PROPOSAL.md)). The serine/threonine
  branch needs the same check and has not been counted.
- **This repository.** The 9 reviews above need a kinase row restored. The 8 that
  MODIFYed kinase rows into a ligand-named term need those MODIFYs reversed or split
  into two replacement terms, and FLT4, which marked its six generic kinase rows
  (GO:0004714 IEA, IMP, TAS; GO:0004713 EXP, IEA; GO:0004672 IEA) TOO_GENERAL because
  GO:0005021 entails them, needs those rows kept with a reason that no longer rests on
  the closure. TOO_GENERAL justified by this closure will recur as more of these genes
  are reviewed.

Outside PAINT and these reviews nothing correct is lost: every active human receptor
kinase on these terms has a direct GO:0004714 row, by IEA at least, and the only
proteins left with no kinase claim are the pseudokinases EPHA10 and EPHB6.

## Proposed changes

Recorded structurally in the frontmatter, all `SELF_PROPOSED` and not yet filed:

1. **Move GO:0070123 under GO:0015026 coreceptor activity**, adding `has_part`
   GO:0050431 *transforming growth factor beta binding* and `part_of` GO:0007179
   *transforming growth factor beta receptor signaling pathway* (two `EDGE_CREATION`
   records beside the `NODE_MOVE`). The term has inherited serine/threonine kinase
   catalysis through its grandparent GO:0004675 since it was created in 2008, and since
   2012 its direct parent's own definition, the text a curator reads, has said so.
   Human TGFBR3 already carries GO:0015026 by IDA from the same paper and curators as
   its GO:0070123 IDA row.
2. **Remove EC:2.7.11.30 from GO:0070123.** A kinase EC class on a term for a protein
   with no kinase domain is wrong under either parent.
3. **Decouple the ligand-named terms from the kinase classes** (complex change). Two
   options: move them under a non-catalytic receptor class and annotate the kinase
   separately (A), or keep the `is_a` and put the catalysis back into every definition
   (B). A fixes the pseudokinase case exactly: EPHB6 and EPHA10 bind and transduce but
   do not catalyse, so their ephrin receptor rows can stay. B makes the kinase visible
   but forces those rows off as well. Neither makes a ligand-named term right for
   decoys, co-receptors and secreted proteins (FGFRL1, NRP1, NRP2, PDGFRL, TGFBR3),
   because under both the term still says the protein transmits the signal across the
   membrane: the rule is a ligand-named receptor term for proteins that transduce,
   GO:0015026 *coreceptor activity* plus a ligand-binding term for proteins that
   present the ligand, and a ligand-binding term alone for decoys. That is what item 1
   does for the type III term, and what this repository's reviews already did when they
   moved FGFRL1, EFEMP1 and EFNA4 to binding terms. A is our recommendation, with the
   PAINT precondition above. A third option, obsoleting
   the terms in favour of the kinase class plus `has_input`, is on the proposal page.
4. **Remove or repoint the InterPro2GO mapping of IPR014648 Neuropilin family to
   GO:0005021.** Option A of proposal 3 would remove the kinase claim this mapping makes,
   the most serious error, but GO:0005021 would still assert that every neuropilin
   transmits the VEGF signal across the membrane, which the evidence we could cite
   does not establish. The mapping should be removed or repointed under every outcome
   of proposal 3, to GO:0015026 *coreceptor activity* and/or GO:0038085 *vascular
   endothelial growth factor binding*; removal is the minimum request and repointing
   the preferred form. Not yet filed with InterPro.

## Plan

- [ ] Search the go-ontology tracker for earlier tickets on any of these terms (our
  search reached only the term-tracker items on the terms themselves and web search;
  see the history page).
- [ ] Draft a ticket for items 1 and 2, which are narrow and self-contained.
- [ ] Draft a discussion ticket for item 3 with the inventory, framed as a choice
  between the two options.
- [ ] Ask PAINT whether the PTN001230349 GO:0004714 IBD would reach the receptors
  below the ligand-named IBDs once the `is_a` is removed, and do the same check for
  GO:0004675 in the serine/threonine branch.
- [ ] Revisit the three TGFBR3 reviews (human, horse, donkey) once item 1 is decided.
  Their ACCEPT of GO:0070123 is inconsistent with their MODIFY of GO:0005024 under the
  current ontology, and after the move the MODIFY of GO:0005024 to GO:0070123 becomes a
  lateral correction rather than a refinement to a child term, so its reasons need
  rewording.
- [ ] If option A is adopted, restore a kinase row in the 9 reviews whose only kinase
  assertion is a ligand-named term (reversing the 8 MODIFYs, and re-reasoning FLT4's
  TOO_GENERAL kinase rows).
- [ ] Draft the InterPro request for item 4; it does not depend on item 3.
- [ ] Review the co-receptors that have no review yet (NRP1, NRP2, PDGFRL, EPHB6,
  EPHA10), recording each receptor row with the reasoning above. Human ENG is reviewed
  and has no GO:0005024 row; only mouse and zebrafish endoglin carry one.
- [ ] Add the four insulin receptor family paths in the complex change's
  `affected_annotations` to `main` with that PR; they are listed now so the inventory
  is complete when it merges.
- [ ] Extend the scan to the serine/threonine and histidine kinase branches with the
  same scripts.
- [ ] Consider a validator that warns when a review keeps a term whose closure
  includes a kinase class on a protein UniProt records as lacking a kinase domain,
  modelled on `ec_class_consistency.py`.

## Reproducing the scan

Scripts are in `RECEPTOR_KINASE_INHERITANCE/scripts/`
([on GitHub](https://github.com/ai4curation/ai-gene-review/tree/main/projects/RECEPTOR_KINASE_INHERITANCE/scripts))
and the term and protein lists they read are in `RECEPTOR_KINASE_INHERITANCE/data/`. They call the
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

The archived-release comparison sliced the stanzas of interest out of each release's
`go.obo` (or `go-basic.obo`) with `obo_slice.py`, which reads the OBO file on standard
input and takes a comma-separated list of ids:

```bash
curl -sL http://purl.obolibrary.org/obo/go.obo | python scripts/obo_slice.py GO:0005009,GO:0005024,GO:0070123 > current_stanzas.obo
```

The best-evidence buckets for the 37 human receptor kinases, and their IBA terms with
the PAINT nodes behind them, come from:

```bash
python scripts/kinase_evidence.py data/human_receptor_kinases.yaml data/ligand_named_terms.txt > kinase_evidence.tsv
```

The inventory of reviews in this repository that use the terms is run from the
repository root, since it reads `genes/`:

```bash
python projects/RECEPTOR_KINASE_INHERITANCE/scripts/scan_reviews.py projects/RECEPTOR_KINASE_INHERITANCE/data/ligand_named_terms.txt > reviews.tsv
```

The second flag category in the output ("kinase domain but described inactive") is a
regular-expression match on UniProt FUNCTION and CAUTION text and is noisy: it catches
active kinases whose text mentions an inactive state. Read it by hand.
