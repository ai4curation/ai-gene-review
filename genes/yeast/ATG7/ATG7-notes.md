## 2026-10-01 live-GOA and IBA refresh

- Refreshed ATG7 against current GOA. The live export now has 56 physical rows.
  The review keeps two stale exact rows as `retired: true`: the old
  `GO:0006914 autophagy` keyword IEA and the old `GO:0015031 protein transport`
  keyword IEA.
- Rechecked PTHR10953 PAINT. The current PAINT export has nine live IBD
  assertions for ATG7: broad root calls at `PTN000102039` and `PTN000102040`,
  and seven ATG7-clade calls at `PTN000102341` covering phagophore assembly
  site localization, Atg8/Atg12 activating enzyme activities, autophagosome
  assembly, mitophagy, cellular response to nitrogen starvation, and piecemeal
  microautophagy of the nucleus. All nine remain biologically sound for the
  conserved Atg7 E1-like enzyme.
- Resolved the nine newly seeded live rows. All are exact-partner
  `GO:0005515 protein binding` splits from `PMID:10688190`, `PMID:12965207`,
  `PMID:18719252`, `PMID:22056771`, and `PMID:23142976`; eight rows to the
  yeast E2s Atg3 and Atg10 were modified to `GO:0044390 ubiquitin-like protein
  conjugating enzyme binding`, while the human MAP1LC3B cross-species row was
  removed because it does not support a physiological yeast molecular function.
- Searched for 2025-2026 ATG7 literature and cached `PMID:42141163`, a 2026
  full-text Commun Biol paper showing that the N termini of yeast Atg8 and
  Atg12 tune selective transfer through Atg7. This refines the Atg7 substrate
  discrimination mechanism but does not require a new GO annotation.
- Follow-up on PR 3721 repointed the seven Atg8 `protein binding` MODIFY rows
  from the erroneous `GO:0061664` Pup-ligase identifier to `GO:0032182
  ubiquitin-like protein binding`. A live QuickGO check showed that
  `GO:0097632` was renamed to `extrinsic component of phagophore membrane` on
  2026-08-21 and moved under `GO:7770114 phagophore membrane`, so the row now
  keeps the UniProt IDA instead of weakening it to `GO:0000407`.

The refreshed review has 58 total rows: 56 current GOA rows and 2 retired
historical rows. Final action counts are 31 ACCEPT, 4 REMOVE, 21 MODIFY,
1 KEEP_AS_NON_CORE, and 1 MARK_AS_OVER_ANNOTATED.

## 2026-12-08: PR 3721 review follow-up (second round)

Addressed the blocking items from the second `ai4c-reviewer` round on PR 3721.
`just validate yeast ATG7` was failing on this branch despite the inventory's
`PASS` claim; four of its errors were exactly the evidence-layer problems the
review described.

