# RIOK2 — curation notes

Reviewed with RIOK1, RIOK3, SBDS and EIF6 as a cytoplasmic subunit maturation batch.
The kinase-row reasoning is shared with RIOK1's notes and is not repeated here.

## What it does

The best characterised of the three human RIO proteins
"Distinct cytoplasmic maturation steps of 40S ribosomal subunit precursors require hRio2." (PMID:19564402).
It is part of a late pre-40S particle [source: PMID:19564402 "we show that the protein kinase human Rio2 (hRio2) is part of a late 40S preribosomal particle in human cells"],
and its activity is required for releasing the assembly factors and finishing 18S
[source: file:human/RIOK2/RIOK2-uniprot.txt "Its kinase activity is required for the release of NOB1, PNO1 and LTV1 from the late pre-40S and the processing of 18S-E pre- rRNA to the mature 18S rRNA"] (the space inside "pre- rRNA" is the record's own line wrap, quoted as found).

## The export row states exactly the right strength

`GO:2000208` is *positive regulation* of small subunit export, not a requirement, and
that matches the finding precisely
[source: PMID:19564402 "Although hRio2 is not absolutely required for pre-40S export, deletion of its binding site for the export receptor CRM1 decelerated the kinetics of this process"].
A row asserting that export requires RIOK2 would overstate it; this one does not, so
it is `ACCEPT`. UniProt records the export signal independently
[source: file:human/RIOK2/RIOK2-uniprot.txt "Note=Exported out of the nucleus via its NES in a XPO1-dependent manner."].
This is also why `GO:0005634` nucleus is accepted rather than questioned: a protein
that regulates export from the nucleus has to be in it.

## A row that looked wrong and is not

`GO:0106310` protein serine kinase activity carries an EXP row citing PMID:21880710 —
whose headline finding is that RIOK2 is PLK1's **substrate**
[source: PMID:21880710 "the atypical protein kinase Rio2 is a novel substrate of Plk1 and can be phosphorylated by Plk1 at Ser-335, Ser-380, and Ser-548"].
Annotating RIOK2's own kinase activity to a paper about something else phosphorylating
it looks like a wrong-direction annotation, and I was ready to file a source defect.

Reading the full text settles it the other way: the paper directly assays RIOK2
autophosphorylation, with a kinase-dead mutant as the negative control, and reports
[source: PMID:21880710 "Rio2 has been identified as a Ser/Thr kinase and is capable of autophosphorylation"].
The curator read what I had not. No defect reported — this is the project's
"do not overrule curators from incomplete evidence" rule doing its job, and it is
worth recording as a near miss rather than silently dropping.

## The mitotic role

`GO:0030071` regulation of the metaphase-anaphase transition is `KEEP_AS_NON_CORE`.
The phenotype is cleanly reciprocal
[source: PMID:21880710 "Overexpression of Rio2 causes a prolonged mitotic exit whereas knockdown of Rio2 accelerates mitotic progression"]
and UniProt carries it
[source: file:human/RIOK2/RIOK2-uniprot.txt "Regulates the timing of the metaphase-anaphase transition during mitotic progression, and its phosphorylation, most likely by PLK1, regulates this function"].
Note the direction: here RIOK2 is the regulated output, not the enzyme, which is part
of why it is non-core.

## Localisation

`GO:0005829` cytosol and `GO:0005634` nucleus are both core; `GO:0005737` cytoplasm is
`TOO_GENERAL` (cytosol is asserted with `is_active_in`, which entails the located_in
cytoplasm rows); `GO:0005654` nucleoplasm is a Reactome pathway placement and is kept
non-core as a transit compartment.
