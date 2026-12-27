# KCNQ1 curation notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on 2026-11-30, but neither provider was available in this runtime. This review is therefore based on the cached GOA rows, the UniProtKB entry, the GOA-seeded primary papers, Reactome summaries, and the PTHR47735 PAINT slice.

## Core function

KCNQ1/Kv7.1 is the pore-forming alpha subunit of voltage-gated potassium channels. In cardiomyocytes, KCNQ1 assembles with KCNE1 to form the slowly activating delayed rectifier I(Ks) current that contributes to action-potential repolarization; KCNQ1 also forms epithelial and vascular channels with other KCNE or Kv7 subunits. The original expression papers and mutant papers establish voltage-dependent K+ conductance in the human clone, and later work documents accessory-subunit modulation by KCNE1, KCNE2, KCNE3, KCNE4, KCNE5, and KCNQ5.

Several KCNQ1 biological-process rows are electronic mouse phenotype transfers. The channel directly participates in cardiac repolarization and can support epithelial K+ recycling for gastric, intestinal, and renal transport, but the available evidence does not make the KCNQ1 pore itself a direct executor of development, behavior, erythrocyte differentiation, insulin response, or cilium assembly.

## Family and propagation

PTHR47735 PAINT places the conserved voltage-gated potassium-channel complex, potassium-channel activity, and potassium transport assertions across the KCNQ/Kv7 clade. `just paint-losses human KCNQ1` reported no active IRD or IKR loss that needs to be recorded for this review; the cached tree did not leaf-match P51787 for a loss-lineage walk, so the IBA rows were judged against KCNQ1-specific evidence and the shared Kv7 family mechanism.

## Curation decisions

- Generic ion channel and membrane rows are treated as true parent terms that add no information beyond the accepted KCNQ1 voltage-gated potassium-channel and plasma-membrane rows.
- Bare `GO:0005515` protein-binding rows are removed under the project policy; removal does not deny the physical interaction, only the uninformative GO term.
- KCNQ1-to-KCNE and KCNQ1-to-KCNQ5 binding rows are kept as non-core because they capture accessory-subunit assembly, while rows that make KCNQ1 directly bind PKA or PP1 are overannotations of the AKAP9-scaffolded signaling complex.
- The imported-K+ row is removed as a directional over-propagation from the GO_REF:0000107 mouse projection. The KCNQ1 pore is supported as an outward, depolarization-activated K+ channel in the evidence that supports its export rows.

## 2026-12-27 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

KCNQ1 had 46 substantive negative verdicts (45 `MARK_AS_OVER_ANNOTATED` plus one `REMOVE`), and they
rested on two premises stated almost verbatim in every reason. Both are wrong.

### "X is not a direct KCNQ1 pore function"

Forty-four summaries say this. But a biological-process annotation never claims to be the molecular
function — `involved_in` says the gene product takes part in the process, and the molecular function
is recorded separately, as this review does on 21 accepted channel-activity rows. Requiring every
process term to be the pore function marks down the entire physiology of an ion channel, which is
exactly what happened: heart rate, cardiac conduction, inner ear development, iodide transport,
gastric function, insulin sensitivity, blood pressure, ciliogenesis — all marked over-annotated.

### "The GO_REF:0000107 projection transfers an ortholog or electronic context"

Checked against QuickGO: **all 29 terms projected from mouse Kcnq1 (`UniProtKB:P97414`) have an
experimental MGI donor row** — an IMP or an IDA from a targeted-mutation or localisation study — and
not one rests on another prediction. The donors are the classic *Kcnq1* mouse papers:

| claim | donor |
|---|---|
| inner ear morphogenesis / development / cochlea / auditory receptor cell | [PMID:11226272], [PMID:11120752], [PMID:15891643], [PMID:26084842] (gene-replacement **rescue**) |
| stomach development, gastric hyperplasia | [PMID:15385447], [PMID:11120752] |
| transport vesicle (IDA) | [PMID:23154976], parietal-cell trafficking |
| iodide transport | [PMID:22549510], "required for adequate thyroid I⁻ uptake" |
| glucose metabolism, response to insulin | [PMID:19369585], enhanced insulin sensitivity in the knockout |
| Na⁺ transport, Cl⁻ homeostasis | [PMID:11527966], tracheal basolateral KCNQ1/KCNE3 |
| K⁺ and Cl⁻ homeostasis | [PMID:16314573], "cellular K+ ions exit through KCNQ1 channel complexes" |
| blood pressure, corticosterone secretion | [PMID:17660684], vertigo-2J mutant |
| neuron projection, cell body, neuromuscular | [PMID:20368164], KCNQ1 in epilepsy and SUDEP |
| ciliary base, non-motile cilium assembly (IDA) | [PMID:26546361] |
| lumenal side of membrane (IDA) | [PMID:16901941], stria vascularis |

