# F2RL3 (PAR4) — curation notes

Human F2RL3, UniProtKB:Q96RI0. PAR-family batch of the RGD_PATHWAY_ONTOLOGY campaign. Research by hand.

## Core function

[source: file:human/F2RL3/F2RL3-uniprot.txt "FUNCTION: Receptor for activated thrombin or trypsin coupled to G proteins that stimulate phosphoinositide hydrolysis (PubMed:10079109)."]

PAR4 is the second of the two thrombin receptors that signal in human platelets. Its distinguishing
feature is what it *lacks*: the hirudin-like binding sequence that gives PAR1 high thrombin affinity. So
PAR4 needs more thrombin and responds more slowly, but sustains signalling longer — together the two give
platelets a biphasic response. It is also activated by trypsin, by mucunain (the cowhage spicule protease
behind non-histaminergic itch), and by cathepsin G "Cathepsin G activates protease-activated receptor-4 in human platelets." (PMID:10702240).

## The row that makes F2RL2's error visible

`GO:0007200` **phospholipase C-activating G protein-coupled receptor signaling pathway** (TAS). This is
exactly the claim that F2RL2's `GO:0004435` row — removed in this batch — was reaching for: that the
receptor's signalling runs through phospholipase C. Here it is expressed as what the receptor *does*;
there it was collapsed into catalysis the receptor performs. Same family, same mechanism, same kind of
source. Having both in one PR is what makes the removal clearly right rather than a judgement call.

## Other decisions

`GO:0002020` **protease binding** (IPI) is `ACCEPT`ed rather than treated as a vague binding row. For a
protease-activated receptor this is not generic: activation *requires* engaging thrombin, and this term
states that engagement. It is the kind of specific alternative the protein-binding policy asks for in place
of bare `GO:0005515` — and notably F2RL3 carries no bare protein-binding row at all, unlike the other three
genes in the batch.

`GO:0007165` signal transduction is `TOO_GENERAL`: both `GO:0007186` and `GO:0007200` are asserted here and
both are descendants of it (verified against the ontology). It leaves open every question they answer.

`GO:0016020` membrane is `TOO_GENERAL` against eleven plasma-membrane rows. `GO:0005576` extracellular
region is the same Reactome cleavage event as on F2RL2 — over-annotated for an integral membrane protein.

`GO:0060155` platelet dense granule organization is an IC, the curator's own inference from the same paper
as the calcium-release row. Kept as non-core: granule secretion is genuinely part of the response PAR4
drives, but it is downstream of the receptor rather than something the receptor does.
