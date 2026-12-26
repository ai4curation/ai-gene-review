# Xdh (mouse) review notes

Decisions worth a second look.

- **Pathway-level catabolic rows marked as over-annotation.** Eleven process terms
  (`GO:0006147` guanine, `GO:0006148` inosine, `GO:0006149` deoxyinosine, `GO:0006154`
  adenosine, `GO:0006157` deoxyadenosine, `GO:0006161` deoxyguanosine, `GO:0006196` AMP,
  `GO:0006204` IMP, `GO:0046038` GMP, `GO:0046055` dGMP, `GO:0046059` dAMP catabolic
  process) are all `MARK_AS_OVER_ANNOTATED`, matching the human XDH review on main. XOR
  catalyses only hypoxanthine to xanthine and xanthine to urate; every step that
  distinguishes these terms from those two reactions is another enzyme's. The informative
  rows (`GO:0009114`, `GO:0009115`) are accepted.

- **PMID:8064675 (preimplantation embryo survey) looks mis-keyed on nine rows.** Its
  abstract names the five enzymes assayed (HPRT, APRT, ADA, PNP, guanase) and states that
  xanthine oxidase activity was not detected. The activities are well supported for this
  gene elsewhere, so the rows are accepted and the reference is filed to MGI as a `CHECK`
  query (`WRONG_REFERENCE`, PROBABLE) on the `GO:0004855` row; only the abstract was read.

- **`GO:0016226` iron-sulfur cluster assembly removed.** PMID:17597094 shows XOR activity
  falling in frataxin-deleted tissue, i.e. XOR is a client of the assembly machinery and
  the assay readout, not a participant. Filed as a `WRONG_TERM` `CHECK` to MGI with
  `GO:0051537` as the candidate correction. Abstract-only, but the abstract states the
  direction, so the unread full text could not overturn it.

- **Peroxisome rows (IEA + two ISO).** `MARK_AS_OVER_ANNOTATED`, not `REMOVE`: the only
  positive evidence is cerium cytochemistry of rat liver cores (PMID:3443108), which
  localises hydrogen peroxide rather than protein, and immunoelectron microscopy with
  fractionation of the same tissue found no peroxisomal label (PMID:1619276). The human
  XDH review makes the same call.

- **`GO:0016529` sarcoplasmic reticulum kept as non-core, diverging from the human review**
  (which marks its IEA counterpart as over-annotation). Here the row is an IDA from a mouse
  cardiomyocyte fractionation (PMID:19800018), i.e. direct evidence in the reviewed species,
  so it is kept with a caveat that heart SR fractions carry cytosolic passengers.

- **`GO:0016491`, `GO:0046872`, `GO:0051536` marked `TOO_GENERAL`** under the 2026-11-14
  ruling, where the human review (pre-ruling) used `KEEP_AS_NON_CORE`. The specific terms
  that entail them are accepted on other rows.

- **`GO:0010044` response to aluminum ion left `UNDECIDED`**: an automated rat transfer whose
  donor publication is not cached and could not be retrieved.

- **PANTHER tree data is unreachable in this environment** (`just phylo` cannot run), so the
  three IBA rows (`GO:0004854`, `GO:0005576`, `GO:0009115`) are accepted or kept as non-core
  with no claim about node placement; each reason says the tree could not be checked.

- PMID:9607316 was newly cached as the primary evidence for the hypoxic nitrite reductase
  activity (`GO:0050421`), which reaches mouse only as a rat orthology transfer.
