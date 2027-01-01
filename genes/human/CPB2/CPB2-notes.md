# CPB2 (carboxypeptidase B2 / TAFI) — curation notes

Human CPB2, UniProtKB:Q96IY4. Fibrinolysis-surfaces batch of the RGD_PATHWAY_ONTOLOGY
campaign, with PLAUR, ANXA2, SERPINA5 and KLKB1. Continues the activation/inhibition axis
reviewed in PR #9649 (PLG, PLAT, PLAU, SERPINE1, SERPINF2).

## Deep research

`--provider perplexity` remains unavailable across this project. `--provider asta`
produced off-topic retrieval for all five genes of the previous batch, so this batch tried
`--provider openscientist` instead. That run failed outright — "All providers failed",
exit 1 — after about twenty minutes, so **no deep-research file exists for this gene** and
the research below is by hand from the UniProt record and QuickGO. (The provider does work
elsewhere in the corpus; 43 other genes have `-deep-research-openscientist.md` files.) No
file is named `-deep-research-*` here, per the rule that I must never write my own content
under that name.

## What the protein is

TAFI is the zinc metallocarboxypeptidase zymogen of plasma. Thrombin, and far more
efficiently the thrombin–thrombomodulin complex, cleaves it at Arg-324 to release the
active enzyme, which [source: file:human/CPB2/CPB2-uniprot.txt "Cleaves C-terminal arginine or lysine residues from biologically active peptides such as kinins or anaphylatoxins in the circulation thereby regulating their activities."] and, critically for this batch,
[source: file:human/CPB2/CPB2-uniprot.txt "Down-regulates fibrinolysis by removing C-terminal lysine residues from fibrin that has already been partially degraded by plasmin."] EC 3.4.17.20,
[source: file:human/CPB2/CPB2-uniprot.txt "Reaction=Release of C-terminal Arg and Lys from a polypeptide."], with
one catalytic zinc per subunit.

Two features make it the hinge between coagulation and fibrinolysis. First, its activator
is the thrombin–thrombomodulin complex, so the same complex that switches thrombin from
procoagulant to anticoagulant (through protein C) simultaneously switches on the brake on
clot lysis — THBD and PROC were reviewed earlier in this campaign. Second, the active
enzyme is self-limiting: [source: file:human/CPB2/CPB2-uniprot.txt "TAFI/CPB2 is unique among carboxypeptidases in that it spontaneously inactivates with a short half-life"], so its effect is a timed window
rather than a persistent state.

Mechanistically it belongs with this batch rather than with the activators. Plasminogen and
tPA bind fibrin through lysine-binding kringle sites, and plasmin's own early cleavages
*create* new C-terminal lysines, which recruit more plasminogen in a positive feedback
loop. TAFI removes exactly those residues. It is therefore the enzyme that destroys the
binding sites the rest of this batch is about — the same sites ANXA2–S100A10 and the uPAR
system present on the cell surface.

## The annotation finding: the direction is missing

CPB2 has **no experimental GO annotation at all** in human: 18 rows, all TAS, IEA, IBA or
HDA. And the only process terms it carries are `GO:0006508` proteolysis and `GO:0042730`
**fibrinolysis** — the latter by IEA (InterPro) and IBA (GO_Central). I confirmed this is
the complete picture rather than a query artefact: a QuickGO biological-process query for
Q96IY4 returns 6 rows, all accounted for.

So the gene whose curated function is to *down-regulate* fibrinolysis is annotated as
*participating in* it, and nothing in its annotations records the direction. On the
project's participation test, TAFI does none of the work of fibrinolysis: it does not
cleave fibrin, it removes the lysine residues that plasminogen needs in order to bind. The
two `GO:0042730` rows are therefore modified to `GO:0051918` negative regulation of
fibrinolysis.

**The rat orthologue settles it.** This is a comparator check run the way CLAUDE.md
requires, and it needed two attempts, which is worth recording:

- Querying QuickGO with `geneProductId=RGD:71035` — the seed named in the PAINT tree —
  returned `hits: None` and no results. Taken at face value that reads as "the rat
  orthologue has no fibrinolysis annotation", which would have been a clean, confident,
  entirely false absence. The error message says why: *"The 'Gene Product ID' parameter
  contains invalid values: RGD:71035"*. QuickGO does not accept RGD identifiers in that
  parameter at all.
- Re-run against the rat orthologue's UniProt accession, Q9EQV9, the same query returns 13
  biological-process rows — a positive result, so the comparison is trustworthy — and among
  them is **`GO:0051918` negative regulation of fibrinolysis by IDA (PMID:17002650)**,
  together with `GO:0010757` negative regulation of plasminogen activation by IMP.

The correctly-directed term therefore exists, on the one-to-one orthologue, by direct
assay. Human CPB2 lacks it.

**The propagation is sound; only the term is wrong.** `just phylo human CPB2` places the
`GO:0042730` IBA at PAINT node PTN002619304, a speciation node at Euteleostomi with 19
leaves, with CPB2 nine steps below it across no duplications, and its single seed resolved
to a one-to-one orthologue of CPB2 at 85% identity over 383 aligned columns. There is
nothing wrong with the inheritance — the rat enzyme really does act on fibrinolysis and
CPB2 really is its orthologue. What is wrong is that the inherited term says "participates
in" where the biology is "restrains". The rat orthologue carries `GO:0042730` too
(including by IMP), so the imprecision is upstream of the propagation rather than
introduced by it, which is why the defect is recorded against the term choice and not
against PAINT's node placement.

## A gap left as a question, not an annotation

The rat orthologue also carries `GO:0010757` negative regulation of plasminogen activation
by IMP, and human CPB2 does not. The mechanism would support it: removing the C-terminal
lysines reduces plasminogen binding and therefore its activation. I have **not** proposed
it as a `NEW` row. The human curated evidence (PubMed:10574983) establishes lysine removal
from fibrin and the down-regulation of fibrinolysis, which `GO:0051918` states exactly;
reaching `GO:0010757` from it takes one further inferential step, and the project's rule is
to use `NEW` conservatively. Recorded as a `suggested_questions` entry instead.

## Other rows

- `GO:0004180` carboxypeptidase activity (IEA) is the genus of `GO:0004181`
  metallocarboxypeptidase activity, which is asserted on four rows. Kept at its own grain
  rather than relabelled: it names a real mechanism rather than leaving the defining
  question open, which is the line the 2026-11-14 ruling draws.
- `GO:0008270` zinc ion binding (IEA) is accepted rather than treated as generic metal
  binding: the zinc is catalytic, and UniProt records one ion per subunit with experimental
  support.
- `GO:0006508` proteolysis is accepted, not marked too general. I checked: `GO:0051918` is
  not a descendant of it, and neither is anything else this review asserts, so nothing
  entails it. The same check gave the opposite answer for PLAT and PLAU in the previous
  batch, where plasminogen activation *is* a descendant of proteolysis.
