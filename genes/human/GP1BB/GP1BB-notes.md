# GP1BB (glycoprotein Ib-beta) — curation notes

Human GP1BB, UniProtKB:P13224. Platelet-receptor batch. Research by hand.

## A receptor activity on a subunit that binds nothing

`GO:0004888` **transmembrane signaling receptor activity** (NAS). GPIbβ carries no ligand-binding domain —
the leucine-rich repeat region that captures VWF is on GPIbα. Its role is structural and regulatory:
[source: file:human/GP1BB/GP1BB-uniprot.txt "SUBUNIT: Two GP-Ib beta are disulfide-linked to one GP-Ib alpha. GP-IX is complexed with the GP-Ib heterodimer via a non covalent linkage."] It is required for surface
expression of the complex, and its cytoplasmic tail is phosphorylated by PKA.

A subunit of a receptor complex is not itself a transmembrane signalling receptor. `MARK_AS_OVER_ANNOTATED`
— not removed, because it is an author statement rather than an electronic mapping and the curator may have
meant membership of a signalling complex, which `GO:1990779` states correctly and this review accepts.

## The inconsistency across the complex, and a check that changed my plan

GP9 — the same kind of structural subunit of the same complex, reviewed earlier in this campaign — carries
`GO:0005198` structural molecule activity instead. Both framings cannot be right.

I started to assert `GO:0005198` as a `NEW` row here on that basis, then checked GOA first: **GP1BB, GP5
and GP9 all return zero annotations to `GO:0005198`**, while the term itself has nearly 11,000 human
annotations — so the query works and the absence is real. GP9's review *authored* the term.

That stopped the NEW row. Another review in this corpus is not evidence, and propagating a framing from it
would be exactly the circularity the project warns about. So the core function cites the record's own
subunit statement instead, and the suggested question now reports the whole picture: the structural
subunits of this complex carry either a receptor activity they do not have or no molecular function at all.

Validation still warns that the core-function term is not in `existing_annotations`. **That warning is the
finding**, not a defect to paper over.
