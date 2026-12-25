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
receptors at all. Only the first two groups are about the ontology, and in the second
the problem is a formal contradiction: EPHB6 and EPHA10 carry curated `NOT` rows for
*protein kinase activity* that their positive ephrin receptor rows entail. The third
group is a set of leads about individual annotations. Of the 57 gene reviews in this
repository that use the terms, 7 concern proteins that are not active kinases, 43
concern active kinases, and 9 of those 43 state the kinase only through the `is_a`.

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
| EPHB6 (human O15197; mouse, rat, chimpanzee) | GO:0005003, GO:0005005 ephrin receptor activity | TAS (PMID:10984508); IBA | kinase-dead Eph receptor; also `NOT` protein kinase activity (below) |
| EPHA10 (human Q5JZY3; mouse) | GO:0005005 | IBA; IDA on isoform Q5JZY3-2 (PMID:15777695); ISO | also `NOT` protein kinase activity (below) |
| ROR1, RYK | GO:0004714 | `NOT` IBA | already handled by PAINT; ROR1's positive TAS row is REMOVEd in its review |

The Eph pseudokinases carry both halves of a contradiction. These `NOT` rows were
checked in QuickGO on 2026-12-07:

| Protein | `NOT` row | Evidence (reference) |
|---|---|---|
| EPHB6 (human O15197) | NOT enables GO:0004672 protein kinase activity | IDA (PMID:9207182); IDA and IKR (PMID:34431498) |
| Ephb6 (mouse O08644) | NOT enables GO:0004672 | IDA (PMID:8761299) |
| EPHB6 (chimpanzee P0C0K6), Ephb6 (rat P0C0K7) | NOT enables GO:0004672 | ISS from human; ISO (rat) |
| EPHA10 (human Q5JZY3) | NOT enables GO:0004672 | IKR (PMID:34431498) |
| Epha10 (mouse Q8BYG9) | NOT enables GO:0004672 | ISS from human |

Each of these proteins is also positively annotated to GO:0005005
*transmembrane-ephrin receptor activity* (IBA on all six, from PTN000699977 where checked; TAS and IDA
as in the table above). GO:0005005 is `is_a` GO:0005003, which is `is_a` GO:0004714,
which is under GO:0004672, so on each protein the positive row entails the term the
`NOT` row denies. Unlike the co-receptor rows, which are wrong only if one accepts the
closure, these two rows cannot both stand under the current ontology.

## Group 3: leads to check, not ontology problems

These proteins are annotated to a receptor term but are ligands, binding proteins or
otherwise not receptors by their UniProt records. Each needs the paper read before
anything is claimed about the row; none is asserted wrong here beyond what the reviews
cited in the table already decided.

| Protein | Term | Evidence (reference) | Why it looks odd |
|---|---|---|---|
| EFNA3, EFNA4, EFNB3 (human) | GO:0005005 transmembrane-ephrin receptor activity | TAS (PMID:8660976, PMID:9126477) | ephrins are the ligands; EFNA4's review MODIFYs the row |
| Nrg2 (rat O35569; mouse ISO) | GO:0005006 EGF receptor activity | IDA (PMID:9348101) | neuregulin 2 is an ErbB ligand |
| EFEMP1 (human Q12805; rat, mouse ISS/ISO) | GO:0005006 | IDA (PMID:19804359) | secreted fibulin; reviewed here, row MODIFYed |
| CRIM1 (human Q9NZV1) | GO:0005010 IGF receptor activity | TAS (PMID:10642437) | IGFBP-like domain, no kinase |
| Mup1 (mouse P11588) and Mup2-6, Mup11, rat P02761 | GO:0005009 insulin receptor activity | IDA (PMID:19258313); ISS copies | lipocalins; the ISS rows propagate one IDA. Two reviews here already REMOVE an ISS copy: mouse Musm1 (P02762), on the fold and architecture, and rat Ratn1 (P02761), which also reports that the source study found no change in insulin-stimulated receptor phosphorylation. The Mup1 IDA row itself has not been reviewed |
| LTBP1, LTBP4 (human) | GO:0005024 | NAS (PMID:8537398, PMID:9660815) | latent TGF-beta binding proteins |
| O35758 (rat, TrEMBL) | GO:0005007 | IPI (PMID:10766846) | unnamed entry; needs identifying |
| Fbxw7-as1 (mouse Q2QKR2) | GO:0005021 | IDA (PMID:16293765) | entry name suggests an antisense transcript; may be a gene-mapping issue |

## Reviews in this repository that use these terms

The 26 terms were searched in every `genes/*/*/*-ai-review.yaml` on 2026-12-07 with
`scripts/scan_reviews.py`: 52 reviews on `main` and 5 in the open insulin receptor
family PR (human INSR, IGF1R and INSRR, mouse Insr, *Drosophila* InR). Counts are of
reviews, not rows.

