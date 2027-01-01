# ANXA2 (annexin A2) — curation notes

Human ANXA2, UniProtKB:P07355. Fibrinolysis-surfaces batch of the RGD_PATHWAY_ONTOLOGY
campaign. Included because the annexin A2–S100A10 tetramer is the endothelial plasminogen
receptor; its partner S100A10 was reviewed earlier in this campaign. 149 GOA rows, the
largest in the batch.

## Deep research

None available (perplexity unavailable project-wide, asta off-topic, openscientist failed
for this batch). Research by hand.

## Core function, and an honest caveat about why this gene is here

The defining activity is simple: [source: file:human/ANXA2/ANXA2-uniprot.txt "FUNCTION: Calcium-regulated membrane-binding protein whose affinity for calcium is greatly enhanced by anionic phospholipids. It binds two calcium ions with high affinity."] Almost everything else
annexin A2 does follows from aggregating and bridging anionic membranes when calcium rises —
exocytosis, endosomal and lysosomal dynamics, raft organisation, plasma-membrane repair.

The second core function is the one this batch cares about: with S100A10 as an obligate
partner, the heterotetramer reaches the outer face of the plasma membrane and binds
plasminogen and tPA through their kringle lysine-binding sites, accelerating plasmin
generation on the endothelium. The two subunits do different halves of this. The paper behind the
IDA row compared them directly [source: PMID:9836589 "about 46-fold compared to an approximate stimulation of 2-fold by the recombinant p36 subunit and 77-fold by recombinant AIIt"],
and concluded [source: PMID:9836589 "These results, therefore, suggest that the C-terminal lysine residues of the p11 subunit bind plasminogen and participate in the stimulation of t-PA-dependent activation of plasminogen by AIIt"].
So p11's C-terminal lysines bind the kringles, while annexin A2 supplies the calcium-dependent
phospholipid binding that anchors the complex at the surface, and the tetramer exceeds either
subunit alone in that comparison. The two are separate claims: the figures were measured in fluid
phase - the abstract reports no membrane, phospholipid or liposome anywhere - so the anchoring
cannot be what produces the 77-versus-46 difference. Two p11 subunits per tetramer, or how the
tetramer presents them, is the likelier reading, and the abstract does not settle it. `GO:1990665` AnxA2-p11 complex (IDA) is the structural
statement of this, and `GO:0010756` positive regulation of plasminogen activation (IDA, IBA)
the functional one.

**The caveat, stated rather than glossed:** UniProt grades this role as inferred, and that was the only evidential caveat recorded here while the measuring paper above was unread.
[source: file:human/ANXA2/ANXA2-uniprot.txt "Required for endothelial cell surface plasmin generation and may support fibrinolytic surveillance and neoangiogenesis (By similarity)."] carries `ECO:0000250`, by
similarity to the bovine/mouse protein — so the curated text and the human IDA row rest on
different footings. And the externalisation itself is unexplained: the protein has no signal
peptide and is largely cytosolic, yet the surface tetramer is the basis of its best-known
role. That is the weakest link in the story and is raised as a `suggested_questions` entry.

## The lipocortin problem

Two rows assert that annexin A2 inhibits phospholipase: `GO:0019834` phospholipase A2
inhibitor activity (IDA + IEA) and its parent `GO:0004859` phospholipase inhibitor activity
(IEA, InterPro2GO from the annexin signature).

My first instinct was that this was a pure electronic artefact. It is not, and checking the
reference mattered: the IDA rests on **PMID:3013422 (1986), "Two human 35 kd inhibitors of
phospholipase A2 are related to substrates of pp60v-src"** — one of the founding lipocortin
papers, and the reason the protein is still called Lipocortin II. The inhibition was really
measured.

