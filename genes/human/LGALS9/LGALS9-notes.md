# LGALS9 review notes

## Six NOT rows, all kept with their qualifiers

LGALS9 is unusual in this batch: six of its 84 GOA rows carry `NOT|involved_in`, and all six are
informative negatives rather than curation errors, so each was ACCEPTed with its qualifier.

| Term | Paper | What the negative rests on |
| --- | --- | --- |
| GO:0032673 regulation of IL-4 production | PMID:16116184 | Galectin-9-matured DCs elicited IFN-gamma and IL-2 "but not that of the Th2 cytokines (IL-4 and IL-5)" |
| GO:0032674 regulation of IL-5 production | PMID:16116184 | Same sentence |
| GO:0034134 TLR2 signaling pathway | PMID:16116184 | TLR experiments are in the full text, which is not cached; accepted as curated, supported indirectly by the lectin-dead mutant and anti-Gal-9 antibody controls that argue against contaminating TLR ligands |
| GO:0034142 TLR4 signaling pathway | PMID:16116184 | Same |
| GO:0097029 mature conventional DC differentiation | PMID:25754930 | Full text: "Gal-9 is not necessary for DV-induced maturation and increased expression of activation markers on DCs" |
| GO:1900744 regulation of p38MAPK cascade | PMID:24465902 | "recombinant Gal-9 directly induced phosphorylation of Erk1/2 but not p38 MAPK" in mast cells |

Two of these sit beside positive rows and were checked rather than assumed to conflict:

- **IL-4.** The NOT is a control in allogeneic CD4+ T cells responding to galectin-9-matured DCs; the
  positive GO:0032753 rows are hepatitis C (PMID:20209097) and the maternal-fetal interface
  (PMID:25578313). GO makes GO:0032673 an ancestor of GO:0032753, so the validator flags it; a
  `consistency_exception` on all three rows records that the settings differ. The validator now reports
  it at INFO.
- **p38.** GO:0038066 (p38MAPK cascade, DCs) is kept positive while GO:1900744 (regulation of p38MAPK
  cascade, mast cells) is kept NOT. Neither term is an ancestor of the other, so nothing is flagged, and
  the pair is a real result: galectin-9 engages ERK in every cell type looked at and p38 only in DCs.

Likewise GO:0097029 NOT (galectin-9 dispensable for dengue-induced DC maturation) does not contradict
the DC maturation rows from PMID:16116184 (exogenous galectin-9 sufficient to mature immature DCs);
sufficiency and necessity are different claims and the terms are not related in GO.

## Other calls worth flagging

- **GO:0016936 galactoside binding is not under GO:0030246 carbohydrate binding.** Checked via QuickGO
  (`is_a,part_of` closure): galactoside binding descends from carbohydrate *derivative* binding. The
  TOO_GENERAL on the three carbohydrate binding rows is therefore justified by GO:0005534 (galactose
  binding) and GO:0070492 (oligosaccharide binding), which are descendants and are kept, not by the
  accepted galactoside binding row. The reason on the accepted row says so explicitly.
- **Direction conflicts kept both ways.** Interferon-gamma (up in hepatitis C, down in NK cells), TNF
  (up in hepatitis C, down at the maternal-fetal interface), CD4 T cell proliferation (down from stromal
  cells and in hepatitis C, up through matured DCs) and NK function (impaired via TIM-3 in PMID:23408620
  and PMID:25578313, promoted via CD44 in PMID:37006235). Galectin-9 is a secreted lectin acting on many
  cell types through several receptors, so these are context differences rather than errors; each reason
  names the other side.
- **No protein-binding rows.** LGALS9 has no GO:0005515 annotations, so the protein-binding policy did
  not apply. GO:0019899 (enzyme binding, P4HB) was kept as non-core because it names the partner class
  and has a defined consequence.
- **GO:0043123** rests on a large-scale NF-kappaB activation screen (PMID:12761501) with no mechanism
  for a secreted lectin; kept as non-core and relied on for nothing.
- **GO:0031012** (extracellular matrix) is a proteomic detection in matrix-enriched fractions
  (PMID:25037231), kept as a detection, not a matrix function.

## Not checkable here

- PANTHER tree data is unreachable and `just phylo` fails, so the seven IBA rows were not checked against
  the family tree; none is overruled and each reason says the tree could not be checked.
- Full text is cached for only 5 of the 16 PMIDs (20209097, 24465902, 25037231, 25754930, 37006235); the
  rest were reviewed from their abstracts, which is stated in each `reference_review`.
