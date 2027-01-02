# Slc26a5 (mouse) curation notes

Curated 2026-12-25 as part of a review of prestin across species and of PANTHER family PTHR11814.

## What the protein does

Mouse prestin is the motor of cochlear outer hair cells and supplies the genetic evidence for the whole field: without it, electromotility is absent and thresholds rise by 40 to 60 dB,
with half the motility and a measurable threshold shift in heterozygotes. Outer hair cells are lost later, after thresholds have already risen
[source: PMID:15207913 "Our results demonstrate that the absence of prestin, not hair-cell loss, is the primary cause of high-frequency hearing threshold elevation in prestin-/- and +/- mice"].

## Evidence read

- Knockout and knock-in mice: [source: PMID:12239568 "targeted deletion of prestin in mice results in loss of outer hair cell electromotility in vitro and a 40-60 dB loss of cochlear sensitivity in vivo"],
  and a knock-in with normal cell mechanics but diminished prestin function [source: PMID:18466744 "prestin-based electromotility is required for cochlear amplification"].
- Transport, tested directly across species: [source: PMID:17442754 "these prestin orthologs, but not mammalian prestin, generate robust transport currents in the presence of the divalent anions sulfate or oxalate"]
  and [source: PMID:21047933 "The platypus and gerbil prestins retained little transporter function compared with robust anion transport capacities in the zebrafish and chicken orthologs"].
- Against that, radiolabel uptake found residual transport: [source: PMID:19383462 "The prestin-dependent uptake of both these anions was twofold that of cells transfected with vector alone"],
  and weak exchange was measured directly: [source: PMID:22890707 "prestin can act as a weak Cl(-)/HCO(3)(-) antiporter"]. The review treats the ancestral cargoes as lost or vestigial, not as functions.
- Structures: human [PMID:34390643], dolphin in six states [PMID:34695838], gerbil [PMID:35022426], and membrane-thickness dependence [PMID:43231551].
- Mouse-specific: PMID:15207913 (thresholds precede hair cell loss), PMID:23029017 (normal low-frequency hearing with 34% charge density), PMID:40555520 and PMID:38431907
  (knock-in models of human variants), PMID:12584604 (lateral membrane localization), PMID:18796539 (cortical lattice), PMID:25748314 (SPAG6).

## Decisions on existing annotations

- Sulfate rows removed, oxalate rows marked as over-annotated, chloride/bicarbonate kept as non-core, as for human.
- The spectrin binding row is marked as over-annotated: the cited paper states that betaV spectrin does not bind prestin directly and associates only when cochlear lysate is added.
- Both bare protein-binding rows are removed as uninformative, which does not dispute the interactions.
- The ISO rows copied from rat expression studies are marked as over-annotated with propagation metadata naming the rat source.

## Open questions and upstream reports

- The molecular function is missing from GOA. GO created GO:0170085 voltage-driven motor activity in September 2026 with prestin as its example, but the term is not in the
  current GO release (2026-07-26, which stops at GO:0170075), so it is absent from this repository's ontology snapshot and no gene product carries it.
  The core function therefore cites the released parent GO:0031992 energy transducer activity and the precise term is proposed on an annotation row.
  The term was verified against QuickGO on 2026-12-29 and confirmed live, molecular_function, `is_a` GO:0031992; the full lookup (name, aspect, parents, synonyms, creation date,
  definition, and which services still return 404) is recorded once in `genes/human/SLC26A5/SLC26A5-notes.md` under "Open questions and upstream reports".
- Source defects raised from these reviews: the InterPro2GO sulfate mapping (IPR018045) as applied to mammalian prestin; GOA's oxalate row on rat prestin, whose paper measures
  oxalate transport for chicken prestin; GOA's chloride-transport row on rat prestin, whose paper presents chloride as a bound voltage sensor; and several term choices
  (cell motility and cytoskeletal motor activity for electromotility, negative rather than positive regulation of KCNQ4).
