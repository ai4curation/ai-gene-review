# At5g18200 (Q9FK51) — curation notes

## Why this gene was picked up

It came out of the whole-proteome module check as a curation lead: a protein whose
family and function annotations disagree with each other. The GOA file carries both
`GO:0008108` UDP-glucose:hexose-1-phosphate uridylyltransferase activity (IEA, from
the class I GalT InterPro signatures) and a `NOT|enables` IDA row for the closely
related `GO:0017103`, made by TAIR from the same paper that the IEA contradicts.

## What the protein is

A histidine-triad (HIT) fold protein with two HIT-like motifs, distantly related to
*E. coli* GalT, which does not catalyse the GalT reaction
[source: PMID:16519510 "The At5g18200.1 protein does not demonstrate GalT activity"].
It instead transfers the adenylyl group of ADP-glucose to an acceptor phosphate
[source: PMID:16519510 "The best acceptor among those evaluated is phosphate itself"],
with kcat 2.7 per second and Km values of 6.9 and 90 micromolar for ADP-glucose and
phosphate. The mechanism is ping-pong double displacement through a covalent
adenylyl-enzyme intermediate
[source: PMID:16519510 "The kinetics are consistent with a double-displacement mechanism that involves a covalent adenylyl-enzyme intermediate."],
and the structure of the intermediate places AMP on His186. Each subunit binds two
zinc ions and the protein is a homodimer. UniProt gives the reaction as RHEA:47708
and records the negative GalT result in the FUNCTION line.

InterPro has created a family for this activity, IPR053177 (ADP-glucose
phosphorylase), which the record carries alongside the generic GalT signatures. The
GalT signatures are the ones with GO mappings, which is how the wrong activity stays
on the record.

## Decisions

- `GO:0008108` and `GO:0006012` (both IEA from IPR001937/IPR005849/IPR005850) are
  removed, with an InterPro2GO source defect each. The negative result is directly on
  this protein, so the confidence is CONFIRMED and no full text is needed for it.
- The two `GO:0016779` rows (IBA and IDA) are MODIFYed to `GO:0070566`
  adenylyltransferase activity. The IBD node PTN000235358 is the root of PTHR42763
  and this gene is itself a seed, so the row rests on its own kinetics.
- The precise activity has no GO term. `GO:0080048` GDP-D-glucose phosphorylase
  activity is the established pattern for the phosphorolysis of a nucleotide sugar, so
  an "ADP-glucose phosphorylase activity" term is proposed under `GO:0070566`, and
  the core function uses `proposed_molecular_function`.
- The `NOT|enables GO:0017103` row is ACCEPTed: it is how the assayed negative should
  be recorded.
- Two TAIR rows cannot be checked from the cached abstract and stay UNDECIDED with
  open full-text requests: `GO:0047345` (NAS, ribose-5-phosphate adenylyltransferase
  activity, plausible since several phosphate acceptors were surveyed) and
  `GO:0080040` (IDA, positive regulation of the response to phosphate starvation,
  which the abstract of a crystallography and kinetics paper does not support). The
  second also carries a SUSPECTED WRONG_REFERENCE defect as a query, not an accusation.
- `GO:0005634` nucleus (ISM, AtSubP) stays UNDECIDED; there is no experimental
  localization at all.

## Searches done, and what is missing

- The full text of PMID:16519510 could not be fetched. PMC2532824 was tried through
  Europe PMC, PMC and the BioC service, all without success. The two UNDECIDED rows
  above are the consequence; both carry `full_text_request` entries.
- `just deep-research ARATH AT5G18200 --provider falcon` failed with a 403 from the
  Edison/FutureHouse endpoint ("Failed to authenticate -- the API key is missing,
  invalid, or lacks access to this endpoint"). No report file was written. No
  provider deep-research file exists for this gene, so everything here comes from the
  cached abstract, the UniProt record, QuickGO and the PANTHER tree extract.
- QuickGO was queried for `GO:0080040` (36 annotations, all but this one IEA
  projections from EnsemblPlants) and for `GO:0047345`, to check whether the TAIR rows
  are isolated. They are.
