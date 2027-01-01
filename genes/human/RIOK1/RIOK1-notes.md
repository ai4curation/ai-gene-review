# RIOK1 — curation notes

Reviewed as part of a cytoplasmic ribosomal subunit maturation batch, with RIOK2,
RIOK3, SBDS and EIF6.

## What it does

RIOK1 joins late pre-40S particles and is required for the final step of 18S rRNA
processing and for recycling the assembly factors NOB1 and PNO1 off the precursor
[source: file:human/RIOK1/RIOK1-uniprot.txt "Involved in the final steps of cytoplasmic maturation of the 40S ribosomal subunit. Involved in processing of 18S-E pre-rRNA to the mature 18S rRNA. Required for the recycling of NOB1 and PNO1 from the late 40S precursor"],
[source: PMID:22072790 "depletion of hRio1 by RNA interference affects the last step of 18S rRNA maturation and causes defects in the recycling of several"].
All three human RIO proteins sit on 40S precursors
[source: PMID:22072790 "both hRio1 and hRio3, like hRio2, are associated with precursors of 40S ribosomal subunits in human cells"].

## The kinase question

The family is explicitly atypical [source: PMID:22072790 "RIO proteins form a conserved family of atypical protein kinases."],
and the interesting part is what the catalytic activity accomplishes. UniProt records
the ATPase reading [source: file:human/RIOK1/RIOK1-uniprot.txt "Despite the protein kinase domain is proposed to act predominantly as an ATPase (By similarity). The catalytic activity regulates its dynamic association with the 40S subunit (By similarity)."],
and the entry carries a second EC number, 3.6.1.-, alongside 2.7.11.1.

So this is not a pseudokinase story — the activity is required, and the paper's title
says so "The kinase activity of human Rio1 is required for final steps of cytoplasmic maturation of 40S subunits." (PMID:22072790)
— but it may not be a *kinase* story either. The only phosphotransfer demonstrated
for RIOK1 is autophosphorylation.

How the kinase rows were handled, and why:

- `GO:0106310` protein serine kinase activity (EXP) — `ACCEPT`. Autophosphorylation is
  protein serine kinase activity, a kinase-dead mutant loses it, and the activity is
  functionally required. Kept for the activity, not for the name.
- `GO:0004674` serine/threonine kinase activity — `ACCEPT`, not `TOO_GENERAL`. Under
  the maintainer ruling this is a respectably specific term, like G protein-coupled
  receptor activity; it is not a placeholder.
- `GO:0003824` catalytic activity — `TOO_GENERAL`. *This* is a placeholder: for a
  protein with a kinase domain, two EC numbers and asserted ATP binding, it carries no
  information.
- `GO:0016887` ATP hydrolysis activity — `ACCEPT`, and flagged in the reason as
  possibly the most mechanistically accurate MF on the gene, despite its IEA code.
  Recorded in the core function *alongside* the kinase activity, not instead of it,
  because the two readings have not been separated experimentally in human cells. That
  separation is the knowledge gap.

## The PRMT5 adaptor role

A real second function, stated outright by UniProt
[source: file:human/RIOK1/RIOK1-uniprot.txt "In addition to its role in ribosomal biogenesis acts as an adapter protein by recruiting NUCLEOLIN the to PRMT5 complex for its symmetrical methylation"]
(the "NUCLEOLIN the to" wording is UniProt's, quoted as found), and established by
"RioK1, a new interactor of protein arginine methyltransferase 5 (PRMT5), competes with pICln for binding and modulates PRMT5 complex composition and substrate specificity." (PMID:21081503),
later given a structural basis by "Molecular basis for substrate recruitment to the PRMT5 methylosome." (PMID:34358446).

`GO:0034709` methylosome is `KEEP_AS_NON_CORE`: the activity here is adaptor binding,
not catalysis, and the ribosome role is the one conserved to yeast.
`GO:0034708` methyltransferase complex is `TOO_GENERAL` — "which methyltransferase
complex" is exactly what the methylosome row answers.

## Localisation

`GO:0005829` cytosol is accepted and core (five agreeing rows; it is where the
cytoplasmic maturation steps happen). `GO:0005737` cytoplasm is `TOO_GENERAL`,
entailed by those. `GO:0005654` nucleoplasm is a Reactome pathway placement rather
than a localisation experiment, and UniProt gives cytoplasm/cytosol only, so it is
kept non-core.
