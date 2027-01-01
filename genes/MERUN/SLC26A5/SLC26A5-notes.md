# SLC26A5 (MERUN) curation notes

Curated 2026-12-25 as part of a review of prestin across species and of PANTHER family PTHR11814.

## What the protein does

Gerbil prestin is where the protein was discovered, as a transcript specific to outer hair cells whose expression gave kidney cells voltage-driven shape changes and nonlinear capacitance.
It is also one of the two proteins shown to have lost most ancestral transport activity.

## Evidence read

- The identifying paper: [source: PMID:10821263 "Voltage-induced shape changes can be elicited in cultured human kidney cells that express prestin"].
- Loss of transport in gerbil and platypus prestin: [source: PMID:21047933 "The platypus and gerbil prestins retained little transporter function compared with robust anion transport capacities in the zebrafish and chicken orthologs"].
- The gerbil cryo-EM structure (PMID:35022426) and the knockout evidence from mouse (PMID:12239568).

## Decisions on existing annotations

- The gerbil entry had no motor annotation at all. Two rows are proposed: the voltage-driven motor activity shown in the identifying paper, and the electromotile response,
  transferred from mouse by sequence similarity.
- Sulfate rows removed and chloride/bicarbonate kept as non-core, as for the other mammals; the gerbil-specific evidence for loss of transport is the stronger ground here.
- The ISS rows copied from rat prestin are judged on the same evidence as their rat sources.

## Open questions and upstream reports

- The molecular function is missing from GOA. GO created GO:0170085 voltage-driven motor activity in September 2026 with prestin as its example, but the term is not in the
  current GO release (2026-07-26, which stops at GO:0170075), so it is absent from this repository's ontology snapshot and no gene product carries it.
  The core function therefore cites the released parent GO:0031992 energy transducer activity and the precise term is proposed on an annotation row.
  The term was verified against QuickGO on 2026-12-29 and confirmed live, molecular_function, `is_a` GO:0031992; the full lookup (name, aspect, parents, synonyms, creation date,
  definition, and which services still return 404) is recorded once in `genes/human/SLC26A5/SLC26A5-notes.md` under "Open questions and upstream reports".
- Source defects raised from these reviews: the InterPro2GO sulfate mapping (IPR018045) as applied to mammalian prestin; GOA's oxalate row on rat prestin, whose paper measures
  oxalate transport for chicken prestin; GOA's chloride-transport row on rat prestin, whose paper presents chloride as a bound voltage sensor; and several term choices
  (cell motility and cytoskeletal motor activity for electromotility, negative rather than positive regulation of KCNQ4).
