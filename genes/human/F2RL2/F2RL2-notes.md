# F2RL2 (PAR3) — curation notes

Human F2RL2, UniProtKB:O00254. PAR-family batch of the RGD_PATHWAY_ONTOLOGY campaign, reviewed
alongside F2R, F2RL1 and F2RL3 so the four can be compared directly. Research by hand; no deep-research
provider is available for this project.

## A receptor annotated with its effector's catalytic activity

The headline finding. PAR3 carries `GO:0004435` **phosphatidylinositol-4,5-bisphosphate phospholipase C
activity** (TAS, PMID:9087410, assigned by PINC). The term means catalysis of PIP2 + H2O → IP3 + DAG.
PAR3 is a seven-transmembrane receptor; it has no domain that could do that chemistry.

What the cited paper actually says:

[source: PMID:9087410 "PAR3 can mediate thrombin-triggered phosphoinositide hydrolysis"]

*Mediate*, not catalyse. UniProt keeps the distinction too — [source: file:human/F2RL2/F2RL2-uniprot.txt "FUNCTION: Receptor for activated thrombin coupled to G proteins that stimulate phosphoinositide hydrolysis."] — a receptor
*coupled to G proteins that stimulate* the hydrolysis. The annotation collapses that coupling into
catalysis.

The comparator check settles it rather than leaving it as my reading. Of the **230** human annotations to
`GO:0004435`, every gene product returned is an actual phospholipase — PLCB1, PLCB4, PLCE1, PLCH1, PLCZ1
— and F2RL2 is the only non-phospholipase among them. The query returns a large positive result, so this
negative is informative rather than a malformed-query artefact (the failure mode the GZMB correction
documents).

A TAS needs only an author statement, but the author statement is about mediation and the term is about
catalysis, so the row does not follow from its own reference. `REMOVE`, with a `WRONG_TERM` defect against
PINC at `CONFIRMED`.

**The family makes the case.** F2RL3, reviewed in this same batch, carries `GO:0007200` phospholipase
C-activating GPCR signaling pathway — precisely the claim this row was reaching for, expressed as what the
receptor does rather than as catalysis it performs. Same family, same mechanism, one curated right.

## A mouse-specific role transferred to human

`GO:0048018` receptor ligand activity, on a receptor, by Ensembl Compara from **mouse Par3** (O08675).
The same donor supplies `GO:0001648` and `GO:0016324`.

This needs care rather than a verdict. Mouse Par3's distinctive role is *not* signalling: in mouse
platelets it binds thrombin and presents it to Par4, acting as a cofactor. So "ligand for another receptor"
is intelligible on the mouse protein. Human PAR3, by contrast, signals in its own right — its own cloning
paper reports it mediating thrombin-triggered phosphoinositide hydrolysis. The role was established in the
donor species and not in this one.

I am not claiming the mouse annotation is wrong; I did not read its basis. What I can say is that a
whole-protein functional role differing between the two species is poor material for an electronic ortholog
transfer. `MARK_AS_OVER_ANNOTATED`, not a defect.

## Where this batch sits against the last one

`GO:0007596` blood coagulation is **ACCEPTed** here. That is a deliberate contrast with the anticoagulants
batch immediately before: there, four genes carried this same unsigned term while *inhibiting* coagulation,
and three were corrected laterally to the negative term. PAR3 is on the other side — thrombin cleaving it
contributes to platelet activation — so the unsigned term is accurate rather than imprecise.

`GO:0004930` G protein-coupled receptor activity is **kept**, not marked `TOO_GENERAL`, under the project's
2026-11-14 ruling, which names this exact term. `GO:0015057` is a descendant of it (verified, not assumed),
and the ruling still says keep it.

`GO:0005576` extracellular region comes from the Reactome event "Activated thrombin (factor IIa) cleaves
PAR3,4, activating them" — the receptor is integral to the membrane; what enters the extracellular space is
the cleaved fragment. Over-annotated.
