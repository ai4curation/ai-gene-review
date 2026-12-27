# quiA (PP_3569) — Pseudomonas putida KT2440 — curator notes

## Identity and evidence grade

- UniProt **Q88GZ6** (TrEMBL, **unreviewed**, PE 3 "inferred from homology"), 805 aa.
- `SubName: Quinate dehydrogenase (Quinone)`, **EC 1.1.5.8** — both carry
  `ECO:0000313|EMBL:AAN69170.1`, i.e. asserted by the genome submitter and never curated.
- `CC SUBCELLULAR LOCATION: Cell membrane; Multi-pass membrane protein` carries only
  `ECO:0000256|ARBA:ARBA00004651`; the `CC COFACTOR: PQQ` line only
  `ECO:0000256|ARBA:ARBA00001931`. Under CLAUDE.md both are unvetted predictions and
  cannot be cited as support.
- What *is* citable from the record: Phobius transmembrane segments (12–31, 43–60,
  67–90, 96–113, 125–145), the Pfam PQQ-repeat domain at 171–782
  (`ECO:0000259|Pfam:PF01011`), NCBIfam `TIGR03074 PQQ_membr_DH`, InterPro IPR017511 /
  IPR001479, and PANTHER PTHR32303:SF4.

## Literature: there is none

`quiA-deep-research-asta.md` is a retrieval-only run that returned twenty papers, none
about this protein (LIPID MAPS, an avian immunome database, and so on). A separate web
search for PP_3569 found only database records — KEGG lists PP_3569 as *quiA*,
quinate dehydrogenase (quinone), orthology **K05358** — and no primary characterization.
So no assay, no mutant phenotype and no expression study exists for this gene product.

## Re-review, 2026-12-25

### What the substrate claim actually rests on

The previous review accepted GO:0047519 with the reason "supported by the submitted EC
annotation plus PQQ membrane dehydrogenase family evidence". That is an unvetted
submitter label plus a family signature that does not name a substrate, so the reason did
not carry the action. The action is kept — ACCEPT is overwhelmingly the house treatment
of EC2GO rows in this corpus (81 of 117 GO_REF:0000003 rows across PSEPK/PSEAE) — but the
reason now states the grade and lists what independently corroborates it:

1. KEGG orthology K05358 assigns PP_3569 to quinate dehydrogenase (quinone).
2. A membrane-bound PQQ quinate dehydrogenase is the known first step of bacterial
   quinate catabolism (characterized for *Acinetobacter* QuiA).
3. KT2440 carries the downstream route: *quiC1* (PP_2554), a dehydroshikimate
   dehydratase feeding protocatechuate.
4. PP_3569 is a *second* SF4 quinoprotein beside the separately demonstrated glucose
   dehydrogenase Gcd (PP_1444), which argues for a different substrate rather than a
   duplicate glucose enzyme.

### The decisive check: sequence places it in the quinate group

