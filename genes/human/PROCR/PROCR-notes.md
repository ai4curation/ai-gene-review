# PROCR (endothelial protein C receptor, EPCR) — curation notes

Human PROCR, UniProtKB:Q9UNN8. Anticoagulants batch of the RGD_PATHWAY_ONTOLOGY campaign.
This completes the protein C system begun with THBD and PROC earlier in the campaign.
Research by hand.

## Core function

[source: file:human/PROCR/PROCR-uniprot.txt "FUNCTION: Binds activated protein C. Enhances protein C activation by the thrombin-thrombomodulin complex; plays a role in the protein C pathway controlling blood coagulation."] It is a [source: file:human/PROCR/PROCR-uniprot.txt "SUBCELLULAR LOCATION: Membrane; Single-pass type I membrane protein."] of the CD1/MHC class I fold.

EPCR does two things with one binding site. It holds protein C by that protein's own Gla domain at the
endothelial surface so that the thrombin–thrombomodulin complex can activate it, enhancing that activation (no magnitude is reported in the
cached sources) — thrombomodulin redirects thrombin, EPCR positions the substrate. It then
binds the activated protein C it helped make and presents it to PAR1, which switches that
receptor's output from the pro-inflammatory response thrombin gives to a cytoprotective,
barrier-stabilising one. That switch is the molecular basis of activated protein C's
anti-inflammatory effects.

## The one correctly signed coagulation row in the batch

`GO:0050819` negative regulation of coagulation is carried by IBA **and** IMP, already
correctly signed. No lateral `MODIFY` was needed — which makes PROCR the exception among the
five: TFPI, SERPIND1 and SERPINA10 all carry unsigned `GO:0007596` blood coagulation rows
that this batch corrects, and PROZ carries one that had to be kept because no signed
replacement was available.

## Soluble EPCR is not the functional receptor

The `GO:0005576` extracellular region rows are kept as **non-core**. EPCR is a membrane
protein; the extracellular rows describe soluble EPCR, shed by metalloproteinase cleavage,
which binds protein C without supporting its activation — closer to a decoy than to the
receptor, though a useful clinical marker. The core locations are the plasma membrane and the
cell surface.

`GO:0009986` cell surface (HDA) is the one high-throughput detection accepted as **core** in
this batch rather than kept as non-core, and the reason is recorded in the row: it agrees
with the curated topology instead of merely recording where an abundant protein was
recovered. For a single-pass type I membrane protein the surface proteomics confirms a known
location rather than proposing one.

`GO:0005813` centrosome and `GO:0048471` perinuclear region are Ensembl ortholog transfers
with no human counterpart and no mechanism that would put a type I membrane receptor there;
marked as over-annotated. (Correction, 2026-12-27: this paragraph previously said they were kept as non-core
without endorsement rather than challenged, which stopped being true when both rows were changed to
MARK_AS_OVER_ANNOTATED.)

## The gap this batch found twice

EPCR's defining activity is **presenting a substrate to an activating enzyme**, and the only
molecular function it carries is the generic `GO:0038023` signaling receptor activity. PROZ,
in the same batch, binds SERPINA10 and localises it to the membrane where factor Xa is
assembled, and does meet the adaptor branch's both-contacts condition, so it asserts `GO:0030674`. EPCR does not: no
contact with the thrombin-thrombomodulin complex has been shown, so no existing term covers its activity at
all. Two unrelated proteins, one batch, the same shape of function — and both have an ontology gap, but of
different kinds: PROZ lacks a more specific child of a term it already asserts, EPCR lacks any term for the
concept. Each carries a `proposed_new_terms` entry and a `suggested_questions` entry. (Correction, 2026-12-28:
this paragraph previously said only EPCR's was a gap, which overshot — PROZ requests a child term of its own.)