What changed is the mechanistic reading, and this review initially asserted that without
citing it — the claim carried three over-annotation calls and a query to InterPro on nothing
but my say-so. The receipt is Davidson, Dennis, Powell & Glenney (**PMID:2948959**, *J Biol
Chem* 1987), found through PubMed rather than taken on trust, and it tested the question
directly: calpactin — which *is* annexin A2 — inhibits phospholipase A2 only at very low
substrate concentrations, the inhibition is abolished by raising the phospholipid
concentration, and the inhibitory proteins bind the substrate themselves.
[source: PMID:2948959 "The evidence reported here strongly suggests that in vitro inhibition of phospholipase A2 by lipocortin is due to sequestering of the phospholipid substrate by the inhibitor protein, rather than a direct interaction with the phospholipase."] They add that
[source: PMID:2948959 "These results raise questions about the physiological significance of the inhibition of phospholipases by calpactins."]

So the apparent inhibition is sequestration of the anionic phospholipid *substrate* by the
annexin's membrane-binding face, not an action on the enzyme. So the term asserts an activity
directed at a protein where the activity is directed at a lipid — and that lipid binding is
exactly what this review accepts as the core function, `GO:0005544`.

This is the project's "measured activity is not automatically function" case, and the
prescribed action for real in vitro activity whose physiological relevance is unclear is
`MARK_AS_OVER_ANNOTATED`, which is what both rows get. Not `REMOVE`: a direct assay exists
and I am not overruling it, only declining to read it as enzyme inhibition.

The curated record reads the same way — UniProt keeps "Lipocortin II" only as a `DE AltName`
and makes no FUNCTION claim about phospholipase inhibition. A `CHECK` query goes to InterPro
asking whether the family signature should carry `GO:0004859` at all, since it propagates to
every annexin; the query explicitly acknowledges the 1986 IDA, so it reads as a question
about mechanism rather than an accusation of invention.

## PCSK9: inhibiting an outcome is not inhibiting an enzyme

`GO:0004867` serine-type endopeptidase inhibitor activity sits on this gene by **IDA**, from
PMID:22848640 — whose title is "Annexin A2 is a natural extrahepatic inhibitor of the
PCSK9-induced LDL receptor degradation". The inhibition is of an *outcome*, achieved by
competing with LDLR for binding to PCSK9 and by lowering PCSK9 levels:
[source: file:human/ANXA2/ANXA2-uniprot.txt "Inhibits PCSK9-enhanced LDLR degradation, probably reduces PCSK9 protein levels via a translational mechanism but also competes with LDLR for binding with PCSK9"].

PCSK9's effect on the LDL receptor is not proteolytic at all — it escorts the receptor to
the lysosome, and its catalytic activity is confined to autoprocessing. So annexin A2 is not
inhibiting a serine endopeptidase's catalysis, and the term misdescribes competitive binding
as enzyme inhibition. Marked over-annotated, not removed: the binding is not in doubt (the
companion `GO:0002020` protease-binding row from the same paper is kept), and I have only the
abstract of a paper the curator read. `GO:0032804` negative regulation of LDL-receptor
catabolism, from the same work, is the accurate statement and is kept.

## Where two project rules met

The five `GO:0005737` cytoplasm rows ended up `KEEP_AS_NON_CORE`, and the route there is
worth recording because it is an interaction between rules rather than a judgement about
biology:

- `projects/CYTOPLASM.md` never accepts cytoplasm in a eukaryote, so `ACCEPT` is out.
- Four rows carry `located_in`, and for them `TOO_GENERAL` is right: `GO:0005829` cytosol is
  asserted with `located_in` and is a descendant, so it entails them.
- The fifth carries **`is_active_in`**, and the policy is explicit that `located_in` cytosol
  does not make an `is_active_in` cytoplasm row redundant — being active somewhere is a
  stronger claim than being located there. Validation flagged exactly this when I first
  marked the whole group `TOO_GENERAL`.
- The action-consistency rules group rows by term id alone, not by qualifier, so the group
  cannot split.

