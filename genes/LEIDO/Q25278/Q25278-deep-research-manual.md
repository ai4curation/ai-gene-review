# Q25278 / RPL14 manual deep research

## Provider fallback

The Falcon deep-research provider and the Perplexity fallback provider were not
available in the runtime, so this file records the manual synthesis used for the
review.

## Literature and database findings

- UniProtKB Q25278/RL14_LEIDO is a reviewed 175-aa L. donovani RPL14/eL14
  record. The entry names LDP23 as an alternate name, places Q25278 in the
  eukaryotic ribosomal protein eL14 family, assigns it to PTHR11127:SF2, and
  cross-references the 5T2A and 6AZ3 cryo-EM ribosome structures.
- PMID:7595213 cloned the gene as the 525-bp Ldp23 open reading frame. The
  cached abstract reports broad Leishmania expression in promastigotes and
  amastigotes, but predates conserved-family assignment of Ldp23 as eL14 and
  should not be used to assign a core cell-surface component.
- PMID:27752045 solved a 2.9 A cryo-EM structure of L. donovani cytosolic 80S
  ribosomes and explicitly lists eL14 among the modeled large-subunit proteins.
  This is direct structural evidence for Q25278's large-subunit membership via
  the UniProt PDB 5T2A chain.
- PMID:29150609 solved another L. donovani cytosolic 80S ribosome structure, in
  this case bound to paromomycin, and UniProt maps Q25278 residues 3-151 to the
  6AZ3 structure.

## Annotation implications

- GO:0003735 structural constituent of ribosome is the core molecular function.
- GO:0022625 cytosolic large ribosomal subunit is the correct complex/location.
- GO:0005840 ribosome and GO:0006412 translation are true but should be refined
  to GO:0022625 and GO:0002181 cytoplasmic translation, respectively.
- GO:0003723 RNA binding is plausible for an eL14 KOW-domain LSU protein but is
  less informative than the structural-ribosome assignment.
- GO:0042273 ribosomal large subunit biogenesis is over-propagated from
  TreeGrafter unless depletion data show that L. donovani RPL14 specifically
  participates in LSU assembly or rRNA maturation.
