# PLAT (tissue-type plasminogen activator, tPA) — curation notes

Human PLAT, UniProtKB:P00750. Fibrinolysis batch of the RGD_PATHWAY_ONTOLOGY campaign,
reviewed alongside PLG, PLAU, SERPINE1 and SERPINF2.

## Deep research

As for the rest of this batch, `--provider perplexity` is no longer available and the
asta output (`PLAT-deep-research-asta.md`, committed verbatim) is off-topic retrieval
against the research template's own prompt text: 19 citations to generic annotation
tooling, five mentions of "plasminogen activator" in 52 KB, and the provider states it
runs no synthesis step. Marked `relevance: NONE`; the research below is by hand.

## Core function

tPA is the fibrin-selective activator of plasminogen: [source: file:human/PLAT/PLAT-uniprot.txt "Converts the abundant, but inactive, zymogen plasminogen to plasmin by hydrolyzing a single Arg-Val bond in plasminogen"], EC 3.4.21.68, [source: file:human/PLAT/PLAT-uniprot.txt "Reaction=Specific cleavage of Arg-|-Val bond in plasminogen to form plasmin."]. It is a secreted heterodimer of chains
A and B held by a disulfide bond, and its activation of plasminogen is accelerated by
fibrin, which is what makes clot lysis local. UniProt also records a block-to-polyspermy
role in the zona reaction, by similarity only (`ECO:0000250|UniProtKB:P19637`).

On the participation test tPA plainly performs work in fibrinolysis — it makes the
protease that does the cleaving — so `GO:0031639` plasminogen activation is the core
process and `GO:0042730` fibrinolysis is correctly carried as well.

## Four rows that belong to PAI-1, in two different ways

PLG's review found regulatory terms sitting on the regulated protein rather than the
regulator. PLAT shows the same inversion in a sharper form, because tPA has one dominant
inhibitor, SERPINE1 (PAI-1), and four rows carry PAI-1's properties. They split into two
groups that need opposite treatments, which is the point worth recording. A fifth row that
the first version of this review put in the same bucket turned out to be a correct negated
annotation, and is dealt with below.

### Deliberate complex-to-component propagation — a query, not a correction

Three rows were all assigned by ComplexPortal on the same day, 2024-10-21:

| term | qualifier | evidence | reference |
|---|---|---|---|
| `GO:0097180` serine protease inhibitor complex | `part_of` | IPI | PMID:26324706 |
| `GO:0010757` negative regulation of plasminogen activation | `involved_in` | NAS | PMID:8508955 |
| `GO:0051918` negative regulation of fibrinolysis | `involved_in` | NAS | PMID:8508955 |