- **Replaced 35 `supporting_text` quotes that were the paper's own title with
  real content quotes.** Two of them were hard validation errors, because they
  had been lifted from the bibliographic header line and carried its date
  fragment (`Aug 21. High-quality binary protein interaction map...` for
  `PMID:18719252`, `2008 Aug 13. Piecemeal microautophagy...` for
  `PMID:18701704`), so they matched neither the cached title nor the body. The
  rest validated only because the fetched title counts as checkable text, which
  is why they were invisible to validation while still evidencing nothing. Each
  row now quotes a statement that bears on its own term, e.g.
  [PMID:10233150 "Mutational analyses of Apg7p suggested that Cys507 of Apg7p is
  an active site cysteine and that both the ATP-binding domain and the cysteine
  residue are essential for the conjugation of Apg7p with Apg12p to form the
  Apg12p-Apg5p conjugate."] for `GO:0019778`, [PMID:10233148 "The subcellular
  localization of Apg7p fused to green fluorescent protein (GFP) indicates that a
  subpopulation of Apg7pGFP becomes membrane associated in an Apg12p-dependent
  manner."] for `GO:0016020`, and [PMID:18701704 "Electron microscopy of arrested
  PMN structures in atg7, atg8, and atg9 mutant cells suggests that
  NV-junction-associated micronuclei may normally be released from the nucleus
  before their complete enclosure by the vacuole membrane."] for `GO:0034727`.
  Where the cached record is abstract-only and belongs to a proteome-wide or
  interactome-wide study that never names Atg7 (`PMID:10688190`,
  `PMID:18719252`, `PMID:26928762`, `PMID:30358795`, `PMID:14576278`,
  `PMID:16823961`), the quote now states what the assay was rather than
  restating the title, since that is the whole of what the row rests on.
- **Fixed the two paraphrased deep-research quotes** (an existing_annotation and
  a core function), which were the other two validation errors. The falcon file
  reads "then transfers Atg12 **to Atg10 for eventual** Atg12-Atg5 conjugation",
  not "and transfers Atg12 onward for".
- **Grounded both `core_functions` in primary literature** instead of the falcon
  summary alone: `PMID:10233150` for the Atg12 arm, `PMID:11100732` and
  `PMID:15277523` for the Atg8 arm.
- **Gave the two arms one shared process set.** The Atg12-Atg5/Atg16 conjugate
  the Atg12 arm makes *is* the non-canonical E3 for Atg8-PE
  [PMID:42141163 "The resulting Atg12–Atg5/ATG12–ATG5 conjugate noncovalently
  bound to Atg16/ATG16L1 operates as a non-canonical E3 enzyme in the conjugation
  system for Atg8/ATG8 proteins"], so both activities are required for
  macroautophagy, the Cvt pathway, autophagosome assembly, mitophagy and PMN.
  The previous partition implied separable dependencies that do not exist. Each
  arm keeps its own conjugation-chemistry term (`GO:0032446` for Atg12,
  `GO:0061739` for Atg8).
- **`GO:0016237` microautophagy is no longer MARK_AS_OVER_ANNOTATED.** A QuickGO
  `is_a`/`part_of` ancestor query on `GO:0034727` returns `GO:0016237` (with
  `GO:0016236` and `GO:0006914`), so the parent is entailed by the two accepted
  `GO:0034727` rows: redundant, not wrong. Its own evidence is a generic ARBA
  rule that supports no deeper term, so it is not MODIFY either. Recorded as
  KEEP_AS_NON_CORE, which is the nearest action in this branch's schema;
  `TOO_GENERAL` is the preferred action under current `main` and should be used
  once the branch catches up.
- **`GO:0015031` protein transport changed from REMOVE to KEEP_AS_NON_CORE** for
  the same reason: `GO:0032258` is its descendant and is accepted on two IMP
  rows, and the Cvt pathway really does transport Ape1. The row is already
  retired from current GOA.
- **The two propagated `GO:0005737` cytoplasm rows changed from ACCEPT to
  KEEP_AS_NON_CORE**, per `projects/CYTOPLASM.md`: the review already asserts
  cytosol and the phagophore assembly site, which entail cytoplasm, and a
  propagated row stops at cytoplasm by construction so it is never MODIFY.
- **Fixed the garbled final clause of `description`**, which claimed catalytic
  activity is a prerequisite for ATP binding.

Row counts after this pass: 58 total (56 current GOA rows, 2 retired), with
29 ACCEPT, 21 MODIFY, 5 KEEP_AS_NON_CORE and 3 REMOVE.

Not addressed, and left for a curator. The remaining `just validate` error is
the strict NCBITaxon label check (`Saccharomyces cerevisiae S288C` for
NCBITaxon:559292); it fires identically on untouched yeast reviews such as
`genes/yeast/ACL4`, and 219 of 224 yeast reviews use the short label, so fixing
it here would diverge from the corpus rather than from a defect. The reviewer's
`GO:0008270` zinc suggestion is partly taken up — the row now quotes the paper's
own statement that the zinc proteome was identified "using a bioinformatics
analysis that combined global domain searches with local motif searches", which
documents that the RCA rests on a domain/motif prediction, and the UniProt record
contains no zinc or metal-binding feature at all; whether that warrants
MARK_AS_OVER_ANNOTATED rather than KEEP_AS_NON_CORE is left as a judgement call.