| Group | Reviews | How the review handles the term | What a fix to the ontology means for it |
|---|---|---|---|
| Not an active kinase | 7: human FGFRL1, EFEMP1, EFNA4, TGFBR3; horse and donkey TGFBR3; fly Ddr | FGFRL1, EFEMP1 and EFNA4 MODIFY the receptor row to a binding term; fly Ddr (predicted pseudokinase) MODIFYs GO:0038062 to GO:0004888; the three TGFBR3 reviews MODIFY GO:0005024 to GO:0070123 and keep GO:0070123 as a core function beside GO:0015026 coreceptor activity | Proposal 1 makes the TGFBR3 reviews consistent; their MODIFY becomes a lateral correction rather than a refinement |
| Active kinase, ligand-named term is the only kinase assertion | 9: fly babo, btl, put; human ACVR2A, DDR1, DDR2, EPHB4, FLT4; rat Kdr | ligand-named term ACCEPTed as core. All but FLT4 MODIFYed generic kinase rows (GO:0004714, GO:0004713, GO:0004672, GO:0004675, GO:0004674) into it; FLT4 instead marked its six generic kinase rows TOO_GENERAL because GO:0005021 entails them | Under option A each loses its kinase claim and needs a kinase row restored |
| Active kinase, ligand-named term plus a separate kinase term | 34: human ACVR1, ACVR1B, ACVR1C, ACVR2B, ACVRL1, AMHR2, BMPR1A, BMPR1B, BMPR2, CSF1R, EGFR, EPHA1, FGFR1-4, FLT1, IGF1R, INSR, KIT, NTRK2, TGFBR1, TGFBR2; mouse Egfr, Insr; rat Egfr; fly Egfr, InR; worm daf-2, daf-4, let-23, sma-6, vab-1; zebrafish kita | ligand-named term ACCEPTed, mostly as core; a generic kinase term kept on its own row or core function. AMHR2 MODIFYs its TGF-beta receptor rows to GO:1990272 anti-Mullerian hormone receptor activity plus GO:0004675, the option A pattern | Core term moves branch under option A; the kinase claim survives |
| Ligand-named row REMOVEd on other grounds | 5: human FLT3, NTRK1, INSRR; mouse Musm1; rat Ratn1 | wrong ligand (FLT3 on VEGF, NTRK1 on ephrin, INSRR on insulin receptor activity) or a lipocalin on insulin receptor activity | none |
| Mention only | 2: human COL1A1, GDF2 | the term appears in prose, not on a row | none |

Rows that show the problem most directly:

| Review | Rows | Current handling |
|---|---|---|
| `genes/human/TGFBR3` | GO:0005024 (IBA, IDA, IEA); GO:0070123 (IDA x2, IEA); GO:0015026 (IDA, PMID:10746731) | GO:0005024 MODIFY, because of the kinase clause; GO:0070123 and GO:0015026 ACCEPT as core, although GO:0070123 inherits the same kinase |
| `genes/HORSE/TGFBR3`, `genes/EQUAS/TGFBR3` | GO:0005024 (IBA, IEA; IEA); GO:0070123 (IEA, donkey) | GO:0005024 MODIFY to GO:0070123; GO:0070123 and GO:0015026 are core functions |
| `genes/human/FGFRL1` | GO:0005007 (IBA, IEA, IDA) | MODIFY to GO:0017134 fibroblast growth factor binding |
| `genes/human/EFEMP1` | GO:0005006 (IDA) | MODIFY to GO:0005154 epidermal growth factor receptor binding |
| `genes/human/EFNA4` | GO:0005005 (TAS) | MODIFY to GO:0046875 ephrin receptor binding |
| `genes/DROME/Ddr` | GO:0038062 (IBA) | MODIFY to GO:0004888: dipteran Ddr has lost its catalytic residues |
| `genes/human/DDR1`, `genes/human/EPHB4`, `genes/rat/Kdr` (and the other folding reviews above) | GO:0004714, GO:0004713, GO:0004672 (IEA, IBA, TAS, IDA) | MODIFY into the ligand-named term, which then carries the kinase alone |
| `genes/mouse/Musm1`, `genes/rat/Ratn1` | GO:0005009 (ISS) | REMOVE: lipocalins, not receptors |
| `genes/human/ROR1` | GO:0004714 (`NOT` IBA, TAS) | ACCEPT the `NOT`; REMOVE the TAS |
| `genes/human/ROR2` | GO:0004714 | ACCEPT; ROR2 is catalytically active |
| `genes/human/INSR`, `genes/mouse/Insr`, `genes/human/IGF1R`, `genes/DROME/InR`, `interpro/panther/PTHR24416` | GO:0005009, GO:0005010 | ACCEPT as core; these are kinases with a separate kinase row, so the inheritance is correct, but any change to the branch moves their core terms |

The complex change's `affected_annotations` lists the 50 reviews in the first three
groups plus the PTHR24416 family review; the four changes to GO:0070123 list the three
TGFBR3 reviews.
