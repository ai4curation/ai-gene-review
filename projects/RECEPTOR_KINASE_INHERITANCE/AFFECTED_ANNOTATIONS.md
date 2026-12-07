---
title: "Receptor Kinase Inheritance — Affected Annotations"
species: [human, mouse, rat, DANRE, DROME]
---

# Affected annotations

Back to [the project page](../RECEPTOR_KINASE_INHERITANCE.md).

**Bottom line.** Of 3,509 annotations to the tyrosine-kinase receptor branch in seven
model organisms, 321 annotated proteins have no protein kinase domain in UniProt (34
Swiss-Prot, 287 TrEMBL). Most are IEA rows on fragments and isoforms. The curated and
experimental rows fall into three groups: real co-receptors and decoys that the
ontology mis-describes, pseudokinase receptors, and proteins that do not look like
receptors at all. Only the first two groups are about the ontology. The third is a set
of leads about individual annotations.

Scope of the scan: QuickGO annotations to GO:0004714 and its 18 descendants (exact
term, not closure), taxa 9606, 10090, 10116, 7955, 7227, 6239, 9031, fetched
2026-12-06; kinase domain judged by InterPro IPR000719, IPR001245 or IPR020635 on the
UniProt entry. The TGF-beta branch rows below come from a separate QuickGO query on
GO:0005024 and GO:0070123 for the same taxa. The serine/threonine branch has not been
scanned systematically and the histidine kinase branch not at all.

## Group 1: co-receptors and decoys with no kinase domain

These rows fit the textual definition of the ligand-named term and are wrong only
through its `is_a` parent.

| Protein | Term | Evidence (reference) | Note |
|---|---|---|---|
| FGFRL1 (human Q8N441, mouse Q91V87) | GO:0005007 FGF receptor activity | IDA (PMID:12813049); IBA; IEA ARBA; ISO copies in rat | decoy receptor; reviewed here, rows MODIFYed |
| fgfrl1a, fgfrl1b (zebrafish), FGFRL1 (chicken) | GO:0005007 | IBA | same PAINT node as above |
| NRP1 (human O14786) | GO:0005021 VEGF receptor activity | TAS (PMID:9288753); NAS (PMID:19909241); ISS; IBA; IEA InterPro2GO IPR014648 | VEGF co-receptor |
| Nrp1 (mouse P97333) | GO:0005021 | IMP (PMID:21658587); IBA | |
| nrp1a (zebrafish Q8QFX6 and TrEMBL isoforms) | GO:0005021 | IDA (PMID:12142468); IBA | |
| NRP2 (human O60462) | GO:0005021 | NAS (PMID:11112349, PMID:19909241); TAS (PMID:9331348); IEA InterPro2GO | |
| PDGFRL (human Q15198) | GO:0005019 PDGF beta-receptor activity; GO:0005017 | TAS (PMID:7898930); IEA | secreted PDGF receptor-like protein |
| TGFBR3 (human, mouse) | GO:0070123 type III; GO:0005024 | IDA (PMID:10746731, PMID:11157754, PMID:12958365, PMID:8106553, PMID:17295310, PMID:9659379); IMP (PMID:17823118); TAS (PMID:1657407); IBA; ISO; IEA | betaglycan; reviewed here |
| TGFBR3L (human, mouse) | GO:0005024 | IBA | |
| ENG (mouse Eng; zebrafish eng) | GO:0005024 | NAS (PMID:15539634); IBA | endoglin |
| Igf2r (rat G3V824) | GO:0005010 IGF receptor activity | TAS (PMID:12596253) | cation-independent mannose 6-phosphate receptor |

The IBA rows on TGFBR3, TGFBR3L and endoglin to GO:0005024 mean a PAINT node placed a
serine/threonine-kinase receptor term over the betaglycan and endoglin family. That
node is worth a family review of its own.

## Group 2: pseudokinase receptors

These have a kinase domain that has lost catalytic residues or activity.

| Protein | Term | Evidence | Note |
|---|---|---|---|
| EPHB6 (human O15197; mouse, rat) | GO:0005003, GO:0005005 ephrin receptor activity | TAS (PMID:10984508); IBA | kinase-dead Eph receptor |
| EPHA10 (human Q5JZY3; mouse) | GO:0005005 | IBA; ISO | |
| ROR1, RYK | GO:0004714 | `NOT` IBA | already handled by PAINT; ROR1's positive TAS row is REMOVEd in its review |

## Group 3: leads to check, not ontology problems

These proteins are annotated to a receptor term but are ligands, binding proteins or
otherwise not receptors by their UniProt records. Each needs the paper read before
anything is claimed about the row; none is asserted wrong here.

| Protein | Term | Evidence (reference) | Why it looks odd |
|---|---|---|---|
| EFNA3, EFNA4, EFNB3 (human) | GO:0005005 transmembrane-ephrin receptor activity | TAS (PMID:8660976, PMID:9126477) | ephrins are the ligands; EFNA4's review MODIFYs the row |
| Nrg2 (rat O35569; mouse ISO) | GO:0005006 EGF receptor activity | IDA (PMID:9348101) | neuregulin 2 is an ErbB ligand |
| EFEMP1 (human Q12805; rat, mouse ISS/ISO) | GO:0005006 | IDA (PMID:19804359) | secreted fibulin; reviewed here, row MODIFYed |
| CRIM1 (human Q9NZV1) | GO:0005010 IGF receptor activity | TAS (PMID:10642437) | IGFBP-like domain, no kinase |
| Mup1 (mouse P11588) and Mup2-6, Mup11, rat P02761 | GO:0005009 insulin receptor activity | IDA (PMID:19258313); ISS copies | lipocalins; the ISS rows propagate one IDA |
| LTBP1, LTBP4 (human) | GO:0005024 | NAS (PMID:8537398, PMID:9660815) | latent TGF-beta binding proteins |
| O35758 (rat, TrEMBL) | GO:0005007 | IPI (PMID:10766846) | unnamed entry; needs identifying |
| Fbxw7-as1 (mouse Q2QKR2) | GO:0005021 | IDA (PMID:16293765) | entry name suggests an antisense transcript; may be a gene-mapping issue |

## Reviews in this repository that touch these terms

| Review | Rows | Current handling |
|---|---|---|
| `genes/human/TGFBR3` | GO:0005024 (IBA, IDA, IEA); GO:0070123 (IDA x2, IEA) | GO:0005024 MODIFY, because of the kinase clause; GO:0070123 ACCEPT, although it inherits the same kinase |
| `genes/human/FGFRL1` | GO:0005007 (IBA, IEA, IDA) | MODIFY |
| `genes/human/EFEMP1` | GO:0005006 (IDA) | MODIFY |
| `genes/human/EFNA4` | GO:0005005 (TAS) | MODIFY |
| `genes/human/ROR1` | GO:0004714 (`NOT` IBA, TAS) | ACCEPT the `NOT`; REMOVE the TAS |
| `genes/human/ROR2` | GO:0004714 | ACCEPT; ROR2 is catalytically active |
| `genes/human/INSR`, `genes/mouse/Insr`, `genes/human/IGF1R`, `genes/DROME/InR`, `interpro/panther/PTHR24416` | GO:0005009, GO:0005010 | ACCEPT as core; these are kinases, so the inheritance is correct, but any change to the branch moves their core terms |
