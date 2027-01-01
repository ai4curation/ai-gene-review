# rodA notes

`rodA` / `hyp1` is the major *Aspergillus fumigatus* conidial hydrophobin. The
1994 disruption paper cloned `rodA` and showed that `RodA- mutants` have
conidia that do not disperse normally, lack the rodlet layer, and are
hydrophilic [source: PMID:7927699 "RodA- mutants were generated. These mutants are deficient in the ability to disperse their conidia; their conidia lack the rodlet layer and are hydrophilic."]. An independent `HYP1` clone complemented
the rodletless *A. nidulans* mutant, with single-copy transformants restoring a
rodlet layer visible by freeze-fracture EM [source: PMID:7927700 "Transformants with a single copy of HYP1 expressed a rodlet layer on their conidia as observed by freeze-fracture electron microscopy."].

Aimanianda et al. later placed hydrophobic RodA in the surface rodlet layer of
the conidial wall [source: PMID:19713928 "In A. fumigatus, this surface 'rodlet layer' is composed of hydrophobic RodA protein covalently bound to the conidial cell wall through glycosylphosphatidylinositol-remnants."]. Its proposed linkage by
GPI remnants was superseded by the later Valsecchi et al. sequence and
C-terminus analysis, which argued that RodA, RodB, and RodC are actually not
GPI-anchored [source: PMID:29371496 "two lines of evidence indicate that the proteins are actually not GPI-anchored"]. The RodA surface sheath is immunologically
inert and hides wall ligands from host recognition; Bruns et al. extended this
to neutrophil extracellular traps by showing that `rodA` mutant conidia trigger
more NET formation and that purified RodA add-back reduces NET formation
[source: PMID:20442864 "Consistently, addition of purified hydrophobin RodA to rodA mutant conidia reduced the NET formation (Figure 7B)."].

Pille et al. directly connect RodA to amyloid rodlet self-association: their
NMR-assignment abstract states that RodA forms a rodlet-morphology amyloid
layer on the spore surface [source: PMID:24659460 "The RodA hydrophobin of the opportunistic pathogen Aspergillus fumigatus forms an amyloid layer with a rodlet morphology that covers the surface of fungal spores."]. Carrion et al.
identified beta-1,3-glucan and alpha-mannose as ligands unmasked on rodA mutant
or hydrofluoric-acid-stripped conidia; the resulting cytokine, neutrophil
recruitment, and fungal clearance phenotypes in a corneal infection model
depended on host Dectin-1 and Dectin-2 [source: PMID:23926321 "Taken together, these data indicate that the RodA hydrophobin masks Dectin-1 and Dectin-2 recognition of exposed fungal cell wall β-glucan and α-mannose, impairing neutrophil recruitment to the cornea and facilitating fungal survival."].

The 2017 hydrophobin deletion panel reinforces RodA specificity. It localized
RodA, RodB, and RodC to conidia, but only RodA accounted for the assayed rodlet,
sporulation, conidial hydrophobicity, anionic-dye/physical-insult resistance,
and immune-inertia phenotypes [source: PMID:29371496 "Only RodA, however, is responsible for rodlet formation, sporulation, conidial hydrophobicity, resistance to physical insult or anionic dyes, and immunological inertia of the conidia."].

The review proposes `GO:0042243 asexual spore wall assembly` for RodA's direct
rodlet-layer assembly role. It does not propose broader `GO:0048315 conidium
formation`: the conidiation assay recovers spores by vortexing malt slants with
Tween-water, and the same Valsecchi sentence reporting the 65% decrease notes
that `rodA` conidia formed cell clumps.
Cellular-component rows stop at `GO:0031160 spore wall`, rather than
`GO:0097515 asexual spore wall`, because RodA deposition is not confined to the
conidial wall: Valsecchi et al. detected RodA in conidia, biofilm, and the
phialides of the conidial head, and their phenotype summary included RodA-only
effects on conidial wall integrity and phialide modification. That is also why
`GO:0009277 fungal-type cell wall` is retained beside the spore-wall rows.
