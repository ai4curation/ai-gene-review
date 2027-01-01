# XCC4077 (Q8P3J4, cellobionic acid phosphorylase, Xanthomonas campestris pv. campestris ATCC 33913) notes

## Session 2026-12-19: new review, RHEA:11564 backing

### Backer choice and folder name

Q8P3J4 (CELAP_XANCP, Swiss-Prot, PE1) is the entry named in the staged SSSOM
comment for RHEA:11564 (which calls it "cbp"). The UniProt record has no gene
name, only the ordered locus XCC4077, so the folder and gene_symbol use
XCC4077 (the instruction for entries without a gene name). It carries
RHEA:11564 (EC 2.4.1.321) in CC CATALYTIC ACTIVITY with ECO:0000269
PubMed:24055472, the discovery paper for the enzyme. No PhysiologicalDirection
line.

### Deep research

Perplexity is not available in this environment ("Provider 'perplexity' not
available. Available: asta, openscientist, claude_code"); asta was tried for
gpgP in this session and returned only off-target papers, so it was not rerun
here. No deep-research file. PMID:24055472 is cached abstract-only (no PMC
copy). Review built from the UniProt record (fetched 2026-12-19) and the
abstract.

### Biology

- [source: PMID:24055472 "A novel phosphorylase was characterized as new member of glycoside hydrolase family 94 from the cellulolytic bacterium Xanthomonas campestris and the fungus Neurospora crassa."]
- [source: PMID:24055472 "The enzyme catalyzed reversible phosphorolysis of cellobionic acid."]
- Proposed role: [source: PMID:24055472 "We, therefore, suggest that the enzyme plays a crucial role in cellulose degradation where cellobionic acid as oxidized cellulolytic product is converted into α-D-glucose 1-phosphate and D-gluconic acid to enter glycolysis and the pentose phosphate pathway, respectively."] This is a proposal; there is no mutant.
- UniProt (ECO:0000269): KM 0.19 mM cellobionate, 0.12 mM phosphate; synthetic
  direction kcat 173 s-1 with gluconate, 43 s-1 with glucuronate; homodimer;
  PATHWAY cellulose degradation. Proton donor Asp484 by similarity to
  Q76IQ9 (cellobiose phosphorylase).
- GH94 subfamily: "Cellobionic acid phosphorylase subfamily" (SIMILARITY,
  ECO:0000305); PANTHER PTHR37469:SF2; InterPro IPR037814 GH94N_CBAP.

### Related reviews checked

No other review uses GO:0047738 or mentions cellobionic acid (grep). GH94
relatives are not reviewed in the repo. GO:0030245 cellulose catabolic process
is used in genes/ACET2/celC, celD, ancA and genes/RUMJO/fae1A for cellulosome
enzymes; here it is accepted for a downstream enzyme acting on an oxidised
cellulose product, which is consistent with UniProt's PATHWAY assignment.
The GO:0030246 carbohydrate binding row from IPR011013 is MARK_AS_OVER_ANNOTATED,
same as genes/PSEAE/PA5422 (genes/SCHPO/gal10 kept the same row as non-core for
an epimerase with a genuine mutarotase domain; the GH94 N-terminal beta-sandwich
is part of the phosphorylase, so I follow PA5422).

### GOA rows (7) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005975 carbohydrate metabolic process | IEA InterPro fold signatures | TOO_GENERAL (GO:0030245 accepted) |
| GO:0016758 hexosyltransferase activity | IBA PTN002205999 (Q7S0S2, Q8P3J4) | TOO_GENERAL (GO:0046527 NEW) |
| GO:0016758 hexosyltransferase activity | IDA PMID:24055472 | MODIFY -> NTR cellobionic acid phosphorylase activity |
| GO:0016758 hexosyltransferase activity | IEA ARBA + IPR037814 | TOO_GENERAL |
| GO:0030245 cellulose catabolic process | IEA ARBA + IPR037814 + UniPathway | ACCEPT |
| GO:0030245 cellulose catabolic process | TAS PMID:24055472 | ACCEPT |
| GO:0030246 carbohydrate binding | IEA InterPro IPR011013 | MARK_AS_OVER_ANNOTATED |

NEW: GO:0046527 glucosyltransferase activity (IDA PMID:24055472).

The GO:0016758 rows differ (MODIFY on IDA, TOO_GENERAL on IBA/IEA); the
validator warns. Deliberate: only the IDA row's own evidence identifies the
reaction, so it is refined to the NTR; the others are entailed by the NEW
GO:0046527 row and, being class-level, are not refined to the NTR.

No cellular-component judgement could be made: GOA has no CC row and the
UniProt record has no SUBCELLULAR LOCATION. The only line of evidence is the
absence of a signal peptide or transmembrane feature, which alone is too weak
for a NEW IC row; raised as a suggested question.

### Gap check: is there a GO term for RHEA:11564?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy; stanza-aware Python regex search.

| query | hits |
|---|---|
| `RHEA:1156[4-7]\b` | 0 |
| `EC:2\.4\.1\.321\b` | 0 |
| `cellobion\|glucopyranosyl-D-gluconate` | 1 (GO:0047735 cellobiose dehydrogenase (acceptor); not this reaction) |
| `^name: .*phosphorylase activity` | 33; none for cellobionate (cellobiose GO:0047738, cellodextrin GO:0050102, kojibiose GO:0033831, glucosylglycerate GO:0110068, ...) |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113) |

### Proposal

`cellobionic acid phosphorylase activity` (staged name lower-cased), parent
GO:0046527 glucosyltransferase activity (is_a GO:0016758 -> GO:0016757 ->
GO:0016740; nothing wrongly inherited), beside GO:0033831 kojibiose
phosphorylase activity. Fallback parent GO:0016758. Not under GO:0047738 or
GO:0004645 (alpha-1,4-glucan definition). ChEBI: cellobionate (CHEBI:76825
in the Rhea equation) is a carbohydrate acid anion, not a disaccharide or a
cellobiose, so not an is_a of the cellobiose phosphorylase substrate.
exactMatch RHEA:11564 and EC:2.4.1.321.
