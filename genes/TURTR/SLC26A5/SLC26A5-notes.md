# SLC26A5 (TURTR) curation notes

Curated 2026-12-25 as part of a review of prestin across species and of PANTHER family PTHR11814.

## What the protein does

Dolphin prestin is the structural workhorse: six cryo-EM states captured compact and expanded conformations and linked movement of the voltage sensor to expansion at the membrane.
Its sequence carries substitutions convergent with echolocating bats [source: PMID:20129036 "Here we report that this gene has also undergone convergent amino acid substitutions in echolocating dolphins, which group with echolocating bats in a phylogenetic tree of Prestin"].

## Evidence read

- Structures: [PMID:34695838] in six states, [PMID:43231551] on membrane thickness, and the hydrogen-deuterium exchange comparison with SLC26A9
  [source: PMID:38054956 "These folding events upon anion binding are absent in SLC26A9, a non-electromotile transporter closely related to prestin"].
- Function in outer hair cells comes from mouse genetics (PMID:12239568); dolphin prestin itself has been studied in cell lines, detergent and nanodiscs.

## Decisions on existing annotations

- The electromotility row is accepted, with a note that the protein was studied in purified form and in transfected cells rather than in dolphin outer hair cells.
- The voltage-driven motor activity row is proposed from the same structural work.
- Sulfate rows removed. The generic transport rows (transmembrane transport) are marked as over-annotated rather than too general, because no transport of any kind has been measured
  for this protein and no specific transport term is asserted for it.
- Locations stay at plasma membrane: there is no dolphin outer hair cell localization study, so the lateral wall terms used for the rodent entries are not asserted here.

## Open questions and upstream reports

- The molecular function is missing from GOA. GO created GO:0170085 voltage-driven motor activity in September 2026 with prestin as its example, but the term is not in the
  current GO release (2026-07-26, which stops at GO:0170075), so it is absent from this repository's ontology snapshot and no gene product carries it.
  The core function therefore cites the released parent GO:0031992 energy transducer activity and the precise term is proposed on an annotation row.
  The term was verified against QuickGO on 2026-12-29 and confirmed live, molecular_function, `is_a` GO:0031992; the full lookup (name, aspect, parents, synonyms, creation date,
  definition, and which services still return 404) is recorded once in `genes/human/SLC26A5/SLC26A5-notes.md` under "Open questions and upstream reports".
- Source defects raised from these reviews: the InterPro2GO sulfate mapping (IPR018045) as applied to mammalian prestin; GOA's oxalate row on rat prestin, whose paper measures
  oxalate transport for chicken prestin; GOA's chloride-transport row on rat prestin, whose paper presents chloride as a bound voltage sensor; and several term choices
  (cell motility and cytoskeletal motor activity for electromotility, negative rather than positive regulation of KCNQ4).
