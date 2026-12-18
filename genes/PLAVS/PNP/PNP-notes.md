# PLAVS PNP notes

## Summary

PNP/PVX_080575 encodes the *Plasmodium vivax* Sal-1 purine nucleoside
phosphorylase `A5K9M4` / `PNPH_PLAVS`. Chaikuad and Brady purified recombinant
PvPNP, solved the `3EMV` crystal structure, and measured phosphate-dependent
phosphorolysis of purine nucleosides including inosine and guanosine
[PMID:19575810].

Deep research using Perplexity-lite failed because the provider is unavailable
in this runtime, so this review relies on the cached Swiss-Prot record, the
cached full text of PMID:19575810, and the existing PTHR43691 family review.

## Annotation Review

- `GO:0004731` purine-nucleoside phosphorylase activity: accept both the direct
  and EC-backed rows. The same cached full text supports the EC 2.4.2.1 mapping.
- `GO:0047975` guanosine phosphorylase activity: accept the direct row and add
  `GO:0046115` guanosine catabolic process. Guanosine was in the purified
  Plasmodium PNP substrate panel.
- `GO:0006195` purine nucleotide catabolic process: modify to `GO:0006152`
  purine nucleoside catabolic process. The assayed substrates were nucleosides,
  not phosphorylated nucleotides.
- `GO:0003824` catalytic activity and `GO:0009116` nucleoside metabolic process:
  mark too general beside the specific purine-nucleoside activity and process
  rows.
- TreeGrafter `GO:0004850` uridine phosphorylase activity and `GO:0006218`
  uridine catabolic process: mark the activity over-annotated and remove the
  process. PTHR43691 and SF11 are substrate heterogeneous; `PTN002885040` is
  seeded by uridine phosphorylases, and PvPNP has direct purine-substrate
  evidence. The published phylogenetic placement of Plasmodium PNPs as outliers
  equidistant between PNPs and uridine phosphorylases explains the
  PAINT/TreeGrafter misprojection but leaves substrate specificity to be settled
  by the PvPNP base-pocket and kinetics data [PMID:19575810].
- TreeGrafter `GO:0005829` cytosol: accept it as the expected location for a
  small soluble Plasmodium purine-salvage enzyme. The cytosol PAINT node is
  `PTN000477856`, distinct from the uridine-specific `PTN002885040` node.

## PANTHER and PAINT follow-up

PNP is classified in PANTHER `PTHR43691` / `PTHR43691:SF11`, an NP-I
nucleoside phosphorylase family that contains uridine phosphorylases, DeoD-type
PNPs, and AMP nucleosidases. SF11 itself mixes the 245 aa Plasmodium PNPs
`A5K9M4`, `Q8I3X4` and `Q8T9Z7` with 252-296 aa uridine phosphorylases:
*Escherichia coli* `P12758`, *Salmonella* `P0A1F6`/`P0A1F7`,
*Klebsiella aerogenes* `O08444`, *K. pneumoniae* `P52671`,
*Treponema pallidum* `O83990`, *Haemophilus influenzae* `P43770`,
*Schistosoma mansoni* `G4VGI0`/`G4VGH9`, and *Caenorhabditis elegans*
`Q23588`. Its current *P. vivax* GOA has no IBA rows because
`PLAVS` is absent from the GO/PANTHER terminal export set documented in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`, and `just paint-losses
PLAVS PNP` reports that `A5K9M4` is not a leaf of the current PTHR43691 PAINT
tree.

The existing PTHR43691 review groups SF11 with purine nucleoside phosphorylases
in `coherence_reason` and scopes the `GO:0004850` / `GO:0006218`
`term_assessments` away from SF11. The current entries table shows that this is
too tidy: SF11 contains both Plasmodium purine PNPs and Udp-like uridine
phosphorylases, so the family review needs a follow-up PR against the current
PANTHER entries.

Chaikuad and Brady assayed PvPNP with inosine, guanosine, 2'-deoxyinosine and
2'-deoxyguanosine and found slightly higher catalytic efficiency for guanosine
than inosine, but the paper describes 2'-deoxyinosine as unlikely to be a
biologically relevant Plasmodium PNP substrate despite its unusual PvPNP-specific
substrate activation. The PvPNP substrate panel did not include
methylthioinosine, the PfPNP activity that underlies the MT-ImmA inhibitor
program, or adenosine, which the paper reports is not a PfPNP substrate
[PMID:19575810].

Candidate PAINT/PANTHER follow-ups are to ensure that the `PTN002885040`
uridine-specific IBD node does not project to the Plasmodium PNP branch, and to
check whether `GO:0004731` purine-nucleoside phosphorylase activity plus
`GO:0006152` purine nucleoside catabolic process can be placed on a Plasmodium
PNP branch once `PLAVS` terminal export is repaired. The current
`PTN000477991` IBDs for both purine terms carry `taxon:2`, so a PAINT update
would need to revisit the taxon restriction as well as the missing Plasmodium
leaf/export path.

UniProt also curates a purine nucleoside salvage pathway for PvPNP, but no live
GO term captures that exact pathway: `GO:0006166` purine ribonucleoside salvage
and `GO:0043101` purine-containing compound salvage are obsolete, while the live
purine salvage terms are nucleotide-level rather than nucleoside-level.

## Purine salvage module and species-specific substrate evidence

The [purine salvage and catabolism module](../../../modules/purine_salvage_and_catabolism.yaml)
contains the reaction measured for the Sal-1 enzyme at its `pnp_step` node. Inosine
yields hypoxanthine and guanosine yields guanine. These free bases feed the
module's `hprt1_step`. The crystallographic and kinetic study compared the
vivax and falciparum enzymes and found a modest preference for guanosine over
inosine [PMID:19575810]. Sal-1 PNP belongs to PTHR43691:SF11. The human/yeast
PNP family in the same pathway is PTHR11904.

Cui et al. measured uridine turnover in *P. falciparum* PNP at about 0.4% of
its catalytic efficiency on inosine [PMID:20817362, abstract]. This narrows
the interpretation of the Sal-1 TreeGrafter projection. Weak turnover is
plausible in a related enzyme, but a physiological role in uridine catabolism
in Sal-1 has no direct support. The Sal-1 substrate panel did not test uridine
or methylthioinosine [PMID:19575810].
