# SENP1 (Q9P0U3) — curation notes

De-novo review, December 2026, of all 40 GOA rows. No deep-research provider was
available in this environment, so the literature was read by hand from the cached
`publications/` entries, the cached GO-CAM models, the UniProt record and PubMed. Nothing
in this folder is provider output.

## Two activities, and why both rows stay

UniProt states it plainly: "Protease that catalyzes two essential functions in the SUMO
pathway". The first is maturation — hydrolysis of "an alpha-linked peptide bond at the
C-terminal end of the small ubiquitin-like modifier (SUMO) propeptides, SUMO1, SUMO2 and
SUMO3". The second is deconjugation — cleavage of "an epsilon-linked peptide bond between
the C-terminal glycine of the mature SUMO and the lysine epsilon-amino group of the target
protein". PMID:17099698 says the same in one sentence: "SUMO-specific protease SENP1
processes SUMO-1, SUMO-2 and SUMO-3 to mature forms and deconjugates them from modified
proteins", and reports structures of the inactive enzyme bound both to unprocessed SUMO-1
and to SUMO-1-modified RanGAP1.

The two GO terms match the two reactions and, importantly, are **siblings, not
parent and child**: `GO:0070139` SUMO-specific endopeptidase activity sits under
`GO:0070137` (alpha peptide bond hydrolysis within SUMO) and `GO:0016929` deSUMOylase
activity under `GO:0019783`/`GO:0008234` (isopeptidase). Checked against the ontology
before deciding, because the obvious-looking move — calling one a general version of the
other — would be wrong. Both are accepted, and the review records two core functions.

The two genuinely general ancestors are marked `TOO_GENERAL`: `GO:0004175` endopeptidase
activity (TAS, PMID:10652325) and `GO:0008234` cysteine-type peptidase activity (IEA from
InterPro IPR003653 / MEROPS C48).

`GO:0006508` proteolysis is **kept**, not marked too general: GO places protein
desumoylation under protein modification by small protein removal, not under proteolysis,
so nothing asserted elsewhere in the review entails it, and the maturation step really is
hydrolysis of an ordinary alpha peptide bond.

## Protein sumoylation rows

`GO:0016925` (one Reactome TAS, one ARBA IEA) is kept as non-core. SENP1 conjugates
nothing; what it contributes is the upstream step, and PMID:15487983 states the
dependency: "Cleavage of the residues after the 'GG' region of these precursors by
SUMO-specific proteases in maturation is a prerequisite for subsequent sumoylation". The
Reactome row comes from the SUMO processing and activation subpathway, which is exactly
that step, so removal would be wrong too. GO has a molecular function for the reaction and
no biological process for it, which is why curators reach for the conjugation term; a
`proposed_new_terms` entry asks for *SUMO precursor maturation* under `GO:0016485` protein
processing.

## Where the GO-CAMs decided a row

`GO:0043488` regulation of mRNA stability (IDA, PMID:34048572) could have been read as two
steps downstream — SENP1 desumoylates ALKBH5, ALKBH5 demethylates m6A, m6A changes
transcript stability. Checking `gocams/index.tsv` settled it the other way: two production
models, `gocams/64e7eefa00001258/` and `gocams/64e7eefa00001299/`, type SENP1 as
`GO:0070139` with `part_of` `GO:0043488`, with ECO:0000314 evidence from this same paper,
and UniProt curates the mechanism ("Inhibits N(6)-methyladenosine (m6A) RNA methylation by
mediating SUMO1 deconjugation from METTL3 and ALKBH5"). Accepted, citing the model.

By contrast `GO:0045944` positive regulation of transcription by RNA polymerase II (IGI
with HIF1A, PMID:17981124) is kept as non-core: the Senp1-null mouse result is strong
("SENP1 controls Epo production by regulating the stability of hypoxia-inducible factor
1alpha (HIF1alpha) during hypoxia"), the existing `acts_upstream_of_or_within` qualifier
already says the right thing, and the claim is one substrate's consequence rather than a
second function.

## Localisation and binding

Nucleus (6 rows) and nucleoplasm (4) accepted. The three cytoplasm rows are kept as
non-core, not marked too general: the review asserts no compartment that GO places under
cytoplasm, so there is nothing for them to be redundant with, and UniProt curates a real
cytoplasmic pool with shuttling ("Shuttles between cytoplasm and nucleus").

Of the six bare protein-binding rows, the five naming SUMO1 or SUMO2 were modified to
`GO:0032183` SUMO binding — the partner is the substrate, and PMID:17099698 measured the
binding thermodynamics and solved the complexes. The MTA1 row was removed: the informative
content of that paper, that SENP1 desumoylates MTA1, is already on the `GO:0016926` row
citing the same reference.

## Phylogeny

`just phylo human SENP1` wrote `SENP1-phylo.yaml` (PTHR12606, subfamily PTHR12606:SF30).
All three IBA rows descend from `PTN000288424`, a Eukaryota speciation node; SENP1 is
itself a seed for the nucleus and desumoylation rows, and for the deSUMOylase activity row
the ten seeds sit in one branch whose common ancestor is an Opisthokonta node containing
SENP1. All accepted.

## Limits

PMID:10652325 is cached as title only, so the two rows citing it were judged on other
grounds (the TAS nucleus row is corroborated by three EXP rows; the endopeptidase row is
marked too general). Several substrate papers (HIPK2, CLOCK, GPS2, CCAR2, HDAC1) were not
read: the review relies on the UniProt curated function statement for them, and none of
them carries its own GOA row here.