The four points above are all circumstantial, and the first is only partly independent of
the submitter label (KEGG's KO assignment may rest on the same 2002 annotation). The
coordinating session was right to ask whether `ACCEPT` was resting on a label alone — under
CLAUDE.md, `ECO:0000313` is an unvetted prediction and a claim whose every support item is
a label or unvetted prediction is an error, whatever the action. So rather than decide it on
judgement, a check that *can* return an independent answer was run:
`quiA-bioinformatics/` compares PP_3569 against characterized members of both substrate
groups in PTHR32303:SF4.

The result is reciprocal and wide:

| | *A. baylyi* QuiA (Q59086, **reviewed**, curated EC 1.1.5.8) | *Xanthomonas* QumA (Q9XD78) | *E. coli* Gcd (P15877, **reviewed**, EC 1.1.5.2) |
|---|---|---|---|
| **PP_3569 (quiA)** | **60.4%** | **69.7%** | 39.2% |
| **PP_1444 (gcd)** | 38.4% | 36.8% | **47.0%** |

The two KT2440 paralogues are only **38.5%** identical to each other — the same level that
separates the two substrate groups generally — so they are not recent duplicates but
members of different groups. The methanol-DH outgroup (MxaF) sits at 20–21% to everything,
confirming the 40-point spread is within the membrane quinone-linked part of the family.

That is a real independent item: it is read off enzymes whose substrates were determined
experimentally, not off any annotation. **So `ACCEPT` stands** — had the submitter EC been
the whole of the support, `UNDECIDED` would have been the honest action instead.

What it does *not* do: identity is not a substrate assay, and the reviewed *Acinetobacter*
anchor is a quinate/**shikimate** dehydrogenase, so whether PP_3569 retained one activity
or both is open. The substrate stays a BIOLOGY knowledge gap with two suggested experiments
(substrate panel on the purified periplasmic domain; reciprocal ΔquiA / Δgcd growth tests
on quinate, shikimate, glucose), and the analysis strengthens rather than replaces them.

Note also that the comparison makes the TreeGrafter problem visible: the glucose
dehydrogenase row on this entry is propagating straight across the 21-point substrate
boundary the table above shows.

**No BP annotation was proposed.** `GO:0019631 quinate catabolic process` would follow
from the substrate assignment, and the participation test would pass (a quinate
dehydrogenase performs the first step), but building a process annotation on an
unverified substrate compounds the inference. Left as a suggested question instead.

Note also that PP_3569 is *not* in a quinate gene cluster: quiC1 is PP_2554, and the
immediate neighbour PP_3570 is the carbohydrate-selective porin *oprB-III*. Locus context
is therefore not an argument either way, and the porin neighbourhood is a mild argument in
the other direction — recorded as a question.

### Actions changed

| Term | Was | Now | Why |
|---|---|---|---|
| GO:0016020 membrane | KEEP_AS_NON_CORE | **TOO_GENERAL** | The reason argued pure generality while keeping the term; GO:0005886 is ACCEPTed and entails it. Canonical "which membrane?" case. |
| GO:0016614 CH-OH donor oxidoreductase | MARK_AS_OVER_ANNOTATED | **ACCEPT** | The IPR017511 signature supports exactly this and no deeper, so the row is as precise as its own evidence allows. For this gene it is the *best*-evidenced MF claim in the whole set. |
| GO:0070968 PQQ binding | absent | **NEW (IC)** | The claim the sequence actually supports. Pfam PF01011 across 171–782 plus TIGR03074; membership in the family entails binding the PQQ prosthetic group. Deliberately proposed in preference to any further substrate claim. |

Kept with strengthened reasons and real `supported_by`: GO:0005886 (ACCEPT, on Phobius
segments rather than the ARBA statement), GO:0008876 (MARK_AS_OVER_ANNOTATED),
GO:0030288 (KEEP_AS_NON_CORE), GO:0047519 (ACCEPT), GO:0048038 (ACCEPT).
Status moved DRAFT → COMPLETE; `GO:0030288` was dropped from `core_functions.locations`,
since the review argues that row is non-core.

### GO:0048038 is not a parent of GO:0070968

Checked in the GO sqlite snapshot: `GO:0070968` sits under carboxylic acid binding and
heterocyclic compound binding, **not** under `GO:0048038` quinone binding (whose
`RO:0004009` participant is CHEBI:132124, 1,4-benzoquinones). The two name different
quinones at different sites — PQQ the prosthetic group, ubiquinone the acceptor — so both
rows stand and neither "refines" the other. The same correction was applied to
`genes/PSEPK/gcd`, where the previous review had modified one into the other.

### Source defect recorded

TreeGrafter transfers `GO:0008876` quinoprotein glucose dehydrogenase activity to Q88GZ6
from PANTHER node **PTN004940506** in PTHR32303:SF4, a subfamily that mixes glucose,
quinate/shikimate, glycerol and methanol dehydrogenases. Filed as `WRONG_TERM` /
`OVER_PROPAGATION` against PANTHER with `requested_change: CHECK` and
`confidence: SUSPECTED` — deliberately a query, not an accusation, because no biochemistry
on Q88GZ6 has been read and a side activity on glucose cannot be excluded.

### No IBA rows

All seven GOA rows are IEA (SubCell mapping, TreeGrafter, InterPro2GO ×4, EC2GO). `just
phylo` has nothing to extract; the phylogenetic layer for this gene is the PAINT node
assessment in `interpro/panther/PTHR32303/PTHR32303-review.yaml`, and PTN004940506 is not
one of the family's three PAINT IBD nodes.
