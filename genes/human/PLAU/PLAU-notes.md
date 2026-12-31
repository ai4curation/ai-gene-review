# PLAU (urokinase-type plasminogen activator, uPA) — curation notes

Human PLAU, UniProtKB:P00749. Fibrinolysis batch of the RGD_PATHWAY_ONTOLOGY campaign,
with PLG, PLAT, SERPINE1 and SERPINF2.

## Deep research

Same as the rest of the batch: `--provider perplexity` is gone, and the committed
`PLAU-deep-research-asta.md` is off-topic retrieval against the research template's own
prompt text (19 citations to generic annotation tooling, six mentions of "urokinase" in
53 KB, no synthesis step). Marked `relevance: NONE`; research below is by hand.

## Core function, and how it differs from tPA

uPA and tPA catalyse the same reaction — [source: file:human/PLAU/PLAU-uniprot.txt "Serine protease that cleaves the inactive precursor plasminogen at a specific Arg-Val peptide bond, converting it into active plasmin"] — but they are localised by different means, and that is the whole
functional difference between them. tPA is targeted by fibrin. uPA is targeted by a
receptor: [source: file:human/PLAU/PLAU-uniprot.txt "Secreted as an inactive zymogen, it is recruited and activated at the cell surface through interaction with the urokinase plasminogen activator receptor (uPAR). Cell-surface activation enables localized, plasmin-dependent pericellular proteolysis, regulating extracellular matrix degradation in cell migration and tissue remodeling"].

So uPA's core location is the cell surface, not the clot, and its core process is
pericellular matrix proteolysis rather than clot lysis. The review follows this: the
`GO:0009986` cell surface and `GO:0009897` external side rows are accepted as core
locations, and `GO:0042730` fibrinolysis is kept as **non-core**. That is a deliberate
contrast with the PLAT review in the same batch, where fibrinolysis is core. UniProt
supports it: uPA's contribution to clot clearance is flagged by similarity only, while
its pericellular role carries `ECO:0000269` experimental support —
[source: file:human/PLAU/PLAU-uniprot.txt "Also contributes to fibrinolysis and blood clot clearance by promoting plasmin generation (By similarity)"].

uPA is also a receptor ligand in its own right, which is recorded as a second core
function: binding uPAR is not incidental to the protease activity, it is what puts the
protease where it works.

## The ComplexPortal propagation, and why it is right here but not for two rows

PLAT's review found ComplexPortal propagating a complex's process terms to its
components, and judged that deliberate practice rather than error. PLAU received the same
treatment — six NAS rows, all assigned on 2025-01-27 — and comparing the two genes shows
when the practice works and when it inverts the gene's role.

| term | reference | complex implied | verdict |
|---|---|---|---|
| `GO:0010755` regulation of plasminogen activation | PMID:3920216 | uPA–uPAR | kept |
| `GO:0051917` regulation of fibrinolysis | PMID:3920216 | uPA–uPAR | kept |
| `GO:0038195` urokinase plasminogen activator signaling pathway | PMID:3920216 | uPA–uPAR | kept |
| `GO:0009897` external side of plasma membrane | PMID:1689240 | uPA–uPAR | kept |
| `GO:0010757` negative regulation of plasminogen activation | PMID:8508955 | uPA–PAI-1 | over-annotated, CHECK |
| `GO:0051918` negative regulation of fibrinolysis | PMID:8508955 | uPA–PAI-1 | over-annotated, CHECK |

The first four come from an **activating** complex, in which uPA is the active partner:
uPAR recruits it and the complex does regulate plasminogen activation, so propagating
those terms to uPA is correct, and the uPAR cloning paper (PMID:1689240) genuinely places
the receptor-bound enzyme on the external face of the plasma membrane.

The last two come from an **inhibitory** complex, uPA–PAI-1, and are the same two terms,
from the same reference (PMID:8508955), that PLAT carries for the same reason. Here uPA is
the component being inhibited; the negative regulation is PAI-1's doing. Propagating the
complex's inhibitory process to its target reverses the gene's role and would support the
reading that uPA suppresses fibrinolysis, which is the opposite of what it does.

That contrast is the substance of the `CHECK` query raised against ComplexPortal on both
genes: the propagation rule appears not to distinguish an activating complex from an
inhibitory one, and only in the second case does it invert the component's role. Noting
it on two genes at once is stronger than on either alone, because the same two term ids
and the same reference produce the problem both times. PMID:8508955 is in any case a
phage-display methods paper on PAI-1, thin support for a process term on any gene.

## Other rows

- **`GO:0033628` is obsolete** ("obsolete regulation of cell adhesion mediated by
  integrin"), carried by an IDA and an IBA, so it is marked over-annotated: GO has retired
  the class and cannot act on a request about it. Worth recording that its reference,
  PMID:8837777, is titled "The serpin PAI-1 inhibits cell migration by blocking integrin
  alpha V beta [3 binding to vitronectin]" — another PAI-1 paper, and the entity that
  blocks integrin binding is PAI-1. I have **not** claimed a wrong gene here: uPA and uPAR
  are themselves part of the vitronectin-binding story, the full text may well assay them,
  and the project's rule is that a paralog- or partner-foregrounding title supports a query
  at most. The obsolescence decides the action; the attribution question is left open.
- **`GO:0006508` proteolysis** is marked too general: `GO:0031639` plasminogen activation
  is asserted here and is a descendant of it (checked). Same call as PLAT, opposite to PLG,
  for the reason given in those notes.
- **`GO:0007165` signal transduction** is likewise too general: `GO:0038195` uPA signaling
  pathway is asserted and is a descendant (checked).
- The neutrophil granule rows (`GO:0070821` tertiary granule membrane, `GO:0035579`
  specific granule membrane) and `GO:0005925` focal adhesion are kept as non-core: real
  pools of the protein, but the activity is exerted at the cell surface after secretion.
- The migration and adhesion regulation rows (`GO:0030335`, `GO:0030155`, `GO:0014910`,
  `GO:2000097`, `GO:2001044`, `GO:0061041`, `GO:0006935`) are kept as non-core
  consequences of pericellular proteolysis rather than separate functions.
