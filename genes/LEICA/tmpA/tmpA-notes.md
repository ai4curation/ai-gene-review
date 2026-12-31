# tmpA (A0A4V8H042, [2-(trimethylamino)ethyl]phosphonate dioxygenase TmpA, Leisingera caerulea) notes

## Session 2026-12-19: new review, RHEA:11380 backing

### Backer choice

A0A4V8H042 (TMPA_LEICA, Swiss-Prot, PE1) is the entry named in the staged SSSOM
comment for RHEA:11380. It carries the reaction (EC 1.14.11.72) in CC
CATALYTIC ACTIVITY with ECO:0000269 PubMed:30789718 and a PhysiologicalDirection
line, left-to-right (RHEA:11381), also ECO:0000269. Crystal structures
6NPB/6NPC/6NPD. It is the enzyme of the paper that defined the activity.

### Deep research

Perplexity is not available here; asta was tried for gpgP in this session and
returned off-target papers, so it was not rerun. No deep-research file.
PMID:30789718 is cached with full text (PMC6503667), which is the main source.

### Biology

- [source: PMID:30789718 "TmpA, an iron(II)- and 2-(oxo)glutarate-dependent oxygenase misannotated as a γ-butyrobetaine (γbb) hydroxylase, shows no activity toward γbb but efficiently hydroxylates TMAEP."]
- Pathway: [source: PMID:30789718 "TmpA hydroxylates TMAEP at C1, thereby providing the substrate for TmpB, which promotes the O2-dependent oxidative cleavage of the C–P bond to yield glycine betaine and phosphate."]
- Specificity: [source: PMID:30789718 "Biochemical and spectroscopic evidence demonstrate that TmpA and TmpB are highly specific for their N-trimethylated substrates"]
- No BBOX activity, tested against a positive control: [source: PMID:30789718 "TmpA was found neither to consume γbb nor to produce the hydroxylated product, L-carnitine (Figure 1)."]
- Misannotation across the family: [source: PMID:30789718 "In almost all cases, the Fe/2OG oxygenase, which we herein designate TmpA, had been annotated as a γ-butyrobetaine hydroxylase (BBOX)."]
- Parallel pathway: PhnY (Fe/2OG, C1 hydroxylation of 2-aminoethylphosphonate)
  and PhnZ (HD-domain diiron, C-P cleavage).
- UniProt (ECO:0000269): one Fe(2+) per subunit; L-ascorbate cofactor;
  homodimer; N-terminal dimerisation domain, lacks the Zn(II)-binding cysteine
  motif of gamma-butyrobetaine hydroxylases.

### Related reviews checked

- genes/human/BBOX1 and genes/human/TMLHE (same PANTHER family PTHR10696).
  BBOX1 accepts GO:0045329 carnitine biosynthetic process on all rows,
  including the IEA row from InterPro IPR012775; that is right for the human
  gamma-butyrobetaine hydroxylase. Here the same IPR012775-derived term is
  REMOVEd, and the reason states the difference: TmpA is in the same InterPro
  entry but has no gamma-butyrobetaine activity. Hence the source defect asks
  InterPro to CHECK the mapping's scope rather than delete it.
- grep for an existing IPR012775 source defect in genes/ (2026-12-19): none
  (IPR012775 appears only in BBOX1 and tmpA files). Nothing to match.
- Phosphonate pathway reviews (genes/*/phnW, phnX) concern the
  2-aminoethylphosphonate hydrolytic pathway; no shared MF terms. They use
  GO:0019700 or GO:0019635 for process; GO:0019700 is accepted here.
- Same batch: the InterPro-derived GO:0016491 row gets TOO_GENERAL here and in
  genes/CUPNH/sauS, each entailed by a NEW deeper existing term.

### GOA rows (4) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005506 iron ion binding | IEA InterPro IPR012775 | KEEP_AS_NON_CORE (cofactor) |
| GO:0016491 oxidoreductase activity | IEA InterPro IPR003819 | TOO_GENERAL (GO:0016706 NEW) |
| GO:0019700 organic phosphonate catabolic process | IDA PMID:30789718 | ACCEPT |
| GO:0045329 carnitine biosynthetic process | IEA IPR012775 + PTN001642722 | REMOVE, CHECK source defect on the IPR012775 mapping |

NEW: GO:0016706 2-oxoglutarate-dependent dioxygenase activity (IDA).

InterPro2GO verified in `rules/arba/_interpro2go.txt`: IPR012775 ->
GO:0005506 and GO:0045329; IPR003819 -> GO:0016491.

No cellular-component judgement: GOA has no CC row, UniProt has no
SUBCELLULAR LOCATION, and the paper studies the recombinant enzyme only. The
lack of a signal peptide is the only line of evidence, which alone does not
justify a NEW location row.

### Gap check: is there a GO term for RHEA:11380?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy; stanza-aware Python regex search.

| query | hits |
|---|---|
| `RHEA:1138[0-3]\b` | 0 |
| `EC:1\.14\.11\.72\b` | 0 |
| `trimethylamino\|trimethylammonio\|TMAEP` | 10, all gamma-butyrobetaine, carnitine, lysine or diphthamide terms; none is this reaction |
| `phosphonate dioxygenase\|phosphonate.*hydroxylase` | 0 |
| `aminoethylphosphonate` | 6 (process, transport, binding, transaminase); no PhnY dioxygenase term |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113) |

### Proposal

`[2-(trimethylamino)ethyl]phosphonate dioxygenase activity` (staged name),
parent GO:0016706 (is_a GO:0016705 and GO:0051213, both is_a GO:0016491;
nothing wrongly inherited), beside GO:0008336 gamma-butyrobetaine dioxygenase
and GO:0000908 taurine dioxygenase. exactMatch RHEA:11380 and EC:1.14.11.72.
Definition in the Rhea left-to-right direction, which is the physiological
direction. Rhea/UniProt "trimethylamino" versus the paper's "trimethylammonio"
noted in the justification.
