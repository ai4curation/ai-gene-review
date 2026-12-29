# SLC26A5 (human) curation notes

Curated 2026-12-25 as part of a review of prestin across species and of PANTHER family PTHR11814.

## What the protein does

Prestin is the motor of cochlear outer hair cells. It is built like an SLC26 anion transporter, with 14 transmembrane segments and a cytoplasmic STAS domain
in a domain-swapped dimer, but it converts membrane voltage directly into a change in the area it occupies in the membrane. The packed array of molecules in the lateral wall shortens
the cell on depolarization and lengthens it on hyperpolarization, amplifying sound-evoked vibration.

Biallelic loss of function causes DFNB61. The original human variant (IVS2-2A>G) is doubtful: it was found about as often in controls as in cases
[PMID:16086836 "These data suggest that the IVS2-2A>G variant may not occur more frequently in hearing impaired subjects than in controls"]. Later variants have been demonstrated
in mouse models [PMID:38431907 "This is the first functional study reporting pathogenic SLC26A5 variants"], and population-scale sequencing supports the gene
[PMID:35661827 "These include associations with two genes (GJB2 and SLC26A5) that cause recessive hearing loss"].

## Evidence read

- Knockout and knock-in mice: [PMID:12239568 "targeted deletion of prestin in mice results in loss of outer hair cell electromotility in vitro and a 40-60 dB loss of cochlear sensitivity in vivo"],
  and a knock-in with normal cell mechanics but diminished prestin function [PMID:18466744 "prestin-based electromotility is required for cochlear amplification"].
- Transport, tested directly across species: [PMID:17442754 "these prestin orthologs, but not mammalian prestin, generate robust transport currents in the presence of the divalent anions sulfate or oxalate"]
  and [PMID:21047933 "The platypus and gerbil prestins retained little transporter function compared with robust anion transport capacities in the zebrafish and chicken orthologs"].
- Against that, radiolabel uptake found residual transport: [PMID:19383462 "The prestin-dependent uptake of both these anions was twofold that of cells transfected with vector alone"],
  and weak exchange was measured directly: [PMID:22890707 "prestin can act as a weak Cl(-)/HCO(3)(-) antiporter"]. The review treats the ancestral cargoes as lost or vestigial, not as functions.
- Structures: human [PMID:34390643], dolphin in six states [PMID:34695838], gerbil [PMID:35022426], and membrane-thickness dependence [PMID:43231551].
- Human disease evidence re-read in full: PMID:12719379 (the original DFNB61 paper), PMID:16086836 (control frequencies), PMID:38431907 and PMID:40555520 (mouse models of human variants),
  PMID:35661827 (population scale), PMID:42387562 and PMID:24164807 (further families).

## Decisions on existing annotations

- The sulfate rows (IBA, IEA) are removed: sulfate transport is ancestral in this family and was lost on the mammalian branch. The IBA node placement is sound for the family;
  what is missing is a loss at PANTHER:PTN000212082 (Mammalia). This is recorded in the family review as the change PAINT should make.
- Oxalate rows are marked as over-annotated rather than removed, because the radiolabel result is real and electroneutral transport would be invisible to the patch-clamp assay.
- The chloride/bicarbonate rows are kept as non-core: weak exchange is directly demonstrated for mammalian prestin.
- Expression-response rows copied from rat (ischemia, salicylate, noise, potassium, thyroid hormone, cochlea development) are marked as over-annotated. They record that prestin levels
  change, which makes prestin a marker of the condition rather than a participant in the process.
- The MYH1 protein-binding row is modified to myosin heavy chain binding, which is what the co-immunoprecipitation shows.
- The hearing row is accepted, with a note that its cited variant is the weak one and that it is the sole seed for the tetrapod hearing assertion at PANTHER:PTN008527482.

## Open questions and upstream reports

- The molecular function is missing from GOA. GO created GO:0170085 voltage-driven motor activity in September 2026 with prestin as its example, but the term is not in the
  current GO release (2026-07-26, which stops at GO:0170075), so it is absent from this repository's ontology snapshot and no gene product carries it.
  The core function therefore cites the released parent GO:0031992 energy transducer activity and the precise term is proposed on an annotation row.

  **QuickGO lookup, 2026-12-29**, recorded because the term cannot be verified from anything in this repository and five reviews depend on it (NEW rows in human, mouse, MERUN
  and TURTR; `proposed_replacement_terms` in rat; a term assessment in `interpro/panther/PTHR11814/PTHR11814-review.yaml`). From
  `https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0170085/complete`:

  | Field | Value |
  |---|---|
  | id | GO:0170085 |
  | name | voltage-driven motor activity |
  | aspect | molecular_function |
  | obsolete | false |
  | is_a parent | GO:0031992 energy transducer activity |
  | full is_a path | GO:0003674 → GO:0060089 molecular transducer activity → GO:0031992 energy transducer activity → GO:0170085 |
  | synonyms | electromechanical transducer activity; electromotility activity; voltage-sensitive motor activity |
  | term added | 2026-09-04 (the same history entry adds `is a GO:0031992`) |

  Its definition names the gene under review: "A motor activity that detects and converts a change in transmembrane electrical potential directly into mechanical force or a
  conformational change, without coupling to ATP hydrolysis, ion transport, or a proton-motive force. As an example, mammalian prestin converts voltage changes into outer hair
  cell movement which is required for sound amplification in the hearing organ."

  So the id is real and the aspect is right, and **GO:0031992 is confirmed as its released is_a ancestor**, which is what the five `core_functions` slots rest on. No fallback to
  `proposed_new_terms` plus an NTR replacement is needed. Which service answers depends on how recently it rebuilt: QuickGO's ontology service resolves the term, while OLS4
  (`/api/ontologies/go/terms?obo_id=GO:0170085`) and the GO API (`api.geneontology.org/api/ontology/term/GO:0170085`) both returned 404 on the same day. Treat those 404s as
  release lag in those services rather than as evidence against the term, and expect the id to validate here once the snapshot passes the September 2026 release.
- Source defects raised from these reviews: the InterPro2GO sulfate mapping (IPR018045) as applied to mammalian prestin; GOA's oxalate row on rat prestin, whose paper measures
  oxalate transport for chicken prestin; GOA's chloride-transport row on rat prestin, whose paper presents chloride as a bound voltage sensor; and several term choices
  (cell motility and cytoskeletal motor activity for electromotility, negative rather than positive regulation of KCNQ4).
- Suggested to GOA: re-key the DFNB61 evidence from IVS2-2A>G to the variants demonstrated in mouse models (W70X with R130S, A100T, P119S).
## Structure and sequence analysis

A reproducible analysis in `genes/human/SLC26A5/SLC26A5-bioinformatics/` asks what in the structure distinguishes the motor from the transporters. In short: the anion site is
the same in both, three positions in and beside it separate mammalian from non-mammalian prestin (P136, F101, L93), and prestin expands in the middle and cytoplasmic half of the
membrane while pendrin trades area between the two leaflets. The same analysis rejects PANTHER's placement of SLC26A7 inside the prestin clade.
See `file:human/SLC26A5/SLC26A5-bioinformatics/RESULTS.md`.