`KEEP_AS_NON_CORE` is the one action defensible for every row in the group. `MODIFY` was not
available either: none of these rows' own evidence resolves where in the cytoplasm the
protein acts, and annexin A2 is distributed between cytosol, several membranes and the cell
surface rather than being a cytosolic protein simply.

## The rest

37 bare `GO:0005515` rows are removed under the protein-binding policy — annexin A2 is among
the most promiscuous interactors in the proteome, which is precisely why the bare term says
nothing about it. The long tail of location rows (midbody, melanosome, sarcolemma, myelin
sheath adaxonal region, Schmidt-Lanterman incisure, cornified envelope, lipid droplet,
azurophil granule lumen, nuclear matrix and more) is kept as non-core with one shared
reason: this protein binds anionic membranes wherever calcium permits and is recovered from
most compartments and proteomic fractions, so those rows record where it has been *found*
rather than where a function is exerted.

## The transcription rows have a mechanism, and I had missed it

The review bot caught a real inconsistency: nine rows shared one reason, and for four of them
that reason said the rows "have no counterpart in the curated record, so they are recorded
without endorsement" while the action, `KEEP_AS_NON_CORE`, asserts the annotation is true. A
reason that declines to believe a row cannot support an action that affirms it, and the
grouping argument that rescued the cytoplasm rows does not apply — each of those four is a
single row, so action-consistency imposes nothing.

Following the donor rather than changing the action turned out to be the better fix, and it
inverted the picture. `GO:0042789`, `GO:0045944` and `GO:0050767` transfer from
`UniProtKB:P07356`, mouse Anxa2, **which carries all three by IDA from PMID:23415230** — and
that is the same reference behind this gene's own `GO:0090575` EXP row. Reading it supplied
the mechanism I had said was absent:

[source: PMID:23415230 "We show that SMARCA3, a chromatin-remodeling factor, is a target for the p11/annexin A2 heterotetrameric complex."], and [source: PMID:23415230 "Formation of this complex increases the DNA-binding affinity of SMARCA3 and its localization to the nuclear matrix fraction."]

So the transcriptional arm runs through the **same S100A10 partnership** as the
plasminogen-receptor function — the tetramer acting in a second place, with a crystal
structure of the SMARCA3 peptide in its hydrophobic pocket. That also explains `GO:0016363`
nuclear matrix, which I had filed under the shared "found there" reason; it is a mechanism,
not a sighting. All six rows now cite the paper.

**A correction to this file.** An earlier version of this paragraph said "the suggested
question claiming the transcription role was unexplained has been withdrawn". There was no
such question to withdraw — the two `suggested_questions` were about the annexin family's
phospholipase inhibitor terms and about how annexin A2 reaches the outer membrane face, and
both are still present. What was actually withdrawn is a clause inside the `GO:0090575`
reasons asserting that no mechanism is stated. The claim was answered by a reference
already in the file.

The fourth row of the four, `GO:0051051` negative regulation of transport, went the other
way. Its WITH field is `ARBA:ARBA00088037` — an association rule, not an orthologue, which
the project treats as an unvetted prediction — and `GO:0002091` negative regulation of
receptor internalization is a descendant of it (checked) and is kept here, as is
`GO:0001921` on the same trafficking axis. Marked `TOO_GENERAL`: not wrong, but adding
nothing once the specific rows are present.

**A correction to this file (2026-12-27).** An earlier version of the second-core-function paragraph gave the kringle binding without saying which subunit does it, and cited nothing for it; the review's description, core function and row reasons credited the binding to annexin A2 itself. PMID:9836589, the IDA row's own reference, attributes it to the p11 subunit and measures this gene's contribution at about 2-fold against p11's 46-fold. The paragraph above now carries that comparison and the citation. The annotation is unchanged: the tetramer exceeds p11 alone, and this subunit supplies the membrane anchoring that makes the activity a cell-surface one.