Thirty-one of these rows become `KEEP_AS_NON_CORE`, each with its donor paper named.

### The cardiac rows, and a comparator check that went against the review

`GO:0086091 regulation of heart rate by cardiac conduction` had been marked down although it is the
gene's defining claim — "positional cloning methods establish KVLQT1 as the chromosome 11-linked LQT1
gene responsible for the most common inherited cardiac arrhythmia" [PMID:8528244]. It is now
**ACCEPT**, beside the already-accepted ventricular and atrial repolarization rows, with its verified
ancestors `GO:0002027` and `GO:0008016` relabelled `TOO_GENERAL`.

For `GO:0060048 cardiac muscle contraction` the project's comparator check settled it the other way
from the review: the term has 67 human annotations, and the channels among them are **KCNH2, SCN5A,
SCN1B–SCN4B, KCNE5, RYR2, SLC8A1, ATP1A2, ATP1B1** — almost all by IMP, the same code as this row.
Annotating action-potential channels to cardiac contraction is a deliberate GO practice and KCNQ1 is
one of the cohort. At the finer `GO:0086003` the cohort is 13 rows, of which the only channel
subunits are **KCNQ1 and KCNE1, both NAS, from the same interaction paper** — a paired annotation,
not a slip. Both kept as non-core.

### Where the negative verdict survives

- **`GO:0008157` PP1 binding, `GO:0034236`/`GO:0034237` PKA subunit binding** — the paper says
  "betaAR modulation of I(KS) requires targeting of ... PKA and protein phosphatase 1 (PP1) to hKCNQ1
  **through the targeting protein yotiao**" [PMID:11799244]. The direct partner is the AKAP; an IDA
  for binding the kinase and phosphatase themselves over-reads an adaptor-assembled complex.
- **`GO:0071466` cellular response to xenobiotic** — the evidence is drug block of the channel
  ("clofilium ... substantially inhibits the current", [PMID:9108097]). That is a compound acting on
  the protein, the converse of the cell responding to it.
- **`GO:1901381` positive regulation of K⁺ transport** — in the IKs pair it is KCNE1 that augments
  KCNQ1, not the reverse [PMID:8900283]. `GO:0051049` is an ARBA row with the same inversion.
- **`GO:1990573` potassium ion import** — `REMOVE` stands. Kv7.1 is a depolarization-activated outward
  rectifier and its own donor paper describes K⁺ *exiting* through the channel; the direction is
  reversed. Recorded as a `WRONG_TERM` query against the mouse row too.
- **Five `GO:0005783` ER rows** — all now `MARK_AS_OVER_ANNOTATED`, including the one that had been
  kept. The evidence is a calcium switch in MDCK (canine) cells carrying the human channel
  [PMID:21228319]: a regulated transit state, not residence, which rule 7 of the organelle policy
  puts here. This also resolves a pre-existing action inconsistency on the term.
- **`GO:0030218` erythrocyte differentiation** — the only projection whose donor does not fit: the
  MGI IMP cites a paper on "KCNQ1-dependent transport in renal and gastrointestinal epithelia" with no
  erythrocyte content in the cached entry. Marked, with a `CHECK` query rather than a removal, since
  the entry is abstract-only and K⁺ channels do feature in red-cell volume regulation.
- **`GO:0007622` rhythmic behavior** — kept non-core, but with a `CHECK` query: the donor records that
  "Kcnq1 knockout mice were deaf and demonstrated circling behavior", which is vestibular, not rhythmic.

### Tooling note

One added quote was copied from truncated `grep` output and began mid-word ("ticipates in the
regulation of cell volume"). The scratch quote-checker uses a plain substring test and passed it;
`linkml-reference-validator` 0.9 rejected it on whole-word matching. Check quotes with the project
validator, not only with a substring helper.
