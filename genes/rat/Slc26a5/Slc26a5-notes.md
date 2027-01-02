# Slc26a5 (rat) curation notes

Curated 2026-12-25 as part of a review of prestin across species and of PANTHER family PTHR11814.

## What the protein does

Rat prestin is the preparation in which the motor's speed and reciprocity were established: it generates force with constant amplitude and phase to at least 20 kHz, and mechanical
stimulation shifts its voltage dependence. Most of the mammalian transport measurements, and most of the expression-response annotations, also come from rat.

## Evidence read

- Knockout and knock-in mice: [source: PMID:12239568 "targeted deletion of prestin in mice results in loss of outer hair cell electromotility in vitro and a 40-60 dB loss of cochlear sensitivity in vivo"],
  and a knock-in with normal cell mechanics but diminished prestin function [source: PMID:18466744 "prestin-based electromotility is required for cochlear amplification"].
- Transport, tested directly across species: [source: PMID:17442754 "these prestin orthologs, but not mammalian prestin, generate robust transport currents in the presence of the divalent anions sulfate or oxalate"]
  and [source: PMID:21047933 "The platypus and gerbil prestins retained little transporter function compared with robust anion transport capacities in the zebrafish and chicken orthologs"].
- Against that, radiolabel uptake found residual transport: [source: PMID:19383462 "The prestin-dependent uptake of both these anions was twofold that of cells transfected with vector alone"],
  and weak exchange was measured directly: [source: PMID:22890707 "prestin can act as a weak Cl(-)/HCO(3)(-) antiporter"]. The review treats the ancestral cargoes as lost or vestigial, not as functions.
- Structures: human [PMID:34390643], dolphin in six states [PMID:34695838], gerbil [PMID:35022426], and membrane-thickness dependence [PMID:43231551].
- Rat-specific: PMID:11274441 (force to 20 kHz), PMID:11423665 (anions as voltage sensor), PMID:22890707 (weak chloride/bicarbonate exchange), PMID:22063625 (thiocyanate currents),
  PMID:12938672 (fructose uptake), PMID:15660259 (KCNQ4 co-expression), PMID:20525072 (immunogold along the basolateral wall), and the expression studies behind the IEP rows.

## Decisions on existing annotations

- Rat carries the rows that seed several PAINT assertions, so two are raised as queries to the source: the oxalate row (PMID:24710176, whose main text measures transport for chicken
  prestin and binding for rat) and the chloride row (PMID:11423665, whose abstract presents chloride as a bound voltage sensor). Neither full text was available, so both are
  recorded as CHECK rather than as confirmed defects, and neither row is removed.
- Cytoskeletal motor activity is modified to the new voltage-driven motor term: prestin is a motor but uses no ATP and is not cytoskeletal.
- Positive regulation of cell motility is modified to the electromotile response: GO defines cell motility as movement that translocates the cell, and outer hair cells stay in place.
- Fructose transport and positive regulation of cell size, both from one overexpression study, are marked as over-annotated; the second measures osmotic swelling used as a transport readout.
- Negative regulation of ion transport is marked as over-annotated, with a query on the sign: the reported shift of KCNQ4 activation to more negative voltages should increase the current.

## Open questions and upstream reports

- The molecular function is missing from GOA. GO created GO:0170085 voltage-driven motor activity in September 2026 with prestin as its example, but the term is not in the
  current GO release (2026-07-26, which stops at GO:0170075), so it is absent from this repository's ontology snapshot and no gene product carries it.
  The core function therefore cites the released parent GO:0031992 energy transducer activity and the precise term is proposed on an annotation row.
  The term was verified against QuickGO on 2026-12-29 and confirmed live, molecular_function, `is_a` GO:0031992; the full lookup (name, aspect, parents, synonyms, creation date,
  definition, and which services still return 404) is recorded once in `genes/human/SLC26A5/SLC26A5-notes.md` under "Open questions and upstream reports".
- Source defects raised from these reviews: the InterPro2GO sulfate mapping (IPR018045) as applied to mammalian prestin; GOA's oxalate row on rat prestin, whose paper measures
  oxalate transport for chicken prestin; GOA's chloride-transport row on rat prestin, whose paper presents chloride as a bound voltage sensor; and several term choices
  (cell motility and cytoskeletal motor activity for electromotility, negative rather than positive regulation of KCNQ4).
