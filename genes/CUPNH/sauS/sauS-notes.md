# sauS (Q0K845, sulfoacetaldehyde dehydrogenase (acylating), Cupriavidus necator H16) notes

## Session 2026-12-19: new review, RHEA:29595 backing

### Backer choice

Q0K845 (SAUS_CUPNH, Swiss-Prot, PE1) is the entry named in the staged SSSOM
comment for RHEA:29595. It carries the reaction (EC 1.2.1.81) in CC CATALYTIC
ACTIVITY with ECO:0000269 PubMed:20693281 and a PhysiologicalDirection line,
right-to-left (RHEA:29597), also ECO:0000269. It is the enzyme from the paper
that defined the activity.

### Deep research

Perplexity is not available here ("Available: asta, openscientist,
claude_code"); asta was tried for gpgP this session and returned off-target
papers, so it was not rerun. No deep-research file. PMID:20693281 is cached
abstract-only: the PMC copy (PMC2975148) returned HTTP 403 during
`just fetch-gene`. Review built from the UniProt record (fetched 2026-12-19)
and the abstract. All statements about kinetics, induction, location and the
mutant come from UniProt's ECO:0000269 lines citing that paper, not from text
I read in the full paper.

### Biology

- Pathway and gene cluster: [source: PMID:20693281 "The genome sequence of the organism enabled us to hypothesize that the inducible pathway, which initiates sau (sulfoacetate utilization), involved a four-gene cluster (sauRSTU; H16_A2746 to H16_A2749)."]
- SauT activates sulfoacetate: [source: PMID:20693281 "SauT was a labile protein, but it could be separated and shown to generate AMP and an unknown, labile CoA-derivative from sulfoacetate, CoA, and ATP."]
- SauS: [source: PMID:20693281 "The enzyme was purified 175-fold to homogeneity and characterized."]; [source: PMID:20693281 "SauS converted sulfoacetyl-CoA and NADPH to sulfoacetaldehyde, CoA, and NADP(+), thus confirming the hypothesis."]
- UniProt (ECO:0000269): specific for NADP(+) and sulfoacetaldehyde; KM 64 uM
  NADP(+), 102 uM CoA, 330 uM sulfoacetaldehyde; pH optimum 9; homodimer;
  cytoplasm; induced by sulfoacetate; mutants do not grow on sulfoacetate but
  grow on acetate, taurine, isethionate and sulfoacetaldehyde.
- Active-site Cys273 nucleophile by similarity (ECO:0000250), as in ALDH
  superfamily acylating dehydrogenases.

### Related reviews checked

- genes/PRIM1/slaB (3-sulfolactaldehyde dehydrogenase, ALDH family,
  sulfoquinovose pathway): NAD+ non-acylating; it uses GO:0004029 and
  GO:0016620. No shared row with the same evidence; no conflict.
- No other review uses GO:0102984 or EC 1.2.1.81.
- Same batch: the InterPro-derived GO:0016491 oxidoreductase row gets the same
  action (TOO_GENERAL, entailed by a NEW deeper existing term) here and in
  genes/LEICA/tmpA.

### GOA rows (3) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005737 cytoplasm | EXP PMID:20693281 | ACCEPT |
| GO:0005737 cytoplasm | IEA SubCell SL-0086 | ACCEPT |
| GO:0016491 oxidoreductase activity | IEA InterPro IPR015590 | TOO_GENERAL (GO:0016620 NEW) |

NEW: GO:0016620 oxidoreductase activity, acting on the aldehyde or oxo group of
donors, NAD or NADP as acceptor (IDA PMID:20693281); GO:0044273 sulfur compound
catabolic process (IC). GO:0046306 alkanesulfonate catabolic process was not
used: OLS ancestors of CHEBI:50519 sulfoacetic acid (2026-12-19) include
carboxyalkanesulfonic acid, organosulfonic acid and organosulfur compound but
not alkanesulfonate/alkanesulfonic acid, so the GO:0046306 logical definition
(has_primary_input alkanesulfonate oxoanion) would not classify sulfoacetate.

### Gap check: is there a GO term for RHEA:29595?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy; stanza-aware Python regex search.

| query | hits |
|---|---|
| `RHEA:2959[5-8]\b` | 0 |
| `EC:1\.2\.1\.81\b` | 0 |
| `sulfoacet` | 8 (GO:0031299, GO:0044681, GO:0050312 obsolete, GO:0050322, GO:0050323, GO:0050487, GO:0050545, GO:0102984); none is this reaction |
| `^name: .*sulfonate .*catabolic` | 3 (2-aminobenzenesulfonate, toluene-4-sulfonate, alkanesulfonate); no sulfoacetate process |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113) |

GO:0102984 sulfoacetaldehyde dehydrogenase (NAD+) activity is RHEA:25637 / EC
1.2.1.73: sulfoacetaldehyde + NAD+ + H2O = sulfoacetate + NADH. Different
product (free sulfoacetate, not the CoA thioester) and cofactor; a sibling
reaction, not an ancestor.

### Proposal

`sulfoacetaldehyde dehydrogenase (acylating) activity` (staged name; EC
1.2.1.81 name), parent GO:0016620 (is_a GO:0016903 -> GO:0016491; nothing
wrongly inherited), beside GO:0047968 glyoxylate dehydrogenase (acylating,
NADP+), GO:0004491 and GO:0008774. Suggested exact synonym with "(acylating,
NADP+)" for GO's cofactor-naming convention. Definition written in the Rhea
left-to-right direction of RHEA:29595 (the exactMatch); physiological
direction is right-to-left (RHEA:29597), stated in the justification.
