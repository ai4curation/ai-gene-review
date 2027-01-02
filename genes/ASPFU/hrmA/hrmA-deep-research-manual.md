# ASPFU hrmA Manual Deep Research

Provider-backed deep research was unavailable in this worker:
`perplexity-lite` resolved to the unavailable `perplexity` provider and failed
without writing a report. This manual synthesis uses the cached UniProt flat
file and the full text of Kowalski et al. 2019.

`hrmA` (`AFUA_5G14900`, UniProt Q4WW97) was named in Kowalski et al. after a
missense allele in the hypoxia-evolved AF293 strain EVOL20 pointed to an
uncharacterized subtelomeric protein: "Due to the generation of H-MORPH in
EVOL20 the gene Afu5g14900 is named hypoxia responsive morphology factor A,
hrmA" [PMID:31548684].

The genetics are gain-of-function in the Af293 background rather than simple
loss in wild-type Af293. In Af293, loss of `hrmA` did not alter the in vitro
colony-morphology measures used in the screen, but reconstitution with the
EVOL20 `hrmA` allele was sufficient to make AF293 H-MORPH independent of oxygen
tension; conversely, deleting `hrmA` from EVOL20 removed H-MORPH at 21% oxygen
and reduced hypoxia fitness [source: PMID:31548684 "In AF293, hrmA loss (ΔhrmAAF) does not alter in vitro CM in terms of furrowing and PVM, however, reconstitution of ΔhrmAAF with the EVOL20 allele of hrmA (hrmAR-EV) is sufficient to generate H-MORPH independent of oxygen tension (Fig. 2a, b). hrmAR-EV has hypoxia fitness equivalent to EVOL20 (Fig. 2c). Conversely, hrmA loss in EVOL20 (ΔhrmAEV) results in a loss of H-MORPH during growth at 21% O2 (Fig. 2a, b), and a reduction in hypoxia fitness (Fig. 2c)."].

The paper connects HrmA to increased transcript accumulation from the subtelomeric
hrmA-associated cluster (HAC). Deleting `hrmA` in EVOL20 lowered three nearby
transcripts, and overexpressing the AF293 `hrmA` allele acted in trans to raise
four HAC transcripts [source: PMID:31548684 "In ΔhrmAEV, the mRNA levels of three surrounding genes (Afu5g14880, Afu5g14890, Afu5g14910) are significantly reduced compared to EVOL20 (Fig.4c). Ectopic overexpression of the AF293 allele of hrmA (hrmAOE) acts in trans to facilitate an increase in transcripts of four HAC genes (Afu5g14880. Afu5g14890, Afu4g14910, Afu5g14920) (Fig. 4d)."].

Nuclear localization is the one existing GO assertion and is directly assayed.
The predicted N-terminal bipartite NLS was required for GFP-HrmA nuclear-region
enrichment and for cgnA induction [source: PMID:31548684 "Confocal imaging reveals GFP signal enriched in the same location as the nuclear DAPI stain for the WT allele but a lack of this enrichment for the NLS mutant (Fig. 4g, h). Without localization to the nucleus or nuclear region, HrmA is unable to facilitate HAC induction as shown by the cluster gene cgnA (Afu5g14910) (Fig. 4i)."].

HrmA also contains an RRM-like domain, but the molecular substrate is still
unknown. Two conserved phenylalanines in the RRM-like region were required for
H-MORPH generation even though the mutant protein still localized to the
nuclear region; the authors explicitly state that more work is needed to define
HrmA molecular function [source: PMID:31548684 "When these conserved phenylalanine residues are each mutated to alanine, overexpression of this allele cannot generate H-MORPH despite observing hrmA nuclear region localization (Supplementary Fig. 7b, c, d). Aromatic residues are critical in many RRM protein structures for direct interaction with nucleic acids 18. Further studies are needed to determine the molecular function of hrmA in fungi."].

The surface and virulence phenotypes are downstream of HAC and the HAC gene
`cgnA`, not direct HrmA activities. HAC loss abolished H-MORPH and hypoxia
fitness, and `cgnA` loss in HAC-induced strains restored N-MORPH biofilm
architecture [source: PMID:31548684 "Loss of HAC induction abolishes H-MORPH indicating HAC is necessary for this morphotype and increased hypoxia fitness (Fig. 5, Supplementary Fig. 7)."] [source: PMID:31548684 "Loss of cgnA in HAC-induced strains EVOL20, and hrmAR-EV reduces the hypoxia fitness of these strains (Fig. 5c, Supplementary Fig. 8f), and restores the N-MORPH biofilm architecture and filament alignment to that of AF293 (Fig. 2)."]. H-MORPH had thinner cell walls,
less total chitin, more beta-glucan exposure, and in vivo lesions with altered
architecture; H-MORPH also accelerated mouse mortality through `hrmA` and
`cgnA` [source: PMID:31548684 "H-MORPHs hrmAR-EV and EVOL20 have significantly thinner cell walls than the N-MORPH AF293, and in EVOL20 this is dependent on cgnA (Fig. 5g, Supplementary Fig. 10)."] [source: PMID:31548684 "Loss of hrmA in AF293 does not impact murine mortality, however introduction of the hypoxia-evolved allele of hrmA (hrmAR-EV) and generation of H-MORPH significantly augments virulence in a cgnA-dependent manner (Fig. 6d)."].
