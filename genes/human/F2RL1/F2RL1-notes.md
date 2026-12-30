# F2RL1 (PAR2) — curation notes

Human F2RL1, UniProtKB:P55085. PAR-family batch of the RGD_PATHWAY_ONTOLOGY campaign. 120 GOA rows.
Research by hand.

## The thrombin receptor that isn't

PAR2 is the **one member of the family thrombin does not activate**. UniProt is unambiguous:
[source: file:human/F2RL1/F2RL1-uniprot.txt "FUNCTION: Receptor for trypsin and trypsin-like enzymes coupled to G proteins (PubMed:28445455)."]

Yet GOA gives it `GO:0015057` **thrombin-activated receptor activity** and `GO:0070493` thrombin-activated
receptor signaling pathway — both from the same InterPro2GO mapping (`GO_REF:0000002`). Both removed, with
a `WRONG_TERM` defect against INTERPRO at `CONFIRMED`.

The mechanism of the error is visible: a family signature cannot distinguish which protease activates a
given member, so it carries the majority's agonist to the minority. PAR1, PAR3 and PAR4 — all reviewed in
this same batch — are thrombin receptors and all three legitimately carry the term.

I checked what thrombin content this entry actually has rather than assuming: **seven mentions, not one of
them a functional statement.** One is the legacy AltName "Thrombin receptor-like 1" (given for sequence
similarity before the agonist was known); four are lines of cited paper titles, one of them about PAR2
transactivation by thrombin-cleaved PAR1 rather than by thrombin; one is the `DR GO` cross-reference
restating this very annotation, which is circular; and one is a `DR FunFam` line naming the structural
family "Coagulation factor 2 (thrombin) receptor". My first draft summarised these as "the AltName plus
paper titles", which undercounted — the cross-reference and the FunFam name are the two that matter most,
since each is a label derived from the same similarity the mapping rests on.

The `WITH/FROM` column names the signatures: **`IPR003912`** (Protease-activated receptor), the family-level
entry carried on the equivalent row of all four genes, and **`IPR002281`** (Protease-activated receptor 2),
which is PAR2-specific. I have not queried the InterPro2GO mapping file to see which carries the thrombin
term; the upstream request asks that, because a PAR2-specific signature mapping to a thrombin term would be
a sharper error than a family-level one.

PAR2 *can* be transactivated by the tethered ligand thrombin unmasks on PAR1 — real, and why the question
deserved checking — but that is activation by PAR1's tethered ligand, not by thrombin.

`GO:0001648` proteinase-activated receptor activity is the term the mapping should have used: it names what
the signature can establish without committing to an agonist it cannot distinguish. Accepted as the core
molecular function, since GO has no trypsin-activated receptor term.

## A correction I made to myself mid-review

I first marked `GO:0007596` blood coagulation as `MODIFY`, reasoning that PAR2 is not a thrombin receptor
and so has no part in the cascade. Then I found a row in this same review that contradicts me:
`GO:0030193` regulation of blood coagulation, by **IDA**, from BHF-UCL.

Checking rather than defending the first verdict, the link is real. PAR2 is activated by **factors VIIa and
Xa** in the tissue-factor complex, and tissue-factor induction downstream of PAR2 is reported. So it sits
both upstream and downstream of the cascade despite not being cleaved by thrombin. The term is true, just
peripheral — `KEEP_AS_NON_CORE`, not a correction.

The distinction that matters: an agonist is a *fact* about the gene, so the thrombin rows are wrong; a
pathway association is a matter of *degree*, so the coagulation row is merely non-core.

`GO:0030193` itself cites PMID:17848177, "Tissue factor induction by protease-activated receptor **1**
requires intact caveolin-enriched microdomains" — a title foregrounding the paralog. The project's rules
are explicit that this supports a query at most, never a REMOVE: the full text isn't cached, and a paper
framed on PAR1 routinely assays PAR2 alongside. Kept, with a `SUSPECTED` `CHECK` against the reference.

## The JNK trio

All three of `GO:0046328` (regulation), `GO:0046329` (negative) and `GO:0046330` (positive) regulation of
the JNK cascade, each by IDA, each from a **different paper** (PMID:16410250, PMID:19781631, PMID:11413129).
That is not a contradiction — a receptor can push a cascade either way depending on cell type and
co-stimulus, and three experiments giving three answers is what context dependence looks like. But it makes
the unsigned parent uninformative, so `GO:0046328` is `TOO_GENERAL` (`GO:0046330` verified as its
descendant).

## Other notes

`GO:0038023` signaling receptor activity is `TOO_GENERAL` here, where both `GO:0004930` and `GO:0001648`
are asserted — deliberately unlike PROCR in the previous batch, where `GO:0038023` was accepted as core
because no more specific term existed for that receptor.

Inflammation is PAR2's dominant physiology but is **not** put in `core_functions`: every inflammatory row
is non-core on the grounds that it is a consequence of signalling rather than the receptor's own activity,
and asserting inflammatory response as a core process would contradict that. `GO:0006954` is not annotated
to this gene at all.

The `GO:0007204` row's calcium evidence (PMID:10725339) is in the **Methods**, as the assay used to screen
clones for PAR2 expression — a sound IDA, but not findable in the abstract. Said so in the row.
