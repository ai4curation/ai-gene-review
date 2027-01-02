# PF92 notes

PF92 (Q8ID66, PF3D7_1364100) is a reviewed 796 aa P. falciparum 3D7
merozoite surface protein. UniProt records an N-terminal signal peptide, a
C-terminal hydrophobic region consistent with GPI-anchored surface display, and
a predicted 6-Cys domain over residues 571-720.

The Falcon deep-research recipe with a Perplexity-lite fallback was attempted
for this review, but neither external provider was available in this
environment. The review is therefore manual and is based on the cached GOA,
UniProt and PubMed records.

## Literature

- Sanders et al. 2005 identified PF92 in detergent-resistant membranes enriched
  for GPI-anchored mature-blood-stage proteins and putative interacting
  partners, and reported that "Pf92, was also localized to the merozoite
  surface" [PMID:16203726].
- Gilson et al. 2006 confirmed PF92 GPI anchoring in the clinically relevant
  blood stage by radioactive-glucosamine proteomics and included PF92 in the 11
  proteins that represent most of the detected schizont/merozoite GPI-anchored
  proteome [source: PMID:16603573 "proteomic analysis of proteins labeled with radioactive glucosamine identified GPI anchoring"].
- Kennedy et al. 2016 showed that P. falciparum merozoites recruit host factor
  H/FHL-1, identified PF92 as the direct parasite interaction partner, and
  connected PF92 loss to less regulated C3b cleavage and greater
  complement-mediated merozoite lysis [source: PMID:26700768 "identified Pf92, a member of the six-cysteine family of Plasmodium surface proteins, as its direct interaction partner"].

## Curation decisions

- The three plasma-membrane and two cell-surface rows were accepted. Sanders et
  al. directly localized PF92 to the merozoite surface; Gilson et al.
  independently validated PF92 as GPI-anchored; and the two UniProt Subcellular
  Location mappings faithfully map the reviewed Swiss-Prot surface/membrane
  statements.
- The existing GO:0141117 row precisely captures the biological process PF92
  executes by recruiting host CFH/FHL-1 to the merozoite surface.
- The review adds GO:0001848 complement binding as the missing molecular
  function because PF92 directly binds a host complement regulator; no more
  specific GO term for factor-H/FHL-1 binding is available in the local GO term
  cache.

## PANTHER and PAINT follow-up

The Q8ID66 UniProt record has 6-Cys InterPro/Pfam/SMART/PROSITE cross-references
but no PANTHER family. `just paint-losses PLAF7 PF92` therefore reported:
"No PANTHER family in PF92-uniprot.txt; losses not checked."

A useful upstream request would be to classify the PF92 branch of the
Plasmodium 6-Cys surface proteins in PANTHER and, once the orthology boundary
has been checked, seed the experimentally supported P. falciparum functions:
GPI-anchored merozoite surface/plasma-membrane localization, complement binding,
and symbiont-mediated suppression of host complement activation.
