# vanYB (Enterococcus faecalis V583, Q47746) - curation notes

## Literature search record

Deep research could not be generated for this gene: the falcon provider returned
403 (authentication), perplexity is out of quota and the claude-code provider
exited 1. No `-deep-research-<provider>.md` file was written. There is no model
organism database description for Enterococcus and no FEBA fitness data for this
organism. The literature search was done by hand:

- The three papers cited by the UniProt record, all cached in `publications/`
  (abstract-only): PMID:8631706 (vanB cluster sequence, VanY(B) named as a
  D,D-carboxypeptidase), PMID:12663927 (V583 genome, vanB transposon) and
  PMID:30016658 (VanY(B) crystal structures).
- A Europe PMC query for VanYB / VanY(B) plus carboxypeptidase returned only
  surveys and resistance epidemiology papers, no further primary study of VanY(B).
- The sibling review `genes/ENTFC/vanY` (P37711), read for consistency.

## What VanY(B) is

A single-pass membrane D,D-carboxypeptidase of the peptidase M15B family, encoded
in the vanB cluster of E. faecalis V583 and induced by vancomycin through
VanS(B)-VanR(B).

[source: PMID:8631706 "Upstream from the structural genes for these proteins were the vanY(B) gene encoding a D,D-carboxypeptidase and an open reading frame vanW with an unknown function."]
[source: PMID:8631706 "Vancomycin, but not teicoplanin, was an inducer, which explains teicoplanin susceptibility of VanB-type enterococci."]
[source: PMID:30016658 "Enterococcus faecalis VanYB in the VanB-type operon is a d,d-carboxypeptidase that recognizes the peptidyl-d-Ala4-d-Ala5 extremity of peptidoglycan and hydrolyses the terminal d-Ala on the extracellular side of the cell wall, thereby increasing the level of glycopeptide antibiotics resistance."]

Zinc dependence is established structurally (crystal structures with zinc,
three zinc ligands at His188, Asp195 and His241 as recorded by UniProt, catalytic
proton donor/acceptor Glu238) and not by an inhibitor profile alone; UniProt also records
insensitivity to penicillin G and ampicillin, which separates it from penicillin-binding
serine D,D-carboxypeptidases.

## The UniProt / Rhea / GO gap (project question)

- UniProt Q47746 carries only the partial `EC=3.4.17.-` (ECO:0000305) and no
  Rhea reaction, although the FUNCTION text names a precise reaction: removal of
  the C-terminal D-Ala from L-Ala-gamma-D-Glu-L-Lys-D-Ala-D-Ala.
- GO has `GO:0009046 zinc D-Ala-D-Ala carboxypeptidase activity` (xref
  EC:3.4.17.14, no Rhea xref). The ec2go table maps EC 3.4.17.14 to GO:0009046,
  but the partial `EC:3.4.17.-` to the broad `GO:0004181 metallocarboxypeptidase
  activity`. GOA shows neither: this entry's only molecular-function row is the
  InterPro2GO `GO:0008233 peptidase activity`.
- Rhea (queried 2026-12-14) has no reaction with EC 3.4.17.14. The closest
  reaction is RHEA:83151 (UDP-MurNAc-L-Ala-gamma-D-Glu-L-Lys-D-Ala-D-Ala + H2O =
  UDP-MurNAc-L-Ala-gamma-D-Glu-L-Lys-D-Ala + D-alanine), which has no EC number
  and is attached in UniProt to a different protein, VanXY (Q9JN36); it is not in
  rhea2go. RHEA:82555 is the meso-DAP analogue and belongs to EC 3.4.17.8.
- Consequence: if UniProt upgraded the EC to 3.4.17.14, ec2go would give
  GO:0009046; a Rhea reaction would give nothing, because no rhea2go entry exists
  for the D-Ala-D-Ala carboxypeptidase reactions. Today the only route to
  GO:0009046 is the project's aro2go mapping (ARO:3000077 vanY -> GO:0009046;
  ARO:3002956 is_a ARO:3000077). Whether VanY(B) is EC 3.4.17.14 is a fit judgement
  on the reaction (D-Ala-D-Ala bond hydrolysis by a zinc enzyme) rather than a
  UniProt statement.

## Annotation issues

Three IEA rows, all electronic. Revised under the MODIFY ruling of 2026-11-14: the
InterPro rows stop at general terms, so the deeper terms are asserted as NEW rows on
the gene's own evidence (PMID:30016658 and the UniProt zinc cofactor).

- `GO:0005886 plasma membrane`: faithful mapping of the curated Cell membrane
  location (single predicted transmembrane helix at 25-47); ACCEPT.
- `GO:0008233 peptidase activity`: TOO_GENERAL; entailed by the NEW
  `GO:0009046 zinc D-Ala-D-Ala carboxypeptidase activity` row (core function).
- `GO:0006508 proteolysis`: KEEP_AS_NON_CORE; true (a peptide bond is cleaved)
  but peripheral to the enzyme's role in peptidoglycan remodelling. NEW `GO:0000270 peptidoglycan metabolic process` asserts
  the process the enzyme actually performs (the enzyme does the step).
- `GO:0046677 response to antibiotic`: NEW, hedged like UniProt's "may increase".
