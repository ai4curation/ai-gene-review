# wzx (PA3153, G3XD19) notes

## Literature

No deep-research provider was available. Full texts cached for PMID:20824106, PMID:22554073 and
PMID:24023388; abstracts only for PMID:9922263 and PMID:8606190.

- Integral IM protein [source: PMID:20824106 "requiring the integral inner membrane proteins Wzx (O-antigen [O-Ag] flippase), Wzy (O-Ag polymerase), and WaaL (O-Ag ligase)"]; topology resolved into cytoplasmic, TM and
  periplasmic regions [source: PMID:20824106 "allowed for the assignment of specific regions of the proteins to cytoplasmic, transmembrane (TM), or periplasmic loci"].
- Proton-coupled antiport [source: PMID:24023388 "allow for the first H(+)-dependent antiport mechanism to be proposed for lipid-linked oligosaccharide translocation across the bacterial IM"].
- Mutants lose B-band LPS [source: PMID:9922263 "led in both cases to the loss of B-band lipopolysaccharide (LPS) O-antigen production"].

## PseudoCAP IBA-seed assessment

| PTN node | node term | n_seeds | leaf IBAs | seed annotation (term, evidence, PMID) | verdict | rationale | other seeds | IBD stands without this seed? |
|---|---|---|---|---|---|---|---|---|
| PTN001250140 | GO:0005886 plasma membrane | 5 | 101 (33 taxa) | GO:0005886, IDA, PMID:24023388 (PseudoCAP) | SOUND | Full text: membrane-fraction recovery of the overexpressed fusion; IM topology shown in PMID:20824106. | E. coli P0AAA7, P37746, P77377, Q46841 | Yes. |
| PTN001250140 | GO:0005886 plasma membrane | 5 | 101 (33 taxa) | GO:0098567 periplasmic side of plasma membrane, IDA, PMID:20824106 (PseudoCAP) | WRONG | Full text: Wzx is a 12-TM integral protein with loops on both sides, not a periplasmic-face protein. PSEUDOCAP WRONG_TERM defect, CONFIRMED. | as above | Yes, on the sound GO:0005886 seed and four E. coli seeds; no GO_CENTRAL defect. |

Consistent with the pmpM review (tier 2), where a periplasmic-side row on a polytopic transporter was
also judged WRONG.

## Other decisions

- GO:0009276 Gram-negative cell wall (PseudoCAP IDA, PMID:9922263): REMOVE, PSEUDOCAP WRONG_TERM,
  PROBABLE (abstract only; independent topology data place Wzx in the IM).
- GO:0016020 membrane: MODIFY to GO:0005886.
- GO:0015774 polysaccharide transport (ISS) and GO:0055085 (IEA): MODIFY to GO:0034203 glycolipid
  translocation (Wzx flips single lipid-linked repeat units).
- GO:0043165 outer membrane assembly: KEEP_AS_NON_CORE.
- GO:0015297 antiporter activity: ACCEPT; no proton-coupled flippase term exists (floppase terms are
  ATP-driven). Raised as a suggested question.
- Consistent with Q9HTB8 (wzm): plasma membrane accepted, generic membrane modified to plasma membrane,
  O antigen biosynthesis accepted.

## 2026-12-25: re-review of REMOVE actions

- `GO:0098567 periplasmic side of plasma membrane` (IDA, PMID:20824106, PseudoCAP) is now KEEP_AS_NON_CORE, not REMOVE, and the WRONG_TERM source defect on the row was withdrawn. The removal read the term as one for proteins that sit on the periplasmic face. GO defines it more widely: "The leaflet of the plasma membrane that faces the periplasm, including any protein embedded in, attached to, or peripherally associated with it." (GO:0098567, local GO database, read on 2026-12-24). A polytopic protein with periplasmic loops is covered, and the paper maps such loops [source: PMID:20824106 "The N and C termini of the O-Ag flippase were revealed to be localized in the cytoplasm, with 12 TMS in between (Fig. 1). Three relatively large periplasmic loops flanked by the first six TMS were identified."]. The location is non-core because Wzx spans the bilayer and its flippase function is annotated to plasma membrane from PMID:24023388.
- Consistency. The identical PseudoCAP row from the same paper on WaaL (PA4999) is KEEP_AS_NON_CORE. Rows on the same term from other papers are ACCEPT on the two chain-length regulators, Wzz (PA3160) and Wzz2 (PA0938).
- The seed table above gives this row the verdict WRONG, and the sentence under it ties that verdict to the pmpM review. By the PseudoCAP project's definition of the verdicts the seed is SOUND for the plasma membrane IBD at PTN001250140: GO:0098567 is part of GO:0005886 (through external side of plasma membrane), and the topology map shows the protein in that membrane. The table is left as written, and this entry supersedes its verdict for this row. In the pmpM review the same term is now MARK_AS_OVER_ANNOTATED, because that paper has no topology data; see the pmpM notes of this date.
- The PseudoCAP defect reports under `projects/PSEUDOCAP/defects/` are generated files and were not regenerated, so they list the withdrawn defect until their next regeneration.
