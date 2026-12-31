# BT_1033 (Q8A8Y4, 1,4-beta-mannosyl-N-acetylglucosamine phosphorylase, Bacteroides thetaiotaomicron VPI-5482) notes

## Session 2026-12-19: new review, RHEA:13145 backing

### Backer choice and locus name

Q8A8Y4 (BMAGP_BACTN, Swiss-Prot, PE1) is the entry named in the staged SSSOM
comment for RHEA:13145. It carries the reaction (EC 2.4.1.320) in CC CATALYTIC
ACTIVITY with ECO:0000269 PubMed:23943617. No PhysiologicalDirection line.

**The staged SSSOM comment's locus "BT_0458" is wrong.** The UniProt record
gives `GN   OrderedLocusNames=BT_1033;` and the discovery paper names the
enzyme BT1033: [source: PMID:23943617 "It was demonstrated that BT1033 catalyzed the reversible phosphorolysis of β-1,4-D-mannosyl-N-acetyl-D-glucosamine in a typical sequential Bi Bi mechanism."] The entry has no gene name, so the
folder and gene_symbol are BT_1033. The SSSOM file was not edited (per
instructions); the discrepancy is reported in the PR.

### Deep research

Perplexity is not available here; asta was tried for gpgP in this session and
returned off-target papers, so it was not rerun. No deep-research file.
PMID:23943617 is cached abstract-only (PMC3779731 full text not retrievable).
Review built from the UniProt record (fetched 2026-12-19) and the abstract.

### GOA

QuickGO returns 0 annotations for UniProtKB:Q8A8Y4 (checked 2026-12-19), and
the fetched GOA file is empty. Every row in the review is NEW, kept to the
activity (GO:0000030 as the deepest existing term), one location and one
process.

### Biology

- Gene cluster: [source: PMID:23943617 "A gene cluster involved in N-glycan metabolism was identified in the genome of Bacteroides thetaiotaomicron VPI-5482."]
  It encodes an MFS transporter, a SusC/SusD-like system, four glycoside
  hydrolases and BT1033.
- Pathway role and location: [source: PMID:23943617 "These results indicate that BT1033 plays a crucial role as a key enzyme in the N-glycan catabolism where β-1,4-D-mannosyl-N-acetyl-D-glucosamine is liberated from N-glycans by sequential glycoside hydrolase-catalyzed reactions, transported into the cell, and intracellularly converted into α-D-mannose 1-phosphate and N-acetyl-D-glucosamine."]
- UniProt (ECO:0000269): also uses ManGlcNAc2 and GlcNAc2; kcat 210 s-1 with
  ManGlcNAc; pH optimum 5.5; homotetramer. Family GH130 (SIMILARITY,
  ECO:0000305); PANTHER PTHR34106:SF1.

### Decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0000030 mannosyltransferase activity | IDA PMID:23943617 | NEW |
| GO:0005737 cytoplasm | IC PMID:23943617 | NEW (paper's pathway model: intracellular conversion; no signal peptide/TM in record) |
| GO:1901136 carbohydrate derivative catabolic process | IC PMID:23943617 | NEW (enzyme performs the step) |

Process choice: GO has no N-glycan catabolic process. OLS ancestors of
CHEBI:76821 beta-D-Manp-(1->4)-D-GlcpNAc (2026-12-19) are amino disaccharide,
disaccharide derivative, oligosaccharide derivative, glycan and carbohydrate
derivative, not disaccharide or oligosaccharide, so GO:0046352 and GO:0009313
would not classify it; GO:1901136 (carbohydrate derivative) does.

### Related reviews checked

No GH130 or mannoside phosphorylase reviewed in genes/ (grep for GH130). Other
genes/BACTN reviews (BT_0674, BT_2157, BT_3086, BT_3328, BT_4364, BT_4612) do
not share terms. The parent logic matches genes/XANCP/XCC4077 in this batch
(sugar donor decides glucosyl- vs mannosyl-transferase parent).

### Gap check: is there a GO term for RHEA:13145?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy; stanza-aware Python regex search.

| query | hits |
|---|---|
| `RHEA:1314[5-8]\b` | 0 |
| `EC:2\.4\.1\.320\b` | 0 |
| `mannosyl-N-acetyl\|mannopyranosyl-N-acetyl\|mannosylglucosamine\|ManGlcNAc` | 0 |
| `EC:2\.4\.1\.(319\|281\|339\|340)\b` (GH130 relatives) | 0 |
| `mannos.*phosphorylase` | 3, all mannose-1-phosphate guanylyltransferase terms; no mannoside phosphorylase |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113) |

### Proposal

`1,4-beta-mannosyl-N-acetylglucosamine phosphorylase activity` (staged name),
parent GO:0000030 mannosyltransferase activity (is_a GO:0016758 -> GO:0016757
-> GO:0016740; nothing wrongly inherited); fallback GO:0016758 beside
GO:0050500. exactMatch RHEA:13145 and EC:2.4.1.320. Definition in the Rhea
left-to-right (phosphorolytic) direction.