The first row is the tPA–PAI-1 Michaelis complex itself (PMID:26324706 is "Crystal
Structure of the Michaelis Complex between Tissue-type Plasminogen [activator and
PAI-1]"), and the other two are that complex's process terms. SERPINE1 carries both NAS
rows identically (`SERPINE1 GO:0010757 NAS PMID:8508955 ComplexPortal`, `SERPINE1
GO:0051918 NAS PMID:8508955 ComplexPortal`). Same day, same reference, complex membership
added together with the complex's processes to both components: this is a deliberate
propagation practice, not a slip, and CLAUDE.md is explicit that such a pattern is
evidence of practice rather than error.

Whether the practice is *right* here is a separate question, and the one I actually
record. The complex does negatively regulate fibrinolysis, but it does so because PAI-1
inactivates tPA; the inhibited enzyme performs none of that work. Annotating the target
of an inhibitory complex with the complex's inhibitory process reverses the gene's role,
and would license the conclusion that tPA suppresses fibrinolysis. So these rows are
marked over-annotated with a `CHECK` query to ComplexPortal, not removed, and not claimed
as a wrong gene product. PMID:8508955 is a phage-display methods paper on PAI-1
("Functional display of human plasminogen-activator inhibitor 1 (PAI-1) on phages"), which
is thin support for a process term on either gene.

### One BHF-UCL row that is a slip, and one that was my own error

**`GO:0031012` extracellular matrix, IDA, PMID:1632457 — the curator was right and I was wrong.**
The first version of these notes read this row as contradicting its own reference and asked
for its deletion. That was an inversion. The row is **negated**: GOA carries it as
`NOT|located_in` (`PLAT-goa.tsv` line 51), and the review file records `negated: true`. It
therefore asserts that tPA is *not* in the extracellular matrix, which is exactly what the
reference says: [source: PMID:1632457 "t-PA is present inside the cells, or at the cell surface, but is never associated with the extracellular matrix."]

BHF-UCL read that one sentence and made precisely the three rows it licenses — `located_in`
cytoplasm, `located_in` cell surface, and `NOT|located_in` extracellular matrix. Nothing was
dropped. The negative row is the most informative of the three, because it is the one that
distinguishes tPA from PAI-1, which carries the *positive* matrix row from the same paper, by
the same group, on the same day. Accepted, with no defect filed.

The error was mechanical rather than interpretive, which is the part worth recording: the
decision table that built this review was keyed on term id, evidence code and reference, and
never read the qualifier column or the `negated` field. It is the only NOT row across all
five genes in this batch, which is why nothing else caught it. A removal justified by "the
row contradicts its own reference" should always be checked against the qualifier first,
because a negated row is *supposed* to contradict the positive reading.

**`GO:0045861` negative regulation of proteolysis, IDA, PMID:1695900** puts the inhibitor's
role on its target. The paper is about PAI-1 and vitronectin and says so: [source: PMID:1695900 "In an attempt to alter the specificity of PAI-1 from an inhibitor of the fibrinolytic system to an inhibitor of coagulation"]. tPA does not negatively regulate proteolysis; it is the
proteolysis being regulated. `SERPINE1-goa.tsv` carries this term on two rows, and one of them
is the **identical** annotation from the **identical** reference by the **identical** group
(IDA, PMID:1695900, BHF-UCL), which is the criterion this batch uses for a confident
wrong-gene call, so the defect is `CONFIRMED`.

(An earlier version said SERPINE1 carried the term on five rows and that no row from this
reference appeared there. Both were wrong — the five-row count belongs to `GO:0010757`, and
the identical row does exist — and the second was the stated ground for downgrading the
confidence to `PROBABLE`. Corrected rather than quietly dropped, because the explanation
ships to BHF-UCL through `just export-source-defects`.)

The same group annotated tPA's `GO:0004252` from this paper the previous day, and that row is
correct and kept: the paper does assay tPA's activity, as the thing being inhibited.

## Terms kept at their own grain, and one checked asymmetry

`GO:0006508` proteolysis is marked too general **here**, because I checked and
`GO:0031639` plasminogen activation (asserted on five rows) *is* a descendant of it, so
nothing is lost. That is the opposite of the call in the PLG review, where the same term
was accepted because fibrinolysis, matrix disassembly and collagen catabolism are none of
them descendants of proteolysis. The two reviews differ because the ontology differs, not
because the reasoning does.

`GO:0031638` zymogen activation is kept at its own grain: it names a real mechanism rather
than leaving the defining question open, which is the line the 2026-11-14 ruling draws.

`GO:0005737` cytoplasm follows `projects/CYTOPLASM.md`: never accepted in a eukaryote.
`GO:0030141` secretory granule is asserted and is a descendant of cytoplasm with the same
`located_in` qualifier, so both cytoplasm rows are marked too general. Not `MODIFY`: the
IDA row's evidence is microscopy showing tPA "inside the cells", which does not resolve to
cytosol, and a secreted protein's intracellular pool is its secretory pathway rather than
the cytosol.

## Rows kept as non-core

The synaptic rows (`GO:0098978` glutamatergic synapse, `GO:0098685` Schaffer collateral-CA1
synapse, `GO:0099183` trans-synaptic signaling by BDNF) are all IEA and have no counterpart
in the UniProt record, which mentions neither BDNF nor synapses. The underlying biology —
tPA cleaving proBDNF to mature BDNF in the hippocampus — is real in the literature, so the
rows are kept as non-core rather than challenged, but nothing in this gene's curated record
or its cached publications supports them directly. The same applies to `GO:0048008` PDGF
receptor signaling (IBA; tPA activates PDGF-C, but the WITH seed MGI:97610 did not resolve
through QuickGO and I did not confirm it) and `GO:0014909` smooth muscle cell migration.
